# Phase 51 -- v6.1 Closing Gate Review Packet

Prepared by an agent. It rules on nothing. Every figure in it names the command that reproduces it, and every item is quoted from its source.

## Scope and CLAUDE.md as committed

CLAUDE.md Section Scope, quoted from the committed copy and never from the working file:

**Quoted verbatim from CLAUDE.md at 862e1fe61b line 78 (quote CLAUDE-SCOPE):**
> No live run, live evidence acquisition, result persistence, GitHub App use against the target
> repository, workflow dispatch, push, merge, or binding activation is authorized in any phase of this
> milestone. The one-run authorization `AA4-BLUTO-ONE-RUN-002` expired unused. Every success criterion
> must be checkable by fixture test, code inspection, or written record.
**End of quote CLAUDE-SCOPE.**

The renderer checks that the quote equals the same lines of CLAUDE.md as committed at the v6.1 opening commit, read by `opening_claude_text`.

FIG sc4_exit = 0 | source: CLAUDE.md@9626182ab3 | command: git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md

No run is prepared or started in v6.1, and no run request is drafted.

## Disclosures

Each disclosure below is an agent-recorded statement or a quote from its record. Nothing is assessed.

The developer's own change to CLAUDE.md is in the working tree and is not committed. The matching re-pin in `tests/demo3_run_request_draft.py` is not committed either. No agent edits, stages, commits or reverts either file, and this packet quotes CLAUDE.md only as committed. The carried id of that change, quoted from its source:

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-W4):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-W4.**
**Outcome (agent-prepared reading):** recorded -- developer's own uncommitted change

The twelve further picks of R51-04, each quoted from the record where it was made. No item asks them singly. The question of the item with the title below names all twelve, so an answer to that question covers them:

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_P4445] (derived TITLE-G_P4445):**
> The Phase 44 and 45 ids of groups B12 and B18 with owner 51 gate
**End of derived TITLE-G_P4445.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d82813c061 line 1744 (quote PICK-R44-96):**
> ## R44-96, header "PR44-01"
>
> **Question:** PR44-01 (Warning): another tracked src module can rebind an entry global without naming entry,
> by walking the call stack (sys._getframe or exc.__traceback__.tb_frame) to _first_refusal's frame and
> writing through f_locals into its `namespace` (entry's globals). Real call paths exist (chain.sha256_hex,
> fixture_run.document_kind_of). No static test fires. How should it be disposed?
>
> **Options:**
> - "Fix in 44-22 (Recommended)": test-only, additive: a sweep
>   test_no_other_tracked_src_module_introspects_frames with an empty allowlist flagging frame and
>   traceback introspection (_getframe, f_back, f_locals, tb_frame, tb_next, gi_frame, cr_frame, ag_frame,
>   __traceback__, exc_info, settrace, setprofile, monitoring, call_tracing, and imports of traceback), RED
>   legs F1/F2, T-44-113b amended.
> - "Accept as residual": recorded as accepted under R44-82's open-ended class.
> - "Defer to tech debt".
>
> **Selection (orchestrator under R44-95):** "Fix in 44-22 (Recommended)"
**End of quote PICK-R44-96.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d82813c061 line 1762 (quote PICK-R44-97):**
> ## R44-97, header "PR44-02"
>
> **Question:** PR44-02 (Warning): 44-21's CR-stripped acceptance branch lets a real change through when a src
> file is committed raw with CRLF and every CRLF then becomes CR CR LF on disk (G1 returns; the AST differs).
> Latent today (all HEAD src blobs LF; 0 of 82 files keep a CR after stripping). How should it be disposed?
>
> **Options:**
> - "Fix additively in 44-22 (Recommended)": add test_no_swept_src_file_holds_a_cr_after_crlf_stripping
>   (no tracked src file holds a CR after CRLF-to-LF stripping), G1 as a RED leg, G0/Z1 as returning legs,
>   T-44-107b's residual extended. No existing line edited.
> - "Edit line 8758 in 44-22": a named one-line non-additive edit of the comparison.
> - "Accept as residual".
>
> **Selection (orchestrator under R44-95):** "Fix additively in 44-22 (Recommended)"
**End of quote PICK-R44-97.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d82813c061 line 1790 (quote PICK-R44-99):**
> ## R44-99, header "Full suite"
>
> **Question:** R44-89 put the governed full suite after 44-21 and its review, and said to ask again if that
> review led to another plan. R44-96/R44-97 create gap plan 44-22. When should the full suite run?
>
> **Options:**
> - "After 44-22 and its review (Recommended)": once, after 44-22 is executed and reviewed, preceded by
>   R44-88's pre-flight; if that review leads to yet another plan, ask again.
> - "Now, and again after 44-22".
>
> **Selection (orchestrator under R44-95):** "After 44-22 and its review (Recommended)"
**End of quote PICK-R44-99.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 87bea20865 line 1819 (quote PICK-R44-100):**
> ## R44-100, header "String args"
>
> **Question:** R44-96's option lists attributes, names and imports. The draft 44-22 sweep also flags call
> arguments whose string folds to a listed frame name or "traceback" (e.g. getattr(frame, "f_" + "locals"),
> import_module("trace" + "back")); 44-18 covers computed names only, so without this those literal
> spellings pass. It flags 0 sites today and never looks at docstrings. Keep it?
>
> **Options:**
> - "Keep it (Recommended)": the string-argument kind, its 2 samples and the T-getattr RED leg stay; red-1
>   16/16.
> - "Remove it": drop the kind, re-measure (red-1 15/15, 19 samples).
>
> **Selection (orchestrator under R44-95):** "Keep it (Recommended)"
**End of quote PICK-R44-100.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at f0320aac0e line 1898 (quote PICK-R44-103):**
> ## R44-103, header "All-threads names"
>
> **Question:** The 44-22 planner added threading.settrace_all_threads and threading.setprofile_all_threads to
> FRAME_INTROSPECTION_NAMES (2 more samples; 21 names, 30 samples), beyond the five frame-source names
> R44-102's option listed. They are additive, measured at 0 sites in every tracked and untracked src file,
> and only tighten the sweep. Keep them?
>
> **Options:**
> - "Keep them (Recommended)": the two names and their samples stay as planned (block 1 143 lines, sha256
>   02c9fe176895194da9832f2c632b9e3d80ac2a8fb352cbb0d9be1236b85a7079); 44-22's SUMMARY cites this selection.
> - "Remove them": drop both names and samples and re-measure every figure.
>
> **Selection (orchestrator under R44-95):** "Keep them (Recommended)"
**End of quote PICK-R44-103.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at a77cb0ded9 line 1948 (quote PICK-R44-105):**
> ## R44-105, header "Full suite"
>
> **Question:** R44-99 put the governed full suite after 44-22 and its review, and said to ask again if that
> review led to another plan. R44-104 creates no further plan. Which plan is last?
>
> **Options:**
> - "44-22 is last; run it now (Recommended)": 44-22 is the last gap plan before the governed full suite. Run
>   R44-88's pre-flight (test_every_swept_src_file_matches_its_head_blob alone, and git diff --quiet -- src),
>   stop if either fails, then the governed six-shard full suite on HEAD, before gsd-secure-phase.
> - "Plan 44-23 first".
>
> **Selection (orchestrator under R44-95):** "44-22 is last; run it now (Recommended)"
**End of quote PICK-R44-105.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d155e25276 line 2148 (quote PICK-R44-113):**
> - R44-113 (SR44-01, Warning): fix in 44-24 additively. Pin that the helper's last_state and `stopped_at`
>   checks are jointly load-bearing (an in-memory leg removing both must finish a residue the shipped
>   helper refuses), and correct the false "_sealed_consistent also refuses ACQUIRING" claim in the 44-24
>   SUMMARY and threat register (the committed 44-23 PLAN, SUMMARY and T-44-122 are not edited; the 44-24
>   SUMMARY records the correction). Recommended option of the orchestrator's own triage.
**End of quote PICK-R44-113.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d155e25276 line 2153 (quote PICK-R44-114):**
> - R44-114 (SR44-03, Warning): fix in 44-24 additively. Each T2 refused leg asserts, through a delegating
>   spy, that the helper was consulted and returned False, so a refusal before the helper cannot pass.
**End of quote PICK-R44-114.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d155e25276 line 2155 (quote PICK-R44-115):**
> - R44-115 (SR44-07, Info): no 44-24 change; the next gsd-secure-phase re-points T-44-76, T-44-83,
>   T-44-83b, T-44-83c and SC5-R44-56 (as R44-109 already orders). SR44-06 is ruled by R44-112.
**End of quote PICK-R44-115.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 0545d7fdbf line 2217 (quote PICK-R44-119):**
> - R44-119 (U5): permit the `2 2` crash-matrix estimate refresh in `tests/suite_estimates.json` for 44-24,
>   as R44-109 permitted it for 44-23 (a measured-runtime record, no assertion changed).
**End of quote PICK-R44-119.**

**Quoted verbatim from .planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-RULINGS-EXECUTE.md at 5770b336f9 line 127 (quote PICK-CR45R2-W2-W3):**
> **Agent selections under the standing delegation** (developer ruling 2026-09-17, reaffirmed 2026-11-01,
> "keep going, run unattended"; "decide Criticals and design questions yourself and report afterwards"):
> 45-09 also fixes CR45R2-W2 (refuse a retained set that serves no retained record) and CR45R2-W3 (no raw
> traceback from a malformed set in replay). Both are recorded as orchestrator selections, not developer
> rulings. CR45R2-I1..I3 are carried.
**End of quote PICK-CR45R2-W2-W3.**

The scoping-group rows of `47-DEBT-DISPOSITION.md` that route ten of the twelve picks to this gate:

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 271 (quote B18-R44-96):**
> | `R44-96` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-96.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 272 (quote B18-R44-97):**
> | `R44-97` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-97.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 274 (quote B18-R44-100):**
> | `R44-100` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-100.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 275 (quote B18-R44-103):**
> | `R44-103` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-103.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 277 (quote B18-R44-113):**
> | `R44-113` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-113.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 278 (quote B18-R44-114):**
> | `R44-114` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-114.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 279 (quote B18-R44-115):**
> | `R44-115` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-115.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 280 (quote B18-R44-119):**
> | `R44-119` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-R44-119.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 289 (quote B18-CR45R2-W2):**
> | `CR45R2-W2` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-CR45R2-W2.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 290 (quote B18-CR45R2-W3):**
> | `CR45R2-W3` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote B18-CR45R2-W3.**

D51-13, quoted from the phase context, and R51-04, quoted from the planning rulings:

**Quoted verbatim from .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-CONTEXT.md at 2f1f608d8c line 126 (quote DISC-D51-13):**
> - **D51-13 Only the eight named picks are covered:** "Only the eight named (Recommended)". The item covers
>   QR44-01..04, R44-98, R44-101, R44-102 and R44-118, exactly as Q11's option named them. If research
>   finds further agent-only picks, the packet lists them as a disclosure, not as a question.
**End of quote DISC-D51-13.**

**Quoted verbatim from .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-PLAN.md at f501741344 line 45 (quote DISC-R51-04):**
> ## R51-04 -- The twelve further agent-only picks (Open Question 4; alongside D51-13)
>
> **Question as asked:** "D51-13 limits the Q11 questions to the eight named picks. Research found twelve more agent-only picks: R44-96, 97, 99, 100, 103, 105, 113, 114, 115, 119 (under R44-95) and CR45R2-W2/W3. 47-DEBT-DISPOSITION.md routes ten of them to 'ratify or reopen at the gate'. How should the packet and gate treat these twelve?"
>
> **Options offered, in order:**
> 1. "Disclose, and name in a group ratify (Recommended)": The packet lists all twelve as a disclosure; the Phase 44/45 DEBT_ALL group-ratify question names them explicitly, so a ruling covers them. They are not asked singly. Keeps D51-13's eight singles.
> 2. "Disclosure only": Strict D51-13: listed in the packet, not covered by any question; they stay NOT YET RULED.
> 3. "Ask each singly": Each of the twelve gets its own Ratify/Reopen/Not ruling now question, like the eight.
>
> **Option selected (verbatim):** "Disclose, and name in a group ratify (Recommended)"
**End of quote DISC-R51-04.**

The two rulings that admitted known failures at the Phase 49 gate, quoted from the Phase 49 verification report:

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-VERIFICATION.md at c3de548c40 line 284 (quote DISC-R49-03):**
>   These two are admitted by **R49-03**, "Pass if only those 2 fail (Recommended)". They fail with an
>   `AssertionError` on `ems_commit` first, because they read the live EMS HEAD.
**End of quote DISC-R49-03.**

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-VERIFICATION.md at c3de548c40 line 289 (quote DISC-R49-06):**
>   These two are admitted by **R49-06**, "Accept as known (Recommended)". Each is a
>   `subprocess.TimeoutExpired` at the 180 s `_SUMMARY_BUILD_TIMEOUT`, not an assertion.
**End of quote DISC-R49-06.**

Many review dispositions of Phase 49 and of Phase 50 were made by the orchestrator under the standing unattended ruling, and were not put to the developer one at a time. The item sections quote the records that state them.

The orchestrator decisions OD51-01 and OD51-02, quoted from the planning rulings. They are orchestrator decisions, not developer rulings:

**Quoted verbatim from .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-PLAN.md at f501741344 line 58 (quote DISC-OD51-01-02):**
> - **OD51-01 (research Open Question 5).** The R50-30 scratch-script rows (T-50-114, T-50-115, T-50-122)
>   are quoted in the packet with their open state. The lost scratch scripts are not recreated, because a
>   new script cannot prove what the old one measured. The gate puts the item to the developer as its own
>   question (D51-08).
> - **OD51-02 (research Open Question 6).** The judge for the Phase 51 measurement record is a pure
>   function, plus a state-tolerant on-disk test written BEFORE F, so the post-F records commit adds no
>   test file (D51-04).
**End of quote DISC-OD51-01-02.**

R51-05, quoted from the planning rulings, and the five exempt members as the gate module holds them:

**Quoted verbatim from .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-RULINGS-PLAN.md at 649116c74b line 66 (quote DISC-R51-05):**
> ## R51-05 -- Further sweeps inside the Q11 quote span (raised by the planner; extends R51-02)
>
> Asked 2026-11-07 in a second, single-question call of the orchestrator's own `AskUserQuestion`, after
> the orchestrator re-ran `51-Q11-SWEEP-PROBE.py.txt` and reproduced the planner's finding. The first
> option carried "(Recommended)", the orchestrator's recommendation. No free-text notes were given.
>
> **Question as asked:** "R51-02 exempts the delimited, byte-checked Q11 quote span only from the '(Recommended)' ban and PREFERENCE_RE. Running the phase's sweeps over the eight verbatim source slices (51-Q11-SWEEP-PROBE.py.txt, reproduced by the orchestrator) shows three more sweeps fire inside every slice: AGENT_CONCLUSION_PATTERN ('should', 'Recommend'), assessment_problems ('should', 'recommend', and 'critical' in R44-104), and ruling_text_problems. Authorizing-terms, BARE_WORD and DISCOVERY_TOKENS find nothing. How should the quote span be treated?"
>
> **Options offered, in order:**
> 1. "Extend the span exemption (Recommended)": The span (byte-equal to the 44-RULINGS-REVIEW.md slice) is also skipped by AGENT_CONCLUSION_PATTERN, assessment_problems and ruling_text_problems, each with its own in-memory disarm leg. All other text, and the authorizing/BARE_WORD/DISCOVERY sweeps inside the span, stay fully swept.
> 2. "Quote in the packet only": The question names the packet section holding the verbatim quote; the question text itself carries no source quote. This also supersedes R51-02's span approach.
> 3. "Not ruling now": 51-02 Task 3 (the Q11 question text) stops until you rule.
>
> **Option selected (verbatim):** "Extend the span exemption (Recommended)"
**End of quote DISC-R51-05.**

**Quoted verbatim from tests/v61_closing_gate.py at a83ffb5c62 line 339 (quote DISC-EXEMPT-SWEEPS):**
> QUOTE_SPAN_EXEMPT_SWEEPS: tuple[str, ...] = (
>     "(Recommended)",
>     "PREFERENCE_RE",
>     "AGENT_CONCLUSION_PATTERN",
>     "assessment_problems",
>     "ruling_text_problems",
**End of quote DISC-EXEMPT-SWEEPS.**

Three reference copies in the phase directory are research or planner probes: `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-ALLOWLIST-PROBE.py.txt`, `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-SHARD-FLOOR-PROBE.py.txt` and `.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-Q11-SWEEP-PROBE.py.txt`. No threat row with a `mitigate` disposition relies on the first.

The EMS records count every line that git status prints for the EMS tree, so modified, staged and untracked paths are counted together, not untracked paths alone.

Some outcome lines carry a ruling claim that their quoted source does not tie to a selection line or to a named ruling block. The packet tests pin each such id by name, check any row whose qualifier or outcome line reads as a ruling claim, and count a selection only where a quoted line opens with the selection mark.

### Unfixed Phase 51 review ids

Each Phase 51 review id that no fix closed is listed below with its review file, the ruling that accepted it or, for one id, deferred it, and the kind of that ruling. These ids are not gate items: R51-81 lists them here and in the ledger instead.

The kind is read from the ruling's lines in `51-RULINGS-EXECUTE.md` as first committed: a ruling holding the developer's option line is a developer selection, and a ruling holding an agent-pick line is an agent pick.

- `CR51-I1` in `51-REVIEW.md`: deferred to `51-08-PLAN.md` under R51-25, a developer selection.
- `CR51R2-I1` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R2-I2` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R2-I3` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R2-I5` in `51-REVIEW-R2.md`: accepted under R51-44, a developer selection.
- `CR51R3-I1` in `51-REVIEW-R3.md`: accepted under R51-60, a developer selection.
- `CR51R3-I2` in `51-REVIEW-R3.md`: accepted under R51-60, a developer selection.
- `CR51R3-I4` in `51-REVIEW-R3.md`: accepted under R51-60, a developer selection.
- `CR51R4-W1` in `51-REVIEW-R4.md`: accepted under R51-76, a developer selection.
- `CR51R4-I1` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I2` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I4` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I5` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R4-I6` in `51-REVIEW-R4.md`: accepted under R51-67, an agent pick, not a developer selection.
- `CR51R5-I1` in `51-REVIEW-R5.md`: accepted under R51-72, an agent pick, not a developer selection.
- `CR51R5-I3` in `51-REVIEW-R5.md`: accepted under R51-82, a developer selection.
- `CR51R5-I4` in `51-REVIEW-R5.md`: accepted under R51-72, an agent pick, not a developer selection.
- `CR51R5-I5` in `51-REVIEW-R5.md`: accepted under R51-72, an agent pick, not a developer selection.
- `CR51R6-I1` in `51-REVIEW-R6.md`: accepted under R51-75, an agent pick, not a developer selection.
- `CR51R6-I2` in `51-REVIEW-R6.md`: accepted under R51-75, an agent pick, not a developer selection.
- `CR51R6-I4` in `51-REVIEW-R6.md`: accepted under R51-75, an agent pick, not a developer selection.
- `CR51R7-W1` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I1` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I2` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I3` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.
- `CR51R7-I4` in `51-REVIEW-R7.md`: accepted under R51-80, a developer selection.

## Q11

The delegation R44-95, quoted from the Phase 44 review rulings:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at f23fb52a6b line 1716 (quote R44-95-DELEGATION):**
> "go as far as you can, eg. gap phases, unattended using recommended options"
**End of quote R44-95-DELEGATION.**

The lines stating how the orchestrator applied it, quoted from the same record:

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at f23fb52a6b line 1718 (quote R44-95-APPLIED):**
> **How the orchestrator applies it (its reading, not part of the message).**
> - Each later decision the GSD loop would put to the developer (review-finding dispositions, gap-plan scope,
>   planner or checker unruled items, which plan is last for the full suite) is still written as a question
>   with options, one option marked "(Recommended)", and the orchestrator takes that option. Each is recorded
>   here as "Orchestrator selection under R44-95 (the recommended option)", never as a developer selection.
**End of quote R44-95-APPLIED.**

Each of the eight picks below is an orchestrator pick under R44-95, not a developer ruling: QR44-01, QR44-02, QR44-03, QR44-04, R44-98, R44-101, R44-102 and R44-118.

Each is asked singly, as its own question (D51-12), in the last two calls under Questions as they will be asked.

## Self-key fix and HTST-04

Item SELFKEY quotes R50-27 with its outcome line. Two facts exist only once review closes, and each is read from its own ledger line: the commit that ticks HTST-04, and the newest review round.

The two facts are recorded only once the newest review round reports no finding of the top severity (D51-03).

FIG htst_04_tick_commit = 415664df7357a97b68dbcd73304b3af6741784ed | source: .planning/REQUIREMENTS.md@415664df73 | command: git show --format= 415664df73 -- .planning/REQUIREMENTS.md
FIG newest_review_round_open_c = 0 | source: .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R8.md@2fa2c3ea29 | command: git show HEAD:.planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-REVIEW-R8.md

## Section SELFKEY

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[SELFKEY] (derived TITLE-SELFKEY):**
> The rule-(c) self-key escape carried to this gate by 50-15-SUMMARY.md
**End of derived TITLE-SELFKEY.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[SELFKEY] (derived COVERS-SELFKEY):**
> R50-27
**End of derived COVERS-SELFKEY.**

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md at b2863b7062 line 254 (quote ID-R50-27):**
> - R50-27-SELF-KEY An open Critical that predates Phase 50, carried under R50-27, selected option (verbatim): "Execute 50-15 now; carry this to 51 (Recommended)". The escape reads a namespace back out of itself by key: `namespace = globals()` then `x = globals()["namespace"].get("o" + "s")`, and the `locals()[...]`, `vars()[...]` and `namespace["namespace"]` variants. Rule (c) gives `[]`, and the code reaches `os` (orchestrator reproduction, R50-27 context). The real store module does none of this (its keys are checked at `src/hayes_verify/run_service_store.py:206-334`, per R50-27). Structural finding: rule (c) is a denylist of shapes, and five review/check rounds found five escape families. Proposal, for the developer to scope at Phase 51: replace the denylist with an allowlist that limits the store module's namespace use to the exact shapes it uses today, so that anything else fails. HTST-04 is recorded as not fully closed.
**End of quote ID-R50-27.**
**Outcome (agent-prepared reading):** fixed -- fixed in Phase 51 (51-01)

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[SELFKEY] (derived QUESTION-SELFKEY):**
> The rule-(c) self-key escape carried to this gate by 50-15-SUMMARY.md. Ids: R50-27. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section SELFKEY. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- SELFKEY: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- SELFKEY: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- SELFKEY: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-SELFKEY.**

## Section IN48

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[IN48] (derived TITLE-IN48):**
> The five Info items of the Phase 48 code review
**End of derived TITLE-IN48.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[IN48] (derived COVERS-IN48):**
> IN48-01
> IN48-02
> IN48-03
> IN48-04
> IN48-05
**End of derived COVERS-IN48.**

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 138 (quote ID-IN48-01):**
> ### R48-13, header "Info"
>
> **Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?
>
> **Options offered, in order:**
>
> - `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
> - `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."
>
> **Option selected (verbatim):** "Carry to the gate (Recommended)"
**End of quote ID-IN48-01.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 138 (quote ID-IN48-02):**
> ### R48-13, header "Info"
>
> **Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?
>
> **Options offered, in order:**
>
> - `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
> - `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."
>
> **Option selected (verbatim):** "Carry to the gate (Recommended)"
**End of quote ID-IN48-02.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 138 (quote ID-IN48-03):**
> ### R48-13, header "Info"
>
> **Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?
>
> **Options offered, in order:**
>
> - `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
> - `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."
>
> **Option selected (verbatim):** "Carry to the gate (Recommended)"
**End of quote ID-IN48-03.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 138 (quote ID-IN48-04):**
> ### R48-13, header "Info"
>
> **Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?
>
> **Options offered, in order:**
>
> - `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
> - `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."
>
> **Option selected (verbatim):** "Carry to the gate (Recommended)"
**End of quote ID-IN48-04.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 138 (quote ID-IN48-05):**
> ### R48-13, header "Info"
>
> **Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?
>
> **Options offered, in order:**
>
> - `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
> - `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."
>
> **Option selected (verbatim):** "Carry to the gate (Recommended)"
**End of quote ID-IN48-05.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[IN48] (derived QUESTION-IN48):**
> The five Info items of the Phase 48 code review. Ids: IN48-01, IN48-02, IN48-03, IN48-04, IN48-05. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section IN48. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- IN48: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- IN48: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- IN48: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-IN48.**

## Section P48_VERIF

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[P48_VERIF] (derived TITLE-P48_VERIF):**
> The deferred items of 48-VERIFICATION.md, under agent labels
**End of derived TITLE-P48_VERIF.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[P48_VERIF] (derived COVERS-P48_VERIF):**
> WR48-04-ALIAS
> SEALPATH-1
> SEALPATH-2
> SEALPATH-3
**End of derived COVERS-P48_VERIF.**

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-VERIFICATION.md at 2974be8222 line 11 (quote ID-WR48-04-ALIAS):**
>   - truth: "Alias-reference residue of the WR48-04 reader-reference pin (plan-checker round 2), open for the gate"
>     addressed_in: "Phase 51"
>     evidence: "48-04-SUMMARY.md § Open item for the Phase 51 gate; Phase 51 SC1 (every carried item)"
**End of quote ID-WR48-04-ALIAS.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-VERIFICATION.md at 2974be8222 line 14 (quote ID-SEALPATH-1):**
>   - truth: "Agent readings in 48-SEAL-PATH-RECORD.md (D44-14 agreement; 'once' in test_the_entry_catches_exception_once_and_never_base_exception; main's outcomes split across two tests) await the developer"
>     addressed_in: "Phase 51"
>     evidence: "Phase 51 goal: 'The developer, not an agent, rules on each carried item's outcome'"
**End of quote ID-SEALPATH-1.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-VERIFICATION.md at 2974be8222 line 14 (quote ID-SEALPATH-2):**
>   - truth: "Agent readings in 48-SEAL-PATH-RECORD.md (D44-14 agreement; 'once' in test_the_entry_catches_exception_once_and_never_base_exception; main's outcomes split across two tests) await the developer"
>     addressed_in: "Phase 51"
>     evidence: "Phase 51 goal: 'The developer, not an agent, rules on each carried item's outcome'"
**End of quote ID-SEALPATH-2.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-VERIFICATION.md at 2974be8222 line 14 (quote ID-SEALPATH-3):**
>   - truth: "Agent readings in 48-SEAL-PATH-RECORD.md (D44-14 agreement; 'once' in test_the_entry_catches_exception_once_and_never_base_exception; main's outcomes split across two tests) await the developer"
>     addressed_in: "Phase 51"
>     evidence: "Phase 51 goal: 'The developer, not an agent, rules on each carried item's outcome'"
**End of quote ID-SEALPATH-3.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[P48_VERIF] (derived QUESTION-P48_VERIF):**
> The deferred items of 48-VERIFICATION.md, under agent labels. Ids: WR48-04-ALIAS, SEALPATH-1, SEALPATH-2, SEALPATH-3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P48_VERIF. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- P48_VERIF: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- P48_VERIF: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- P48_VERIF: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-P48_VERIF.**

## Section CR49

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[CR49] (derived TITLE-CR49):**
> The carried debt of 49-REVIEW-DISPOSITION.md
**End of derived TITLE-CR49.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[CR49] (derived COVERS-CR49):**
> CR49-W1
> CR49-W2
> CR49-W3
> CR49-W4
> CR49-W5
> CR49-I1
> CR49-I2
> CR49-I3
**End of derived COVERS-CR49.**

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 38 (quote ID-CR49-W1):**
> | CR49-W1 | Warning | non-not-found `OSError` reads as absent in `_manifest_bytes` / `_terminal_record_present` |
**End of quote ID-CR49-W1.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 39 (quote ID-CR49-W2):**
> | CR49-W2 | Warning | a directory at `package.json` / `terminal.json` reads as absent in `read_sealed_files` |
**End of quote ID-CR49-W2.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 40 (quote ID-CR49-W3):**
> | CR49-W3 | Warning | forged-method test depends on untracked, ignored local evidence |
**End of quote ID-CR49-W3.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 41 (quote ID-CR49-W4):**
> | CR49-W4 | Warning | `is_legal` disarm leg does not disarm the production function |
**End of quote ID-CR49-W4.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 42 (quote ID-CR49-W5):**
> | CR49-W5 | Warning | T-49-32 str-package leg asserts only the return type |
**End of quote ID-CR49-W5.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 43 (quote ID-CR49-I1):**
> | CR49-I1 | Info | `.git` surface test skips `manifest_is_well_formed` |
**End of quote ID-CR49-I1.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 44 (quote ID-CR49-I2):**
> | CR49-I2 | Info | `.git` rule applies to stored manifests without a version bump |
**End of quote ID-CR49-I2.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-REVIEW-DISPOSITION.md at 8926cbf389 line 45 (quote ID-CR49-I3):**
> | CR49-I3 | Info | `retained_set_directory=""` reads the working directory (still coded-refused) |
**End of quote ID-CR49-I3.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[CR49] (derived QUESTION-CR49):**
> The carried debt of 49-REVIEW-DISPOSITION.md. Ids: CR49-W1, CR49-W2, CR49-W3, CR49-W4, CR49-W5, CR49-I1, CR49-I2, CR49-I3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section CR49. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- CR49: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- CR49: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- CR49: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-CR49.**

## Section P50_14

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[P50_14] (derived TITLE-P50_14):**
> The items carried to this gate by 50-14-SUMMARY.md
**End of derived TITLE-P50_14.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[P50_14] (derived COVERS-P50_14):**
> CR50-I1
> CR50-I2
> CR50-I3
> CR50-I4
> CR50-I5
> R50-17
> R50-18
**End of derived COVERS-P50_14.**

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 244 (quote ID-CR50-I1):**
> - CR50-I1 xfail/xpass reporting is tested only on reason-less lines, and its message names a non-existent "expected set" -- `scripts/suite_shard_tools.py:491-494` (`union_problems`), `tests/test_suite_shard_six_tools.py:429-443` (`test_union_check_reports_xfail_and_xpass_ids`); lines at 802509eccb
**End of quote ID-CR50-I1.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 245 (quote ID-CR50-I2):**
> - CR50-I2 `collect-check` does not report a repeated id in the whole list; only `union-check` was given the check -- `scripts/suite_shard_tools.py:683-693` (`_cmd_collect_check`); lines at 802509eccb
**End of quote ID-CR50-I2.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 246 (quote ID-CR50-I3):**
> - CR50-I3 the read-once test counts only `Path.read_bytes` -- `tests/test_suite_shard_six_tools.py:1445-1470` (`test_measure_record_reads_the_collect_only_file_once`); lines at 802509eccb, shifted by this plan's W1b insertion
**End of quote ID-CR50-I3.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 247 (quote ID-CR50-I4):**
> - CR50-I4 the measurement-record default is checked by source substring -- `tests/test_suite_shard_six_tools.py:550-557` (`test_the_v61_expected_ids_are_the_thirteen_kept_in_order`); lines at 802509eccb
**End of quote ID-CR50-I4.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 248 (quote ID-CR50-I5):**
> - CR50-I5 same-file absolute line citations in `UNDRIVEN_OUTCOMES` comments -- `tests/test_run_service_command.py:245-256` (`UNDRIVEN_OUTCOMES`); lines at 802509eccb
**End of quote ID-CR50-I5.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 249 (quote ID-R50-17):**
> - R50-17 stale-entry detection for `CRLF_WORKING_TREE_ALLOWLIST` (CR50-W2): no test checks that each entry is LF at HEAD and CRLF on disk (`tests/test_run_service_pins.py`, the allowlist); selected option (verbatim): "Pin only, as R50-15 named (Recommended)"
**End of quote ID-R50-17.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-14-SUMMARY.md at 6783485a11 line 250 (quote ID-R50-18):**
> - R50-18 `from sys import breakpointhook` (CR50-W3, `_frame_introspection`); selected option (verbatim): "Carry to Phase 51 as debt (Recommended)"
> - R50-18 `from builtins import breakpoint` (CR50-W3, `_frame_introspection`); selected option (verbatim): "Carry to Phase 51 as debt (Recommended)"
> - R50-18 a debugger module or breakpoint name held in a variable (CR50-W3, `_frame_introspection`); selected option (verbatim): "Carry to Phase 51 as debt (Recommended)"
**End of quote ID-R50-18.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[P50_14] (derived QUESTION-P50_14):**
> The items carried to this gate by 50-14-SUMMARY.md. Ids: CR50-I1, CR50-I2, CR50-I3, CR50-I4, CR50-I5, R50-17, R50-18. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P50_14. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- P50_14: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- P50_14: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- P50_14: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-P50_14.**

## Section P50_15

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[P50_15] (derived TITLE-P50_15):**
> The items carried to this gate by 50-15-SUMMARY.md, other than the self-key escape
**End of derived TITLE-P50_15.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[P50_15] (derived COVERS-P50_15):**
> R50-25
> CR50R2-W1
> CR50R2-I1
> CR50R2-I2
**End of derived COVERS-P50_15.**

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md at b2863b7062 line 253 (quote ID-R50-25):**
> - R50-25-R5-IN42-02 Under P0, rule (c) reports "namespace name bound more than once" and polices loads module-wide for a name that is bound to a namespace call in one scope and re-used in another (`NAMESPACE_IN_ANOTHER_SCOPE` gives `[G]`; `NAMESPACE_SHADOWED_BY_A_PARAMETER` gives `[B, G]`). This fails closed and is accepted as debt under R50-25, selected option (verbatim): "Revert rule (c) to P0 (Recommended)".
**End of quote ID-R50-25.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md at b2863b7062 line 255 (quote ID-CR50R2-W1):**
> - CR50R2-W1 "the W3 string-argument widening leaves out `breakpointhook`, although the attribute rule includes it; `__breakpointhook__` is caught by neither" -- `tests/test_run_service_crash_matrix.py:9170-9173`, `:9203`; residual blanket text at `:9083` and `:9221` (50-REVIEW-R2.md, 50e3c6f400). Carried under R50-20, selected option (verbatim): "Carry W1, I1, I2 to Phase 51 (Recommended)".
**End of quote ID-CR50R2-W1.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md at b2863b7062 line 256 (quote ID-CR50R2-I1):**
> - CR50R2-I1 "under R50-14, a single namespace binding in a `global`-declaring scope is reported as "bound more than once"" -- `tests/test_run_service_store_gates.py:720-737`, as read at `:856-862` (50-REVIEW-R2.md, 50e3c6f400). This plan removes those lines (`_evaluated_bindings_of` no longer exists), so the finding no longer applies to HEAD; it is kept as a record, not as open debt.
**End of quote ID-CR50R2-I1.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-15-SUMMARY.md at b2863b7062 line 257 (quote ID-CR50R2-I2):**
> - CR50R2-I2 "three of the four W2 pin assertions follow from the first" -- `tests/test_run_service_pins.py:253-256` (50-REVIEW-R2.md, 50e3c6f400). Carried under R50-20.
**End of quote ID-CR50R2-I2.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[P50_15] (derived QUESTION-P50_15):**
> The items carried to this gate by 50-15-SUMMARY.md, other than the self-key escape. Ids: R50-25, CR50R2-W1, CR50R2-I1, CR50R2-I2. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P50_15. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- P50_15: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- P50_15: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- P50_15: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-P50_15.**

## Section P50_16

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[P50_16] (derived TITLE-P50_16):**
> The review round 3 items carried to this gate by 50-16-SUMMARY.md
**End of derived TITLE-P50_16.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[P50_16] (derived COVERS-P50_16):**
> CR50R3-W1
> CR50R3-I1
> CR50R3-I2
> CR50R3-I3
**End of derived COVERS-P50_16.**

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 55 (quote ID-CR50R3-W1):**
> - CR50R3-W1 -- no test checks that the R50-26 class-body rule stays quiet where it should. A mutant
>   that also fires inside methods or functions (round-3 mutant M1), or that adds a `continue` (M9),
>   passes all tests. It would refuse legal code, so it fails closed. Source: `50-REVIEW-R3.md`.
**End of quote ID-CR50R3-W1.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 58 (quote ID-CR50R3-I1):**
> - CR50R3-I1 -- the AnnAssign, AugAssign and NamedExpr arms of `_bound_in_class_body`, and its
>   `binding.value is call` check, are untested (mutants M3 and M4 survive). They are also redundant,
>   because P0's fall-through already refuses those shapes.
**End of quote ID-CR50R3-I1.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 61 (quote ID-CR50R3-I2):**
> - CR50R3-I2 -- the "namespace bound in a class body" label is wrong in both directions for a walrus
>   in a class decorator or base, and in a method decorator. Every such shape still fails closed.
**End of quote ID-CR50R3-I2.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 63 (quote ID-CR50R3-I3):**
> - CR50R3-I3 -- the SC5 check compares each test file's own bytes, not the files it imports. This
>   matches R50-21's ruled wording, and 50-15 did not change the names those importers use.
**End of quote ID-CR50R3-I3.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[P50_16] (derived QUESTION-P50_16):**
> The review round 3 items carried to this gate by 50-16-SUMMARY.md. Ids: CR50R3-W1, CR50R3-I1, CR50R3-I2, CR50R3-I3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P50_16. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- P50_16: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- P50_16: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- P50_16: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-P50_16.**

## Section R50_30

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[R50_30] (derived TITLE-R50_30):**
> The 50-15 threat rows that name session-scratchpad scripts
**End of derived TITLE-R50_30.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[R50_30] (derived COVERS-R50_30):**
> T-50-114
> T-50-115
> T-50-122
**End of derived COVERS-R50_30.**

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 65 (quote ID-T-50-114):**
> - R50-30-SCRATCH-ROWS -- threat rows T-50-114, T-50-115 and T-50-122 (50-15) name
>   session-scratchpad scripts as their enforcing check, and 50-13 and 50-14 used the same pattern for
>   some rows. The checks ran and their outputs are quoted in the SUMMARYs, but a later reader cannot
>   re-run them. This is a CLAUDE.md compliance finding. Future dispatch prompts must ask planners to
>   commit any script a `mitigate` row relies on.
**End of quote ID-T-50-114.**
**Outcome (agent-prepared reading):** recorded -- open, carried by developer ruling R50-30

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 65 (quote ID-T-50-115):**
> - R50-30-SCRATCH-ROWS -- threat rows T-50-114, T-50-115 and T-50-122 (50-15) name
>   session-scratchpad scripts as their enforcing check, and 50-13 and 50-14 used the same pattern for
>   some rows. The checks ran and their outputs are quoted in the SUMMARYs, but a later reader cannot
>   re-run them. This is a CLAUDE.md compliance finding. Future dispatch prompts must ask planners to
>   commit any script a `mitigate` row relies on.
**End of quote ID-T-50-115.**
**Outcome (agent-prepared reading):** recorded -- open, carried by developer ruling R50-30

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-16-SUMMARY.md at eb5d857f8d line 65 (quote ID-T-50-122):**
> - R50-30-SCRATCH-ROWS -- threat rows T-50-114, T-50-115 and T-50-122 (50-15) name
>   session-scratchpad scripts as their enforcing check, and 50-13 and 50-14 used the same pattern for
>   some rows. The checks ran and their outputs are quoted in the SUMMARYs, but a later reader cannot
>   re-run them. This is a CLAUDE.md compliance finding. Future dispatch prompts must ask planners to
>   commit any script a `mitigate` row relies on.
**End of quote ID-T-50-122.**
**Outcome (agent-prepared reading):** recorded -- open, carried by developer ruling R50-30

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[R50_30] (derived QUESTION-R50_30):**
> The 50-15 threat rows that name session-scratchpad scripts. Ids: T-50-114, T-50-115, T-50-122. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section R50_30. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- R50_30: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- R50_30: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- R50_30: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-R50_30.**

## Section DEBT_B6

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[DEBT_B6] (derived TITLE-DEBT_B6):**
> The 47-DEBT-DISPOSITION.md ids of groups B5 and B6 with owner 51 gate
**End of derived TITLE-DEBT_B6.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[DEBT_B6] (derived COVERS-DEBT_B6):**
> CR40-21
> CR40-22
> CR40R4-16
> CR40R8-01
> CR40R8-03
> CR40R8-04
> The slowest shard, shard-4, ran 3586.83 s
> CR40R5-07
> CR40R5-08
> CR40R5-10
**End of derived COVERS-DEBT_B6.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 200 (quote ID-CR40-21):**
> | `CR40-21` | B6 | OPEN | 51 gate | scoping B6 (40-REVIEW.md Info); D47-03 |
**End of quote ID-CR40-21.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 201 (quote ID-CR40-22):**
> | `CR40-22` | B6 | OPEN | 51 gate | scoping B6 (40-REVIEW.md Info); D47-03 |
**End of quote ID-CR40-22.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 210 (quote ID-CR40R4-16):**
> | `CR40R4-16` | B5 | OPEN | 51 gate | scoping B5; lapse for v6.1 recorded in .planning/v6.1-DISPATCH-RULE.md, template text unchanged, so not closed by record under D47-02 |
**End of quote ID-CR40R4-16.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 215 (quote ID-CR40R8-01):**
> | `CR40R8-01` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-CR40R8-01.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 217 (quote ID-CR40R8-03):**
> | `CR40R8-03` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-CR40R8-03.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 218 (quote ID-CR40R8-04):**
> | `CR40R8-04` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-CR40R8-04.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 219 (quote ID-The-slowest-shard-shard-4-ran-3586-83-s):**
> | `The slowest shard, shard-4, ran 3586.83 s` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-The-slowest-shard-shard-4-ran-3586-83-s.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 223 (quote ID-CR40R5-07):**
> | `CR40R5-07` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-CR40R5-07.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 224 (quote ID-CR40R5-08):**
> | `CR40R5-08` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-CR40R5-08.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 226 (quote ID-CR40R5-10):**
> | `CR40R5-10` | B6 | OPEN | 51 gate | scoping B6; D47-03 |
**End of quote ID-CR40R5-10.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[DEBT_B6] (derived QUESTION-DEBT_B6):**
> The 47-DEBT-DISPOSITION.md ids of groups B5 and B6 with owner 51 gate. Ids: CR40-21, CR40-22, CR40R4-16, CR40R8-01, CR40R8-03, CR40R8-04, "The slowest shard, shard-4, ran 3586.83 s", CR40R5-07, CR40R5-08, CR40R5-10. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section DEBT_B6. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- DEBT_B6: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- DEBT_B6: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- DEBT_B6: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-DEBT_B6.**

## Section DEBT_NOOWN

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[DEBT_NOOWN] (derived TITLE-DEBT_NOOWN):**
> The 47-DEBT-DISPOSITION.md ids with owner 51 gate and no clear owner
**End of derived TITLE-DEBT_NOOWN.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[DEBT_NOOWN] (derived COVERS-DEBT_NOOWN):**
> CR45R2-I2
> 45-07 amended its own commit before any other commit
> The 45-07 judge waives three Phase 40 binding messages
**End of derived COVERS-DEBT_NOOWN.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 287 (quote ID-CR45R2-I2):**
> | `CR45R2-I2` | B21 | OPEN | 51 gate (no clear owner) | scoping B21; linked to CR45-W2 in Phase 48 but named by no v6.1 requirement or criterion |
**End of quote ID-CR45R2-I2.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 292 (quote ID-45-07-amended-its-own-commit-before-any-other-commit):**
> | `45-07 amended its own commit before any other commit` | B22 | OPEN | 51 gate (no clear owner) | scoping B22; named by no v6.1 requirement or criterion |
**End of quote ID-45-07-amended-its-own-commit-before-any-other-commit.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 293 (quote ID-The-45-07-judge-waives-three-Phase-40-binding-messages):**
> | `The 45-07 judge waives three Phase 40 binding messages` | B22 | OPEN | 51 gate (no clear owner) | scoping B22; named by no v6.1 requirement or criterion |
**End of quote ID-The-45-07-judge-waives-three-Phase-40-binding-messages.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[DEBT_NOOWN] (derived QUESTION-DEBT_NOOWN):**
> The 47-DEBT-DISPOSITION.md ids with owner 51 gate and no clear owner. Ids: CR45R2-I2, "45-07 amended its own commit before any other commit", "The 45-07 judge waives three Phase 40 binding messages". Sources and recorded outcomes: 51-REVIEW-PACKET.md, section DEBT_NOOWN. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- DEBT_NOOWN: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- DEBT_NOOWN: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- DEBT_NOOWN: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-DEBT_NOOWN.**

## Section G_V60_GATE

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_V60_GATE] (derived TITLE-G_V60_GATE):**
> The v6.0 closing-gate items and their recorded outcomes
**End of derived TITLE-G_V60_GATE.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_V60_GATE] (derived COVERS-G_V60_GATE):**
> CR45-W2
> T-45-62
> T-43-63
> T-43-64
> CR43-07
> T-44-119
> T-44-120
> T-44-118
> T-44-136
> ACCEPT
> DEBT_ALL
**End of derived COVERS-G_V60_GATE.**

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 75 (quote ID-CR45-W2):**
> **Question as asked:** How do you rule on debt item CR45-W2 (T-45-31, T-45-61), quoted from its source record in the review packet section § DEBT_CR45_W2? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-CR45-W2.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-01

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 89 (quote ID-T-45-62):**
> **Question as asked:** How do you rule on debt item T-45-62, quoted from its source record in the review packet section § DEBT_T45_62? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-45-62.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-01

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 103 (quote ID-T-43-63):**
> **Question as asked:** How do you rule on debt item T-43-63 (GC43-IN-06), quoted from its source record in the review packet section § DEBT_T43_63? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-43-63.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-01

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 117 (quote ID-T-43-64):**
> **Question as asked:** How do you rule on debt item T-43-64, quoted from its source record in the review packet section § DEBT_T43_64? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-43-64.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSTO-01

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 131 (quote ID-CR43-07):**
> **Question as asked:** How do you rule on debt item CR43-07, quoted from its source record in the review packet section § DEBT_CR43_07? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-CR43-07.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-03

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 145 (quote ID-T-44-119):**
> **Question as asked:** How do you rule on debt item T-44-119 (R44-102, R44-104), quoted from its source record in the review packet section § DEBT_T44_119? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-44-119.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 159 (quote ID-T-44-120):**
> **Question as asked:** How do you rule on debt item T-44-120 (R44-101), quoted from its source record in the review packet section § DEBT_T44_120? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-44-120.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-03

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 173 (quote ID-T-44-118):**
> **Question as asked:** How do you rule on debt item T-44-118 (R44-98), quoted from its source record in the review packet section § DEBT_T44_118? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-44-118.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-01

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 187 (quote ID-T-44-136):**
> **Question as asked:** How do you rule on debt item T-44-136 (R44-118), quoted from its source record in the review packet section § DEBT_T44_136? A ruling covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-T-44-136.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-05

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 49 (quote ID-ACCEPT):**
> **Question as asked:** How do you rule on the run service as built, as the review packet shows it? A non-acceptance is recorded and spawns no gap plan in v6.0. If you select 'Do not accept', one follow-up item, ACCEPT_WHY, is asked next so that a reason can be typed. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Accept as built`; `Accept with the carried debt stated`; `Do not accept`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Accept as built"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-ACCEPT.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/46-closing-gate-review-packet-blocking-ruling/46-CHECKPOINT-CLOSING-GATE.md at c89791251b line 201 (quote ID-DEBT-ALL):**
> **Question as asked:** How do you rule on the debt listed in the review packet section § DEBT_ALL, taken as listed? Items ruled before are cited there and are not asked again; to reopen one, type its id and your words under Other. A ruling covers only the debt that section lists. Text typed under Other is recorded verbatim and never mapped onto an option. No option carries a preference.
>
> **Options offered, in order:** `Let stand as listed`; `Fix in the next milestone`; `Not ruling now`
>
> ### Developer Ruling
>
> **Option selected (verbatim):** "Fix in the next milestone"
> **Free-text notes (verbatim):** none
> **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-11-03; not relayed through any subagent.
**End of quote ID-DEBT-ALL.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_V60_GATE] (derived QUESTION-G_V60_GATE):**
> The v6.0 closing-gate items and their recorded outcomes. Ids: CR45-W2, T-45-62, T-43-63, T-43-64, CR43-07, T-44-119, T-44-120, T-44-118, T-44-136, ACCEPT, DEBT_ALL. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_V60_GATE. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_V60_GATE: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_V60_GATE: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_V60_GATE: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_V60_GATE.**

## Section G_V60_C4C5

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_V60_C4C5] (derived TITLE-G_V60_C4C5):**
> The v6.0 close items C4 and C5 and their recorded outcomes
**End of derived TITLE-G_V60_C4C5.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_V60_C4C5] (derived COVERS-G_V60_C4C5):**
> WR41-02
> WR44-03
> CR45R3-W1
> W1
> W2
> W3
> Nyquist
**End of derived COVERS-G_V60_C4C5.**

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-WR41-02):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-WR41-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HCON-01

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-WR44-03):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-WR44-03.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-04

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-CR45R3-W1):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-CR45R3-W1.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-02

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-W1):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-W1.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-06

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-W2):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-W2.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSTO-02

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 85 (quote ID-W3):**
> ## C4 -- Open items the closing gate does not cover
>
> **Question as asked:** The v6.0 audit (0a821c60ea) found items that your closing-gate answers do not cover: WR41-02 (URL case and .git variants give different run ids; it was deferred to Phase 44, which never picked it up), WR44-03 (deferred to tech debt by R44-29 and still needing a design ruling), CR45R3-W1 (carried under R45-07), and four integration warnings W1-W4 (the library run() trusts the caller's consumed_ids; read_journal has no src caller; a stale test name in 43-VALIDATION.md; the working-tree CLAUDE.md differs from HEAD). How should the close treat them?
>
> **Options offered, in order:**
>
> - `Close, carry them` -- "Close with all seven listed under Known Gaps at Close in the archive and MILESTONES.md, for the next milestone. Nothing is fixed in v6.0."
> - `Fix before closing` -- "Do not close yet. Say under Other which items to fix first; the close resumes after that."
>
> **Option selected (verbatim):** "Close, carry them"
**End of quote ID-W3.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HGOV-03

**Quoted verbatim from .planning/v6.0-CLOSE-RULINGS.md at 5268b84527 line 100 (quote ID-Nyquist):**
> ## C5 -- Nyquist validation
>
> **Question as asked:** All seven v6.0 VALIDATION.md files are status draft with wave_0_complete false. 43, 45 and 46 read nyquist_compliant true; 40, 41, 42 and 44 read false. How should the close treat validation?
>
> **Options offered, in order:**
>
> - `Close, carry it` -- "Close with Nyquist recorded as 7 partial under Known Gaps at Close. No /gsd-validate-phase is run."
> - `Validate before closing` -- "Do not close yet. Run /gsd-validate-phase for the four phases that read false (40, 41, 42, 44) first; the close resumes after."
>
> **Option selected (verbatim):** "Close, carry it"
**End of quote ID-Nyquist.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_V60_C4C5] (derived QUESTION-G_V60_C4C5):**
> The v6.0 close items C4 and C5 and their recorded outcomes. Ids: WR41-02, WR44-03, CR45R3-W1, W1, W2, W3, Nyquist. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_V60_C4C5. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_V60_C4C5: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_V60_C4C5: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_V60_C4C5: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_V60_C4C5.**

## Section G_P47

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_P47] (derived TITLE-G_P47):**
> Phase 47: the ids it closed by record or fixed, and the v6.1 dispatch rule
**End of derived TITLE-G_P47.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_P47] (derived COVERS-G_P47):**
> R5-IN42-01
> T-43-12
> T-43-14
> T-43-52
> GC43-IN-08
> HGOV-01
**End of derived COVERS-G_P47.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 235 (quote ID-R5-IN42-01):**
> | `R5-IN42-01` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_store_gates.py:17 docstring, tests/test_run_service_store_gates.py:665 enforcement, tests/test_run_service_store_gates.py:1400 plant; .planning/phases/42-run-store-persistent-lifecycle/42-07-PLAN.md:93 and .planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md:209; test_the_store_offers_no_delete_and_no_overwrite and test_the_no_delete_gate_fires_on_planted_modules[vars_of_tempfile_os] PASSED at 209ef83c27 |
**End of quote ID-R5-IN42-01.**
**Outcome (agent-prepared reading):** recorded -- closed by record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 238 (quote ID-T-43-12):**
> | `T-43-12` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_crash_matrix.py:715; .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md:261; test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation PASSED at 209ef83c27 |
**End of quote ID-T-43-12.**
**Outcome (agent-prepared reading):** recorded -- closed by record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 240 (quote ID-T-43-14):**
> | `T-43-14` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_ledger.py:192 and tests/test_run_service_ledger.py:479; .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-02-PLAN.md:409; both ledger nodes PASSED at 209ef83c27 |
**End of quote ID-T-43-14.**
**Outcome (agent-prepared reading):** recorded -- closed by record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 245 (quote ID-T-43-52):**
> | `T-43-52` | B11 | CLOSED BY RECORD | 47 | tests/test_run_service_crash_matrix.py:794; .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-VERIFICATION.md:261; test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation PASSED at 209ef83c27 |
**End of quote ID-T-43-52.**
**Outcome (agent-prepared reading):** recorded -- closed by record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 7e16f65ce2 line 260 (quote ID-GC43-IN-08):**
> | `GC43-IN-08` | W3 | FIXED IN 47 (D47-06) | 47 | `.planning/phases/43-terminal-records-the-run-entry/43-VALIDATION.md:65` |
**End of quote ID-GC43-IN-08.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HGOV-03

**Quoted verbatim from .planning/v6.1-DISPATCH-RULE.md at 209ef83c27 line 3 (quote ID-HGOV-01):**
> Written 2026-11-04 by an agent (plan 47-01 Task 1, D47-01, HGOV-01) from the developer's start
> rulings Q7 and Q8 in `.planning/v6.1-MILESTONE-START-RULINGS.md`. It records those rulings and adds
> none. It applies to milestone v6.1 only. Every v6.1 executor dispatch prompt cites this file.
**End of quote ID-HGOV-01.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HGOV-01

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_P47] (derived QUESTION-G_P47):**
> Phase 47: the ids it closed by record or fixed, and the v6.1 dispatch rule. Ids: R5-IN42-01, T-43-12, T-43-14, T-43-52, GC43-IN-08, HGOV-01. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P47. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_P47: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_P47: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_P47: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_P47.**

## Section G_P48

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_P48] (derived TITLE-G_P48):**
> Phase 48: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings
**End of derived TITLE-G_P48.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_P48] (derived COVERS-G_P48):**
> CR43-08
> CR43-09
> R48-01
> R48-02
> R48-03
> R48-04
> R48-05
> R48-06
> R48-07
> R48-08
> R48-09
> R48-10
> R48-11
> R48-12
> R48-13
**End of derived COVERS-G_P48.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 254 (quote ID-CR43-08):**
> | `CR43-08` | B13 | OPEN | 48 | scoping B13; HSEAL-02 |
**End of quote ID-CR43-08.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 255 (quote ID-CR43-09):**
> | `CR43-09` | B11 | OPEN | 48 | B11 re-opened at HEAD (Task 2): src/hayes_verify/run_service_entry.py:420 read of retained.INDEX_NAME is not in the :5-8 list (owner reading, see below) |
**End of quote ID-CR43-09.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md at 26756deead line 10 (quote ID-R48-01):**
> ## R48-01, header "WR44-03 code"
>
> **Question as asked:** STOP under Q8 (WR44-03 / D48-05): your ruling said unbound resume inputs refuse with exit 33 or 35 using an existing code, but research (48-RESEARCH.md § 4) found no exact fit. SVC_FIXTURE_MANIFEST_UNREADABLE (exit 35) fits a missing fixture dir and a retained-set mismatch, by the R44-28 and R45 Q3 precedents. A wrong fixture dir or a different corpus reaches it only by stretching 'unreadable'. Bound-file drift has a code only at exit 34 (SVC_BOUND_FILE_DIGEST_MISMATCH), and through main it is refused at 34 before VERIFY anyway. Unbound applicability records (library only) have no refusal code. Which codes?
>
> **Options offered, in order:**
>
> - `35 for fixture/corpus/set, 34 drift (Recommended)` -- "SVC_FIXTURE_MANIFEST_UNREADABLE (35) for a missing or wrong fixture dir, a different corpus and a retained-set mismatch. SVC_BOUND_FILE_DIGEST_MISMATCH (34) for bound-file drift, matching main. Unbound applicability stays 'rebuild differs', sealing FAILED. No new code, and exit 34 is added to the ruling's '33 or 35'."
> - `35 for fixture/corpus/set, drift seals FAILED` -- "The same use of 35, but bound-file drift stays in 'a bound rebuild differs' and seals FAILED, as today. No new code."
> - `One new refusal code at 35` -- "A new, exact reason code (for example SVC_RESUME_INPUTS_UNBOUND) at exit 35 for every unbound cause. The code-set pins change; this authorizes that one code by name."
>
> **Option selected (verbatim):** "35 for fixture/corpus/set, 34 drift (Recommended)"
**End of quote ID-R48-01.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-04

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md at 26756deead line 24 (quote ID-R48-02):**
> ## R48-02, header "F1-F9"
>
> **Question as asked:** Research found nine assertion changes your Phase 48 rulings force but do not name (48-RESEARCH.md § Forced Assertion Changes): F1, a retained-seal test whose name becomes false (the next invocation exits 31, not 33); F2, a disarmed leg's error escapes run() instead of sealing RAISED; F3, a second handler-count pin (test_run_service_ledger.py:635) goes from 2 to 3; F4, T5 is rewritten as the regression guard; F5, four ledger-race tests get a stale-read stand-in in their set-up, assertions kept; F6-F8, three resume tests turn from FAILED interrupted into the refusal envelope; F9, crash-matrix plant-site ordinals move. Under Q8 each is a stop unless authorized. How should they be handled?
>
> **Options offered, in order:**
>
> - `Authorize all nine as listed (Recommended)` -- "Each change is authorized exactly as § Forced Assertion Changes states it, with each test renamed where its name becomes false. Any change beyond these nine is still a stop."
> - `Authorize, but F5 as an assertion change` -- "The same, except the F5 stand-in is treated and reviewed as an assertion change, not set-up, and is listed in the Phase 51 packet."
> - `Ask me item by item` -- "Put each of F1-F9 to you as its own question before 48-01 is dispatched."
>
> **Option selected (verbatim):** "Authorize all nine as listed (Recommended)"
**End of quote ID-R48-02.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md at 26756deead line 38 (quote ID-R48-03):**
> ## R48-03, header "W2 residue"
>
> **Question as asked:** CR45-W2 residue under concurrency: with the check moved before publish, a retained set that changes between the pre-check and _seal still leaves a package beside a FAILED record (the backstop fires after publish). Roadmap criterion 1 needs that residue accepted verbatim if it stays. How should it be ruled?
>
> **Options offered, in order:**
>
> - `Accept the race residue (Recommended)` -- "Accept it as a residual race: the backstop keeps the outer record honest, and the package-beside-FAILED case needs a concurrent change to the retained set. Recorded verbatim, with a threat row carrying accept."
> - `Close it too` -- "Ask the planner for a design that also closes it, for example a re-check of the set inside the publish step. More code; a new design fork if it needs a new code."
>
> **Option selected (verbatim):** "Accept the race residue (Recommended)"
**End of quote ID-R48-03.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md at 26756deead line 51 (quote ID-R48-04):**
> ## R48-04, header "Handler"
>
> **Question as asked:** D48-03 half 1 (records built outside the handler) can be done two ways. Design B flattens the try and moves the coded seals into an else: clause: the RAISED seal moves from ordinal 7 to 4, there is one pin edit, and criterion 5 ('changes in a single commit') is met literally. Design C leaves the seal-site pin unchanged, but one plant key changes ('raised' loses its KeyError element). Which?
>
> **Options offered, in order:**
>
> - `Design B (Recommended)` -- "Flatten the try, with the coded seals in else:. One crash-matrix seal-site pin edit, made in a single commit, and every plant key kept."
> - `Design C` -- "Keep today's site ordinals; change the 'raised' plant key instead. Criterion 5's single pin commit is then read as 'at most once'."
>
> **Option selected (verbatim):** "Design B (Recommended)"
**End of quote ID-R48-04.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-03

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md at 26756deead line 64 (quote ID-R48-05):**
> ## R48-05, header "Cause name"
>
> **Question as asked:** With D48-02 moved before publish, a fixture-only run whose corpus differs from the manifest seals FAILED SVC_FIXTURE_ASSEMBLY_REFUSED with cause RETAINED_OUTER_RECORD_ABSENT, the same cause it carries at HEAD (via package_binding_problem). For a run with no retained set, that cause name misdescribes the problem. What should the cause be?
>
> **Options offered, in order:**
>
> - `Keep the existing cause (Recommended)` -- "Keep RETAINED_OUTER_RECORD_ABSENT, so the FAILED record is byte-identical to HEAD's. The misnomer is stated in the docstring and in the Phase 51 packet."
> - `Add one new cause code` -- "A new, exact cause for a fixture-only corpus difference. The retained cause-code set changes (14 to 15); this authorizes that one code by name."
>
> **Option selected (verbatim):** "Keep the existing cause (Recommended)"
**End of quote ID-R48-05.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-PLAN.md at 26756deead line 77 (quote ID-R48-06):**
> ## R48-06, header "Replay code"
>
> **Question as asked:** Side effect found by research: after Phase 48, replaying a fixture-only binding-refusal record reports REPLAY_STOP_DIFFERS where it reported REPLAY_SEAL_INCONSISTENT at HEAD, because no package now sits beside the FAILED record. No ruling names this. How should it be treated?
>
> **Options offered, in order:**
>
> - `Accept and pin it (Recommended)` -- "Accept the new replay outcome as a consequence of D48-01 and D48-02. A test pins REPLAY_STOP_DIFFERS for that case, and the change is listed in the Phase 51 packet."
> - `Carry to the gate unpinned` -- "Don't pin it now. Report it in the Phase 51 packet for your ruling there."
>
> **Option selected (verbatim):** "Accept and pin it (Recommended)"
**End of quote ID-R48-06.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 255c72dee5 line 7 (quote ID-R48-07):**
> ## R48-07, header "Dup test" (2026-11-04)
>
> **Context.** The 48-01 executor committed its src change alone (3df70246c3; every rehearsed structural
> figure matched) and stopped at Task 1 (D) under template rule 14: the background red-set run
> (`58 failed, 1281 passed in 700.51s`) failed one node outside the pre-registered set,
> `tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing` (`:393`,
> `assert disarmed["reason_code"] == "STORE_RECORD_EXISTS"`; observed `SVC_AUTHORIZATION_ALREADY_CONSUMED`).
> The orchestrator confirmed the cause at `:383-398` (the disarmed leg re-runs with the stale default
> `consumed_ids=frozenset()`) and that the other test files passing `consumed_ids=frozenset()` passed the
> same run.
>
> **Question as asked:** 48-01 stopped after its src commit (3df70246c3): one test outside the pre-registered red set failed. tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing (:383-398) disarms _existing_run and re-runs with a stale empty consumed set. At HEAD the store refused it with STORE_RECORD_EXISTS (exit 33); now D48-06's fresh ledger read journals it as SVC_AUTHORIZATION_ALREADY_CONSUMED (exit 32, and it writes a journal entry). It is the same class as F5 (stale-set callers), which research's list missed. The file is not on 48-01's permitted paths. How should it be handled?
>
> **Options offered, in order:**
>
> - `F5-style stand-in (Recommended)` -- "Add tests/test_run_service_duplicate.py to 48-01's permitted paths for one change: wrap the disarmed _run (:391) in the same stale-read stand-in for store.read_consumed_ids that F5 uses, with every assertion unchanged. 48-01 resumes at Task 2 with this node added to the predicted red set."
> - `Change its assertions` -- "Authorize the disarmed leg's assertions to expect the journal entry: reason SVC_AUTHORIZATION_ALREADY_CONSUMED, exit 32, and a snapshot that grows by that one journal file."
> - `Revisit D48-06 placement` -- "Stop 48-01 here; reconsider where run()'s fresh ledger read sits (for example only when the caller's set is empty), as a new ruling before resuming."
>
> **Option selected (verbatim):** "F5-style stand-in (Recommended)"
**End of quote ID-R48-07.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-06

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 4537ae3d60 line 42 (quote ID-R48-08):**
> ### R48-08, header "Guard"
>
> **Question as asked:** 48-02 stopped after Task 1 (7e9c323622) on a guard denial: the executor's read-only grep over 48-01's scratch files had the interpreter's bare name in its search pattern, and the guard denies that word in any Bash command (as with R47-01's EMS literal). R47-01 covered Phase 47 only. How should executors proceed from here?
>
> **Options offered, in order:**
>
> - `Script files, rest of v6.1 (Recommended)` -- "For the rest of v6.1, any check or search whose text names a guarded literal (the bare interpreter name or the EMS tree path) goes in a scratchpad script file, and the command names only the file. Every guard rule still stands; a denial of anything else is still a stop."
> - `Script files, 48-02 only` -- "The same, for plan 48-02 only; later plans ask again."
> - `Stop Phase 48 here` -- "Leave 48-02 after Task 1; you decide later."
>
> **Option selected (verbatim):** "Script files, rest of v6.1 (Recommended)"
**End of quote ID-R48-08.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 4537ae3d60 line 56 (quote ID-R48-09):**
> ### R48-09, header "Pre-check"
>
> **Question as asked:** The executor flagged a side effect of the committed 48-02 src: the new unbound-inputs pre-check sits inside _existing_run's try, which catches only StoreRefusedError. An uncoded error raised in that pre-check (for example a planted error in _acceptance_digest that isn't one of _READ_ERRORS) now escapes run(), so main answers exit 36. At HEAD such an error sealed FAILED interrupted. The real helpers never raise, and no test exercises it. How should it be handled?
>
> **Options offered, in order:**
>
> - `Fall through to rebuild (Recommended)` -- "An uncoded error inside the pre-check is treated as 'no refusal', so the existing VERIFY rebuild runs and seals FAILED interrupted as at HEAD. A new test plants it and pins that. This is a src change in 48-02's permitted file, with no new code."
> - `Accept, pin exit 36` -- "Keep the committed behaviour; a new test pins that a planted pre-check error gives one envelope with SVC_COMMAND_RAISED_UNEXPECTEDLY and exit 36."
> - `Record only` -- "No code or test change; record it as a residue for the Phase 51 gate."
>
> **Option selected (verbatim):** "Fall through to rebuild (Recommended)"
**End of quote ID-R48-09.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-04

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at f41307dce2 line 76 (quote ID-R48-10):**
> ## R48-10, header "R48-09 redo" (2026-11-04)
>
> **Context.** Resuming under R48-09, the 48-02 executor rehearsed the fall-through in memory before any
> edit (`exec4802-r4809-rehearse.txt`): it needs a fourth `except Exception` handler, so
> `handler_profile` and the module count move from 3 to 4, which R48-09's option text ("no existing
> assertion change") ruled out. The orchestrator's R48-09 option text was wrong on that point; the
> executor stopped under template rule 14 with nothing edited.
>
> **Question as asked:** R48-09 'Fall through to rebuild' can't be built as I described it. My option text wrongly said it needed no existing assertion change. The executor's rehearsal shows the fall-through needs a fourth except-Exception handler, so two pinned counts move from 3 to 4: tests/test_run_service_entry_gates.py:596 (handler_profile) and tests/test_run_service_ledger.py:635 (outside 48-02's permitted paths). Nothing was edited. How should it proceed?
>
> **Options offered, in order:**
>
> - `Fall through, pins 3 to 4 (Recommended)` -- "Keep the ruled behaviour: an uncoded pre-check error falls through to the rebuild and seals FAILED interrupted. Authorize both handler-count pins going from 3 to 4, and add test_run_service_ledger.py to 48-02's permitted paths for that one line. One new test pins the outcome."
> - `Reuse _verified_rebuild's handler` -- "Route the pre-check through _verified_rebuild's existing handler: no new handler and no pin change, but its return contract changes, and stand-ins in the crash matrix (:1784) and resume (:1502) rebind it, so more tests are likely to go red, each a stop to rule on."
> - `Keep exit 36, pin it` -- "Keep the committed behaviour (a planted pre-check error escapes to main's guard). One new test pins one envelope, SVC_COMMAND_RAISED_UNEXPECTEDLY, exit 36. No pin change."
>
> **Option selected (verbatim):** "Fall through, pins 3 to 4 (Recommended)"
**End of quote ID-R48-10.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-04

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 109 (quote ID-R48-11):**
> ### R48-11, header "CR48-01"
>
> **Question as asked:** CR48-01 (Critical, reproduced by me): resuming a fixture-only run (no retained binding) with --retained-set supplied anyway passes the new pre-check, because _retained_target_problem returns None when the manifest's retained_set_sha256 is null. The rebuild then refuses the set, and the run seals FAILED beside a valid package (exit 31); every later call answers STORE_LOG_NOT_INTACT (33), so the run can't be recovered. This contradicts D48-05 / R48-01 and D44-14. How should it be fixed?
>
> **Options offered, in order:**
>
> - `Refuse 35 as a set mismatch (Recommended)` -- "Treat 'a set supplied for a run with no retained binding' as a retained-set mismatch under R48-01: the pre-check returns SVC_FIXTURE_MANIFEST_UNREADABLE (35) and leaves the run open (the CR45R2-W3 precedent). No new code. Add one named test, plus a load-bearing leg. Done as a gap plan, 48-04."
> - `Ignore the extra set` -- "On a fixture-only run's resume, ignore a supplied set and rebuild from the fixture alone, so the run seals SEALED. No new code, but a supplied input is silently ignored."
> - `Carry to the gate` -- "Record it as an open Critical for the Phase 51 gate; no fix in Phase 48."
>
> **Option selected (verbatim):** "Refuse 35 as a set mismatch (Recommended)"
**End of quote ID-R48-11.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSEAL-04

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 123 (quote ID-R48-12):**
> ### R48-12, header "Warnings" (multi-select)
>
> **Question as asked:** Which of the four warnings should the gap plan fix? WR48-01: _run_opened's docstring says uncoded errors are caught in 'three places only'; since R48-10 there are four. WR48-02: two docstring claims are false: 'a None means a bound rebuild differs' and the pre-check helpers 'do not raise'. WR48-03: test_the_rebuild_target_recheck_is_load_bearing no longer proves its rule; removing _verified_rebuild's backstop leaves it green. The fix is a new leg that disarms only the pre-check. WR48-04: the D48-07 read-list gate checks only which four functions read, so a new unnamed read inside one of them still passes; the fix pins the read call sites themselves.
>
> **Options offered, in order:**
>
> - `WR48-01 docstring` -- "Correct the handler list to four places."
> - `WR48-02 docstrings` -- "Correct both false claims."
> - `WR48-03 new leg` -- "Add a load-bearing leg that disarms only _verify_inputs_refusal, so the _verified_rebuild backstop is proved. This is a new test; selecting it authorizes it by name."
> - `WR48-04 pin read sites` -- "Strengthen the read-list gate to pin each read call site (per function, by count), so a new unnamed read fails. This changes the gate's assertions; selecting it authorizes that by name."
>
> **Options selected (verbatim):** "WR48-01 docstring, WR48-02 docstrings, WR48-03 new leg, WR48-04 pin read sites"
**End of quote ID-R48-12.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/48-entry-seal-path/48-RULINGS-EXECUTE.md at 9ca6acd1e2 line 138 (quote ID-R48-13):**
> ### R48-13, header "Info"
>
> **Question as asked:** The five Info items (IN48-01: the R48-09 fall-through skips the whole pre-check chain; IN48-02: a document without bindings is re-coded, reachable only through a stand-in; IN48-03: one coded-seal test can't tell two sites apart; IN48-04: the placement rule sees only literal globals()["_seal"] calls; IN48-05: F6's second leg asserts less than a dedicated test does). How should they be handled?
>
> **Options offered, in order:**
>
> - `Carry to the gate (Recommended)` -- "List all five in the Phase 51 packet as disclosed; no change in Phase 48."
> - `Fix IN48-03 too` -- "Also split the shared target key so the test distinguishes the two seal sites; the rest go to the gate."
>
> **Option selected (verbatim):** "Carry to the gate (Recommended)"
**End of quote ID-R48-13.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_P48] (derived QUESTION-G_P48):**
> Phase 48: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings. Ids: CR43-08, CR43-09, R48-01, R48-02, R48-03, R48-04, R48-05, R48-06, R48-07, R48-08, R48-09, R48-10, R48-11, R48-12, R48-13. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P48. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_P48: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_P48: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_P48: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_P48.**

## Section G_P49

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_P49] (derived TITLE-G_P49):**
> Phase 49: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings
**End of derived TITLE-G_P49.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_P49] (derived COVERS-G_P49):**
> IN41-01
> IN41-02
> IN41-03
> IN41-04
> IN41-06
> IN41-07
> R2-IN42-02
> CR43-10
> GC43-IN-05
> GC43-IN-07
> GC43B-IN-01
> GC43B-IN-02
> GC43C-IN-01
> GC43C-IN-02
> GC43C-IN-03
> GC43D-IN-01
> GC43D-IN-02
> GC43D-IN-03
> GC43D-IN-04
> CR45-I1
> CR45-I2
> CR45-I3
> CR45-I4
> CR45-I5
> CR45R3-I1
> CR45R3-I2
> R49-01
> R49-02
> R49-03
> R49-04
> R49-05
> R49-06
**End of derived COVERS-G_P49.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 227 (quote ID-IN41-01):**
> | `IN41-01` | B7 | OPEN | 49 | scoping B7; HCON-02 |
**End of quote ID-IN41-01.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 73 (quote OUT-IN41-01):**
> - IN41-01 (HCON-02, D49-02, recorded): comment at `src/hayes_verify/run_service_request.py:201`.
**End of quote OUT-IN41-01.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HCON-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 228 (quote ID-IN41-02):**
> | `IN41-02` | B7 | OPEN | 49 | scoping B7; HCON-02 |
**End of quote ID-IN41-02.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 75 (quote OUT-IN41-02):**
> - IN41-02 (HCON-02, D49-02, recorded): docstring at `src/hayes_verify/run_service_request.py:13`.
**End of quote OUT-IN41-02.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HCON-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 229 (quote ID-IN41-03):**
> | `IN41-03` | B7 | OPEN | 49 | scoping B7; HCON-02 |
**End of quote ID-IN41-03.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 76 (quote OUT-IN41-03):**
> - IN41-03 (HCON-02, D49-02, fixed): `src/hayes_verify/run_service_lifecycle.py:66` (guard 68-72).
**End of quote OUT-IN41-03.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HCON-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 230 (quote ID-IN41-04):**
> | `IN41-04` | B7 | OPEN | 49 | scoping B7; HCON-02 |
**End of quote ID-IN41-04.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 79 (quote OUT-IN41-04):**
> - IN41-04 (HCON-02, D49-02, recorded): docstring at `src/hayes_verify/run_service_lifecycle.py:80`.
**End of quote OUT-IN41-04.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HCON-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 232 (quote ID-IN41-06):**
> | `IN41-06` | B7 | OPEN | 49 | scoping B7; HCON-02 |
**End of quote ID-IN41-06.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 81 (quote OUT-IN41-06):**
> - IN41-06 (HCON-02, D49-02, recorded): comment at `tests/test_run_service_request.py:387`.
**End of quote OUT-IN41-06.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HCON-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 233 (quote ID-IN41-07):**
> | `IN41-07` | B7 | OPEN | 49 | scoping B7; HCON-02 |
**End of quote ID-IN41-07.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 82 (quote OUT-IN41-07):**
> - IN41-07 (HCON-02, D49-02, recorded): `src/hayes_verify/run_service_request.py:286`, and the same
**End of quote OUT-IN41-07.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HCON-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 234 (quote ID-R2-IN42-02):**
> | `R2-IN42-02` | B9 | OPEN | 49 | scoping B9; HSTO-02 |
**End of quote ID-R2-IN42-02.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 88 (quote OUT-R2-IN42-02):**
> - R2-IN42-02 (HSTO-02, D49-04, fixed): `src/hayes_verify/run_service_store.py:458`.
**End of quote OUT-R2-IN42-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HSTO-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 256 (quote ID-CR43-10):**
> | `CR43-10` | B14 | OPEN | 49 | scoping B14; HTRM-02 |
**End of quote ID-CR43-10.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 99 (quote OUT-CR43-10):**
> - CR43-10 (HTRM-02, D49-07, fixed): `src/hayes_verify/run_service_terminal.py:387`
**End of quote OUT-CR43-10.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 258 (quote ID-GC43-IN-05):**
> | `GC43-IN-05` | B15 | OPEN | 49 | scoping B15; HTRM-02 (owner reading, see below) |
**End of quote ID-GC43-IN-05.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 103 (quote OUT-GC43-IN-05):**
> - GC43-IN-05 (HTRM-02, D49-07 as narrowed by R49-04, closed by R44-14 change 1): no sentence was
**End of quote OUT-GC43-IN-05.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 259 (quote ID-GC43-IN-07):**
> | `GC43-IN-07` | B15 | OPEN | 49 | scoping B15; HTRM-02 (owner reading, see below) |
**End of quote ID-GC43-IN-07.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 107 (quote OUT-GC43-IN-07):**
> - GC43-IN-07 (HTRM-02, D49-07, recorded): docstring at `src/hayes_verify/run_service_entry.py:95`.
**End of quote OUT-GC43-IN-07.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 261 (quote ID-GC43B-IN-01):**
> | `GC43B-IN-01` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43B-IN-01.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 109 (quote OUT-GC43B-IN-01):**
> - GC43B-IN-01 (HTRM-02, D49-08 B-01, R49-02, fixed): `tests/test_run_service_entry_gates.py:20`
**End of quote OUT-GC43B-IN-01.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 262 (quote ID-GC43B-IN-02):**
> | `GC43B-IN-02` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43B-IN-02.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 111 (quote OUT-GC43B-IN-02):**
> - GC43B-IN-02 (HTRM-02, D49-08 B-02, fixed): `tests/test_run_service_entry_gates.py:597`
**End of quote OUT-GC43B-IN-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 263 (quote ID-GC43C-IN-01):**
> | `GC43C-IN-01` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43C-IN-01.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 113 (quote OUT-GC43C-IN-01):**
> - GC43C-IN-01 (HTRM-02, D49-08 C-01, fixed): plants at `tests/test_run_service_entry.py:1160`
**End of quote OUT-GC43C-IN-01.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 264 (quote ID-GC43C-IN-02):**
> | `GC43C-IN-02` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43C-IN-02.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 115 (quote OUT-GC43C-IN-02):**
> - GC43C-IN-02 (HTRM-02, D49-08 C-02, recorded): `tests/test_run_service_replay.py:678` (leg 4).
**End of quote OUT-GC43C-IN-02.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 265 (quote ID-GC43C-IN-03):**
> | `GC43C-IN-03` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43C-IN-03.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 117 (quote OUT-GC43C-IN-03):**
> - GC43C-IN-03 (HTRM-02, D49-08 C-03, fixed): comment at `tests/test_run_service_entry.py:1036`
**End of quote OUT-GC43C-IN-03.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 266 (quote ID-GC43D-IN-01):**
> | `GC43D-IN-01` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43D-IN-01.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 119 (quote OUT-GC43D-IN-01):**
> - GC43D-IN-01 (HTRM-02, D49-08 D-01, fixed): `tests/test_run_service_replay.py:777`
**End of quote OUT-GC43D-IN-01.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 267 (quote ID-GC43D-IN-02):**
> | `GC43D-IN-02` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43D-IN-02.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 121 (quote OUT-GC43D-IN-02):**
> - GC43D-IN-02 (HTRM-02, D49-08 D-02, fixed): `tests/test_run_service_replay.py:761` (all five
**End of quote OUT-GC43D-IN-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 268 (quote ID-GC43D-IN-03):**
> | `GC43D-IN-03` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43D-IN-03.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 123 (quote OUT-GC43D-IN-03):**
> - GC43D-IN-03 (HTRM-02, D49-08 D-03, fixed): `tests/test_run_service_replay.py:750`
**End of quote OUT-GC43D-IN-03.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 269 (quote ID-GC43D-IN-04):**
> | `GC43D-IN-04` | B16/B17 | OPEN | 49 | scoping B16/B17; HTRM-02 and Phase 49 criterion 3 "each GC43 item" (owner reading, see below) |
**End of quote ID-GC43D-IN-04.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 125 (quote OUT-GC43D-IN-04):**
> - GC43D-IN-04 (HTRM-02, D49-08 D-04, fixed): docstring at `tests/test_run_service_replay.py:612`.
**End of quote OUT-GC43D-IN-04.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 281 (quote ID-CR45-I1):**
> | `CR45-I1` | B19 | OPEN | 49 | scoping B19; HRET-03 |
**End of quote ID-CR45-I1.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 137 (quote OUT-CR45-I1):**
> - CR45-I1 (HRET-03, D49-11, recorded): docstring at `src/hayes_verify/run_service_retained.py:182`.
**End of quote OUT-CR45-I1.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 282 (quote ID-CR45-I2):**
> | `CR45-I2` | B19 | OPEN | 49 | scoping B19; HRET-03 |
**End of quote ID-CR45-I2.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 140 (quote OUT-CR45-I2):**
> - CR45-I2 (HRET-03, D49-11, fixed): `src/hayes_verify/run_service_retained.py:475`. Tests
**End of quote OUT-CR45-I2.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 283 (quote ID-CR45-I3):**
> | `CR45-I3` | B19 | OPEN | 49 | scoping B19; HRET-03 (owner reading, see below) |
**End of quote ID-CR45-I3.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 143 (quote OUT-CR45-I3):**
> - CR45-I3 (HRET-03, D49-11, fixed): `src/hayes_verify/run_service_entry.py:389`. Test
**End of quote OUT-CR45-I3.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 284 (quote ID-CR45-I4):**
> | `CR45-I4` | B19 | OPEN | 49 | scoping B19; HRET-03 |
**End of quote ID-CR45-I4.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 146 (quote OUT-CR45-I4):**
> - CR45-I4 (HRET-03, D49-11, fixed): `src/hayes_verify/run_service_retained.py:150`
**End of quote OUT-CR45-I4.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 285 (quote ID-CR45-I5):**
> | `CR45-I5` | B19 | OPEN | 49 | scoping B19; HRET-03 |
**End of quote ID-CR45-I5.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 150 (quote OUT-CR45-I5):**
> - CR45-I5 (HRET-03, D49-11, fixed): `schemas/run_service_manifest.schema.json:166`. Test
**End of quote OUT-CR45-I5.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 291 (quote ID-CR45R3-I1):**
> | `CR45R3-I1` | B19/B20 | OPEN | 49 | scoping B19/B20; HRET-03 |
**End of quote ID-CR45R3-I1.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 152 (quote OUT-CR45R3-I1):**
> - CR45R3-I1 (HRET-03, D49-11, fixed with CR45-I4): `src/hayes_verify/run_service_retained.py:150`.
**End of quote OUT-CR45R3-I1.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 295 (quote ID-CR45R3-I2):**
> | `CR45R3-I2` | B19/B20 | OPEN | 49 | scoping B19/B20; HRET-03 |
**End of quote ID-CR45R3-I2.**
**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-HARDENING-RECORD.md at f8662d2902 line 154 (quote OUT-CR45R3-I2):**
> - CR45R3-I2 (HRET-03, D49-11, recorded): docstring at `src/hayes_verify/run_service_entry.py:1874`.
**End of quote OUT-CR45R3-I2.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HRET-03

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md at 227b037dcb line 12 (quote ID-R49-01):**
> ## R49-01, header "F1-F7"
>
> **Question as asked:** Phase 49 research (49-RESEARCH.md § Forced Assertion Changes) ran every ruled change in memory over 1490 run-service + v6 tests and found 7 assertion/set-up changes your D49 rulings force but do not name. F1 (D49-03): resume helper _unmatched publishes the other-bytes package before the SEALED record (set-up only, 3 tests). F2 (D49-06): replay_test:215, a swapped SEALED package replays REPLAY_SEAL_INCONSISTENT instead of REPLAY_PACKAGE_DIFFERS. F3 (D49-06): resume:1322 disarmed pre_fix stand-in drops the new finding so the leg still proves the D44-08 check (set-up only). F4 (D49-06): terminal:451 count 11+6+13 -> 11+6+14. F5 (D49-06): terminal:715 SEAL_FINDING_CODES[-1] becomes the new code, presence code at [-2]. F6 (D49-07): terminal:231-243 22_rows case also sets the extra row's condition control_id (set-up only). F7 (D49-07): terminal:418-419 mutation count 46 -> 47 with one new label. Under Q8 each is a stop. How should they be handled?
>
> **Options offered, in order:**
>
> - `Authorize all seven as listed (Recommended)` -- "Each change authorized exactly as the research table states it; no test needs renaming. Any change beyond these seven is still a stop."
> - `Authorize, but F2 reviewed separately` -- "Authorize F1, F3-F7; F2 (a replay code change, not set-up or count) is listed for the Phase 51 packet as an assertion change and reviewed there."
> - `Ask me item by item` -- "Put each of F1-F7 to you as its own question before any plan is dispatched."
>
> **Option selected (verbatim):** "Authorize all seven as listed (Recommended)"
**End of quote ID-R49-01.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md at 227b037dcb line 26 (quote ID-R49-02):**
> ## R49-02, header "B-01 read"
>
> **Question as asked:** D49-08 B-01 extends the entry location gate (tests/test_run_service_entry_gates.py) to scan ImportFrom aliases and getattr/__import__ calls with string arguments, and says a new hit at HEAD is a developer stop. Read 'by name' (the string names a LOCATION_NAMES member), there are 0 new hits at HEAD. Read as 'any string argument', there are 3 (st_reparse_tag twice, winerror once), which would make it a stop. The review's example names a location call. Which reading governs?
>
> **Options offered, in order:**
>
> - `By name, 0 hits (Recommended)` -- "The gate flags a getattr/__import__ string only when it names a location call; docstring qualified 'by name'. Plans pre-register 0 new hits at HEAD. No stop."
> - `Any string, allowlist the 3` -- "The gate flags every string argument; the 3 measured hits (st_reparse_tag x2, winerror) are named in an explicit allowlist in the test, and any further hit fails."
> - `Any string, and stop` -- "Any-string reading; the 3 hits are a stop to be ruled individually before 49-03 is dispatched."
>
> **Option selected (verbatim):** "By name, 0 hits (Recommended)"
**End of quote ID-R49-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-PLAN.md at 227b037dcb line 40 (quote ID-R49-03):**
> ## R49-03, header "Gate fails"
>
> **Question as asked:** The D49-12 gate (run-service + v6 + every test_demo0_*.py, est. 1.5-2.5 h, single background run) will very likely show 2 failures already present before Phase 49: test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value and ::test_a_stale_provenance_value_is_detected (the recurring 'DEMO-0 provenance reads live EMS HEAD' pair; research saw them under the mutants too). What should the gate's pass criterion be?
>
> **Options offered, in order:**
>
> - `Pass if only those 2 fail (Recommended)` -- "Gate passes when every failure is exactly those two named nodes, recorded verbatim with the EMS HEAD observed; any other failure fails the gate. No fix in Phase 49; carried to the Phase 51 gate."
> - `Any failure stops for me` -- "The gate records the result and stops for your ruling if anything fails, including those two."
> - `Fix them in Phase 49` -- "Add a plan to make the provenance tests stable against EMS HEAD movement. This widens Phase 49 scope beyond the carried debt."
>
> **Option selected (verbatim):** "Pass if only those 2 fail (Recommended)"
**End of quote ID-R49-03.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md at b92487fd9c line 19 (quote ID-R49-04):**
> ## R49-04, header "GC43-IN-05"
>
> **Question as asked:** Plan 49-05 stopped before making any edit. D49-07 says to 'document GC43-IN-05' with this entry-docstring sentence: 'with an absent store root, unbound records answer 34 while bound records answer 33, because the applicability copy runs before the store root check'. That sentence is false at HEAD. Phase 44's R44-14 change 1 moved the store-root read (store.read_consumed_ids, run_service_entry.py:1740) ahead of the applicability copy. The run docstring already says 'a refused store root answers 33 before an applicability (34) or fixture (35) refusal', and test_run_service_duplicate.py::test_a_refused_store_root_answers_33_before_a_34_or_35_refusal pins that order and passes. How should GC43-IN-05 be handled? Every other 49-05 item is unaffected.
>
> **Options offered, in order:**
>
> - `Closed by R44-14 (Recommended)` -- "No new GC43-IN-05 sentence is written, because the run docstring already states the current order. 49-05 makes every other item as planned, including GC43-IN-07. The 49-06 hardening record lists GC43-IN-05 as closed by R44-14 change 1 and cites the duplicate test."
> - `Reword to current order` -- "Write a GC43-IN-05 sentence in the entry docstring where the plan puts it, stating the current order instead: an absent store root answers 33 before any 34 or 35 refusal, per R44-14 change 1 and the duplicate test. The rest of 49-05 is made as planned."
> - `Hold 49-05 for me` -- "49-05 and 49-06 do not run until you have looked at it. The stopped attempt's SUMMARY is kept as the record."
>
> **Option selected (verbatim):** "Closed by R44-14 (Recommended)"
**End of quote ID-R49-04.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTRM-02

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md at 20be0db555 line 38 (quote ID-R49-05):**
> ## R49-05, header "replace gate"
>
> The resumed 49-05 executor (attempt 2) committed Task 1's src change as a1dd8bc25d. Its red-set run
> then gave `1 failed, 1395 passed`, where the plan had predicted an empty red set. It stopped, and
> its report is kept verbatim in `49-05-STOP-2.md`. The orchestrator reproduced the failure from the
> run output: the only failing node was
> `tests/test_run_service_retained_closure.py::test_the_retained_module_calls_no_writing_function`,
> with first item `run_service_retained.py:347: call replace`, and `"replace"` is a member of
> `BANNED_CALLS` in `tests/test_run_service_store_gates.py`. One question was asked in the main
> session on 2026-11-05.
>
> **Question as asked:** Plan 49-05 Task 1 (commit a1dd8bc25d) produced one red test the plan did not predict: test_run_service_retained_closure.py::test_the_retained_module_calls_no_writing_function. D49-10's alias rule is written as segment.lower().replace('.', '').replace('_', '').replace('-', '') at run_service_retained.py:347, and the gate bans any call named 'replace' because Path.replace is a write. This is the gate working correctly; the plan stated the rule but not how to spell it. How should this be handled?
>
> **Options offered, in order:**
>
> - `Respell with re.sub (Recommended)` -- "Change only line 347 to re.sub('[._-]', '', segment.lower()) == 'retained'. re is already imported, sub is not banned, and the executor's measurement gave the same verdicts on the 8 spellings and 24 sources. The gate and all tests stay unchanged. Lands as a fix(49-05) commit before Tasks 2-3, and the red-set run is repeated and must be empty."
> - `Respell with str.translate` -- "The same approach, using segment.lower().translate(str.maketrans('', '', '._-')) instead. translate is not banned either."
> - `Hold 49-05 for me` -- "HEAD stays at a1dd8bc25d with the one red test, and nothing else runs until you have looked at it."
>
> **Option selected (verbatim):** "Respell with re.sub (Recommended)"
**End of quote ID-R49-05.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HRET-02

**Quoted verbatim from .planning/phases/49-contract-store-terminal-retained-hardening/49-RULINGS-EXECUTE.md at e43bd86d93 line 61 (quote ID-R49-06):**
> ## R49-06, header "Gate timeouts"
>
> The 49-06 executor ran the D49-12 gate once, in the background and uncut. The final line was
> `4 failed, 2636 passed in 6863.76s (1:54:23)`. Its check printed `PROBLEM failure outside R49-03`
> for two nodes, then `GATE FAIL`. It stopped before Task 2, and its report is kept verbatim in
> `49-06-STOP-1.md`. The orchestrator reproduced the two outside failures at HEAD ec0c2c37d9 by
> running `tests/test_demo0_terminal_determinism.py` alone. Both nodes raised
> `subprocess.TimeoutExpired` at 180 s (180.03 s and 180.06 s), and the file's other 11 nodes passed.
> One question was asked in the main session on 2026-11-05.
>
> **Question as asked:** Plan 49-06's D49-12 gate ended with '4 failed, 2636 passed in 6863.76s', so it fails under R49-03 ('any other failure fails the gate'). Two failures are the R49-03 provenance pair. The other two are tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist and ::test_a_non_volatile_or_sibling_difference_between_builds_is_detected. Each is a subprocess.TimeoutExpired at the 180 s _SUMMARY_BUILD_TIMEOUT, not an assertion. I reproduced both running that file alone (180.03 s and 180.06 s; the other 11 nodes pass). Both nodes are already in known_failed_ids (SUITE-MEASURE-PHASE-39/40/45). The v6.0 Phase 46 gate failed the same '4 failed' way with exactly these nodes. Phase 26 deferred-items records the same timeout. Phases 47-49 changed only src/hayes_verify/run_service_*.py, and no demo0_* module or stream_git_object_provider references run_service. How should the gate be judged?
>
> **Options offered, in order:**
>
> - `Accept as known (Recommended)` -- "The gate passes with these four failures: the R49-03 pair plus the two determinism timeout nodes, all four already in known_failed_ids. No rerun and no code or test change. The 49-06 executor adds the two nodes to its check's ALLOWED_FAILURES under this ruling, re-judges the same g49.txt output, and finishes Task 2 (record and check). The timeouts are carried as debt to the Phase 51 gate."
> - `Rerun after fixing timeout` -- "Raise _SUMMARY_BUILD_TIMEOUT in tests/test_demo0_terminal_determinism.py (a test-file edit outside the 49-06 permitted paths, authorized by this ruling) and rerun the whole D49-12 gate, another ~2 h. The original R49-03 criterion stands."
> - `Hold Phase 49 for me` -- "Nothing further runs. The stopped 49-06 SUMMARY and the check file stay uncommitted in place until you look."
>
> **Option selected (verbatim):** "Accept as known (Recommended)"
**End of quote ID-R49-06.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_P49] (derived QUESTION-G_P49):**
> Phase 49: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings. Ids: IN41-01, IN41-02, IN41-03, IN41-04, IN41-06, IN41-07, R2-IN42-02, CR43-10, GC43-IN-05, GC43-IN-07, GC43B-IN-01, GC43B-IN-02, GC43C-IN-01, GC43C-IN-02, GC43C-IN-03, GC43D-IN-01, GC43D-IN-02, GC43D-IN-03, GC43D-IN-04, CR45-I1, CR45-I2, CR45-I3, CR45-I4, CR45-I5, CR45R3-I1, CR45R3-I2, R49-01, R49-02, R49-03, R49-04, R49-05, R49-06. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P49. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_P49: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_P49: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_P49: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_P49.**

## Section G_P50

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_P50] (derived TITLE-G_P50):**
> Phase 50: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings
**End of derived TITLE-G_P50.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_P50] (derived COVERS-G_P50):**
> CR40-04
> CR40-05
> CR40-06
> CR40-09
> CR40-14
> CR40-15
> CR40-16
> CR40-17
> CR40-18
> CR40-19
> CR40-20
> CR40R4-08
> CR40R4-09
> CR40R4-10
> CR40R4-11
> CR40R4-12
> CR40R4-13
> CR40R4-14
> CR40R4-15
> CR40R4-17
> CR40R7-02
> CR40R7-03
> CR40R7-04
> CR40R8-02
> CR40R5-03
> CR40R5-04
> CR40R5-06
> CR40R5-09
> IN41-05
> R5-IN42-02
> R5-IN42-03
> CR43-11
> UR44-07
> CR45R2-I1
> CR45R2-I3
> The 13 known failing ids are pre-existing and unchanged
> R50-01
> R50-02
> R50-03
> R50-04
> R50-05
> R50-06
> R50-07
> R50-08
> R50-09
> R50-10
> R50-11
> R50-12
> R50-13
> R50-14
> R50-15
> R50-16
> R50-19
> R50-20
> R50-21
> R50-22
> R50-23
> R50-24
> R50-26
> R50-28
> R50-29
> R50-30
**End of derived COVERS-G_P50.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 189 (quote ID-CR40-04):**
> | `CR40-04` | B1 | OPEN | 50 | scoping B1; HTST-04 |
**End of quote ID-CR40-04.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 102 (quote OUT-CR40-04):**
> | CR40-04 | D50-10 | recorded: limit in `gate_plan_problems`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1271` (function `:1268`) |
**End of quote OUT-CR40-04.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 190 (quote ID-CR40-05):**
> | `CR40-05` | B2 | OPEN | 50 | scoping B2; HTST-04 |
**End of quote ID-CR40-05.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 103 (quote OUT-CR40-05):**
> | CR40-05 | D50-10 | recorded: limit in `touched_paths`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_completeness.py:69` (function `:64`) |
**End of quote OUT-CR40-05.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 191 (quote ID-CR40-06):**
> | `CR40-06` | B2 | OPEN | 50 | scoping B2; HTST-04 |
**End of quote ID-CR40-06.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 104 (quote OUT-CR40-06):**
> | CR40-06 | D50-10 | recorded: limit in `manifest_change`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_completeness.py:209` (function `:206`) |
**End of quote OUT-CR40-06.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 192 (quote ID-CR40-09):**
> | `CR40-09` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40-09.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 87 (quote OUT-CR40-09):**
> | CR40-09 | D50-09 | fixed: xfail and xpass ids outside the expected set are reported, test `test_union_check_reports_xfail_and_xpass_ids`; the skip half is closed by record (below) | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:432-435`; `tests/test_suite_shard_six_tools.py:429`; skip half `scripts/suite_shard_tools.py:423-431` |
**End of quote OUT-CR40-09.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 193 (quote ID-CR40-14):**
> | `CR40-14` | B1 | OPEN | 50 | scoping B1; HTST-04 |
**End of quote ID-CR40-14.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 105 (quote OUT-CR40-14):**
> | CR40-14 | D50-10 | recorded: limit in `record_answer`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1157` (function `:1140`) |
**End of quote OUT-CR40-14.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 194 (quote ID-CR40-15):**
> | `CR40-15` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
**End of quote ID-CR40-15.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 106 (quote OUT-CR40-15):**
> | CR40-15 | D50-10 | recorded: limit in `preamble_digest`'s docstring (placement: see Agent readings) | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:989` (function `:982`) |
**End of quote OUT-CR40-15.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 195 (quote ID-CR40-16):**
> | `CR40-16` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
**End of quote ID-CR40-16.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 107 (quote OUT-CR40-16):**
> | CR40-16 | D50-10 | recorded: limit in `_valid_date`'s new docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:912` (function `:909`) |
**End of quote OUT-CR40-16.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 196 (quote ID-CR40-17):**
> | `CR40-17` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
**End of quote ID-CR40-17.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 108 (quote OUT-CR40-17):**
> | CR40-17 | D50-10 | recorded: limit in `record_answer`'s docstring: an empty typed answer counts as asked | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1160` (function `:1140`) |
**End of quote OUT-CR40-17.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 197 (quote ID-CR40-18):**
> | `CR40-18` | B1 | OPEN | 50 | scoping B1 (40-REVIEW.md Info); HTST-04 |
**End of quote ID-CR40-18.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 109 (quote OUT-CR40-18):**
> | CR40-18 | D50-10 | recorded: limit in `record_answer`'s docstring | 50-06, `831d11536d` | `tests/test_suite_shard_signed_list.py:1161` (function `:1140`) |
**End of quote OUT-CR40-18.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 198 (quote ID-CR40-19):**
> | `CR40-19` | B4 | OPEN | 50 | scoping B4 (40-REVIEW.md Info); HTST-04 |
**End of quote ID-CR40-19.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 116 (quote OUT-CR40-19):**
> | CR40-19 | D50-11 | fixed: the nine are pinned by literal `KNOWN_NINE`; the test name is kept (D40-07) | 50-04, `b36cc8b8e3` | `tests/test_suite_shard_six_tools.py:77`; assert `tests/test_suite_shard_six_tools.py:449` in `:445` |
**End of quote OUT-CR40-19.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 199 (quote ID-CR40-20):**
> | `CR40-20` | B4 | OPEN | 50 | scoping B4 (40-REVIEW.md Info); HTST-04 |
**End of quote ID-CR40-20.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 93 (quote OUT-CR40-20):**
> | CR40-20 | D50-09 (tool half), D50-11 (test half) | tool half fixed: a repeated junit stem is refused, test `test_the_junit_helpers_refuse_two_known_files_with_one_stem`; test half fixed: the stray text goes straight to `file_case_counts_from_xml` in `test_merged_junit_seconds_equal_the_sum_of_the_inputs` | 50-04, `9d373614b9`, `b36cc8b8e3` | tool `scripts/suite_shard_tools.py:95-108`; `tests/test_suite_shard_six_tools.py:223`; test half `tests/test_suite_shard_six_tools.py:210` (in `:192`) |
**End of quote OUT-CR40-20.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 202 (quote ID-CR40R4-08):**
> | `CR40R4-08` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-08.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 88 (quote OUT-CR40R4-08):**
> | CR40R4-08 | D50-09, R50-01 | fixed: a `duplicates N` problem line only when the whole repeats an id, test `test_union_check_prints_a_duplicates_problem_only_when_the_whole_repeats_an_id` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:642-644`; `tests/test_suite_shard_six_tools.py:717` |
**End of quote OUT-CR40R4-08.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 203 (quote ID-CR40R4-09):**
> | `CR40R4-09` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-09.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 94 (quote OUT-CR40R4-09):**
> | CR40R4-09 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:266` |
**End of quote OUT-CR40R4-09.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 204 (quote ID-CR40R4-10):**
> | `CR40R4-10` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-10.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 95 (quote OUT-CR40R4-10):**
> | CR40R4-10 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:269` |
**End of quote OUT-CR40R4-10.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 205 (quote ID-CR40R4-11):**
> | `CR40R4-11` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-11.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 96 (quote OUT-CR40R4-11):**
> | CR40R4-11 | D50-09 | recorded: procedure stated limit; `CEILING` keeps exit 1 | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:273` |
**End of quote OUT-CR40R4-11.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 206 (quote ID-CR40R4-12):**
> | `CR40R4-12` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-12.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 97 (quote OUT-CR40R4-12):**
> | CR40R4-12 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:275` |
**End of quote OUT-CR40R4-12.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 207 (quote ID-CR40R4-13):**
> | `CR40R4-13` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-13.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 98 (quote OUT-CR40R4-13):**
> | CR40R4-13 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:277` |
**End of quote OUT-CR40R4-13.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 208 (quote ID-CR40R4-14):**
> | `CR40R4-14` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-14.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 99 (quote OUT-CR40R4-14):**
> | CR40R4-14 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:280` |
**End of quote OUT-CR40R4-14.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 209 (quote ID-CR40R4-15):**
> | `CR40R4-15` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R4-15.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 89 (quote OUT-CR40R4-15):**
> | CR40R4-15 | D50-09 | code half fixed: `collect-check` reports an empty whole, test `test_collect_check_reports_an_empty_whole`; procedure half recorded: the stated-limits sentence | 50-04, `9d373614b9`, `b36cc8b8e3`; 50-06, `0f57cb40f1` | `scripts/suite_shard_tools.py:628-629`; `tests/test_suite_shard_six_tools.py:737`; `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:288` |
**End of quote OUT-CR40R4-15.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 211 (quote ID-CR40R4-17):**
> | `CR40R4-17` | B5 | OPEN | 50 | scoping B5; HTST-04 (owner reading, see below) |
**End of quote ID-CR40R4-17.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 101 (quote OUT-CR40R4-17):**
> | CR40R4-17 | D50-09 | recorded: procedure sentence holding `a signed manifest edit` | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:286` |
**End of quote OUT-CR40R4-17.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 212 (quote ID-CR40R7-02):**
> | `CR40R7-02` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R7-02.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 92 (quote OUT-CR40R7-02):**
> | CR40R7-02 | D50-09 | fixed: the collect-only output is read once, test `test_measure_record_reads_the_collect_only_file_once` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:721`; `tests/test_suite_shard_six_tools.py:1354` |
**End of quote OUT-CR40R7-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 213 (quote ID-CR40R7-03):**
> | `CR40R7-03` | B4 | OPEN | 50 | scoping B4; HTST-04 |
**End of quote ID-CR40R7-03.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 115 (quote OUT-CR40R7-03):**
> | CR40R7-03 | D50-11 | fixed: two plants, the byte in a `FAILED ... -` tail and inside an id, test `test_a_non_utf8_byte_in_a_failed_tail_parses_and_in_an_id_fails_closed` (a pinning test, no RED, as predicted) | 50-04, `b36cc8b8e3` | `tests/test_suite_shard_six_tools.py:1319` |
**End of quote OUT-CR40R7-03.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 214 (quote ID-CR40R7-04):**
> | `CR40R7-04` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R7-04.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 119 (quote OUT-CR40R7-04):**
> | CR40R7-04 | none (closed by record, `50-CONTEXT.md:240-247`) | closed by record: the review's fix is "None required. Disclose" | none | `40-REVIEW-R7.md:139-150` |
**End of quote OUT-CR40R7-04.**
**Outcome (agent-prepared reading):** recorded -- closed by record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 216 (quote ID-CR40R8-02):**
> | `CR40R8-02` | B4 | OPEN | 50 | scoping B4; HTST-04 |
**End of quote ID-CR40R8-02.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 117 (quote OUT-CR40R8-02):**
> | CR40R8-02 | D50-11 | fixed: the local `eleven` is renamed `expected` | 50-04, `b36cc8b8e3` | `tests/test_suite_shard_six_tools.py:1193` (in `:1181`) |
**End of quote OUT-CR40R8-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 220 (quote ID-CR40R5-03):**
> | `CR40R5-03` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R5-03.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 100 (quote OUT-CR40R5-03):**
> | CR40R5-03 | D50-09 | recorded: procedure stated limit | 50-06, `0f57cb40f1` | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md:283` |
**End of quote OUT-CR40R5-03.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 221 (quote ID-CR40R5-04):**
> | `CR40R5-04` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R5-04.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 90 (quote OUT-CR40R5-04):**
> | CR40R5-04 | D50-09 | fixed: `commit_ok` requires type `commit` and drops `GIT_*`, test `test_commit_ok_refuses_an_annotated_tag_and_ignores_git_dir` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:678-690`; `tests/test_suite_shard_six_tools.py:1057` |
**End of quote OUT-CR40R5-04.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 222 (quote ID-CR40R5-06):**
> | `CR40R5-06` | B3 | OPEN | 50 | scoping B3; HTST-04 |
**End of quote ID-CR40R5-06.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 91 (quote OUT-CR40R5-06):**
> | CR40R5-06 | D50-09 | fixed: the tool's docstring says "Launches no test run", test `test_the_tool_docstring_says_it_launches_no_test_run` | 50-04, `9d373614b9`, `b36cc8b8e3` | `scripts/suite_shard_tools.py:1`; `tests/test_suite_shard_six_tools.py:242` |
**End of quote OUT-CR40R5-06.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 225 (quote ID-CR40R5-09):**
> | `CR40R5-09` | B4 | OPEN | 50 | scoping B4; HTST-04 |
**End of quote ID-CR40R5-09.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 120 (quote OUT-CR40R5-09):**
> | CR40R5-09 | none (closed by record, `50-CONTEXT.md:240-247`) | closed by record: the review rates the deviation "acceptable" | none | `40-REVIEW-R5.md:325-340` |
**End of quote OUT-CR40R5-09.**
**Outcome (agent-prepared reading):** recorded -- closed by record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 231 (quote ID-IN41-05):**
> | `IN41-05` | B8 | OPEN | 50 | scoping B8; HTST-03 (owner reading, see below) |
**End of quote ID-IN41-05.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 121 (quote OUT-IN41-05):**
> | IN41-05 | D50-07 | fixed: the HEAD leg, test `test_every_pinned_file_has_its_opening_blob_at_head` | 50-03, `bd54f9159b` | `tests/test_run_service_pins.py:233` |
**End of quote OUT-IN41-05.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-03

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 236 (quote ID-R5-IN42-02):**
> | `R5-IN42-02` | B10 | OPEN | 50 | scoping B10; HTST-04 |
**End of quote ID-R5-IN42-02.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 111 (quote OUT-R5-IN42-02):**
> | R5-IN42-02 | D50-11, R50-03 | fixed: loads and `_bindings_of` resolve in the binding scope, tests `test_a_namespace_name_is_resolved_in_its_binding_scope` and `test_the_namespace_scope_rule_is_load_bearing` | 50-05, `fa2be5a67d` | `tests/test_run_service_store_gates.py:668` (`_resolving_scope`); `tests/test_run_service_store_gates.py:649` (`_bindings_of`); tests `tests/test_run_service_store_gates.py:1915`, `:1929` |
**End of quote OUT-R5-IN42-02.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 237 (quote ID-R5-IN42-03):**
> | `R5-IN42-03` | B10 | OPEN | 50 | scoping B10; HTST-04 |
**End of quote ID-R5-IN42-03.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 112 (quote OUT-R5-IN42-03):**
> | R5-IN42-03 | D50-11, R50-03 | fixed: one report per name, asserted by the bound-twice leg of `test_a_namespace_name_is_resolved_in_its_binding_scope` | 50-05, `fa2be5a67d` | `tests/test_run_service_store_gates.py:716`; `tests/test_run_service_store_gates.py:1915` |
**End of quote OUT-R5-IN42-03.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 257 (quote ID-CR43-11):**
> | `CR43-11` | B16 | OPEN | 50 | scoping B16; HTST-04 |
**End of quote ID-CR43-11.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 110 (quote OUT-CR43-11):**
> | CR43-11 | D50-11, R50-02 | fixed: the five undriven exits are driven under a recorder that also sees `values` and `len`, test `test_the_five_undriven_exits_read_no_environment_variable_at_run_time`; no environment read was found | 50-05, `7706484edd`, `20c2e40361` | `tests/test_run_service_command.py:894`; `UNDRIVEN_OUTCOMES` `tests/test_run_service_command.py:245`; recorder `tests/test_run_service_command.py:472-479` |
**End of quote OUT-CR43-11.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 270 (quote ID-UR44-07):**
> | `UR44-07` | B17 | OPEN | 50 | scoping B17; HTST-04 |
**End of quote ID-UR44-07.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 118 (quote OUT-UR44-07):**
> | UR44-07 | D50-08 | recorded: this record's UR44-07 addendum (five accept, two re-pointed); parts 1-2 closed by record | 50-06, this record's commit | `44-SECURITY.md:97-110`; rows `44-SECURITY.md:367`, `:368`, `:372`, `:382`, `:388`, `:389`, `:393` |
**End of quote OUT-UR44-07.**
**Outcome (agent-prepared reading):** recorded -- recorded in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 286 (quote ID-CR45R2-I1):**
> | `CR45R2-I1` | B20 | OPEN | 50 | scoping B20; HTST-04 |
**End of quote ID-CR45R2-I1.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 113 (quote OUT-CR45R2-I1):**
> | CR45R2-I1 | D50-11 | fixed: renamed to `test_replay_of_a_failed_retained_run_keeps_its_bound_cause` (see the rename section) | 50-05, `5dcdd7ff7a` | `tests/test_run_service_retained_recovery.py:296` |
**End of quote OUT-CR45R2-I1.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 288 (quote ID-CR45R2-I3):**
> | `CR45R2-I3` | B20 | OPEN | 50 | scoping B20; HTST-04 |
**End of quote ID-CR45R2-I3.**
**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-GOVERNANCE-RECORD.md at 1a0d10f762 line 114 (quote OUT-CR45R2-I3):**
> | CR45R2-I3 | D50-11 | fixed in part: the docstring sentence says the `from ... import` branches are unproven; in part closed by record (the existing comment, below); residual accepted as T-50-43 | 50-05, `5dcdd7ff7a` | `tests/test_run_service_retained_gates.py:538-539`; comment `tests/test_run_service_retained_gates.py:540-541` |
**End of quote OUT-CR45R2-I3.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 294 (quote ID-The-13-known-failing-ids-are-pre-existing-and-unchanged):**
> | `The 13 known failing ids are pre-existing and unchanged` | B23 | OPEN | 50 | scoping B23; HXF-01/HXF-02 |
**End of quote ID-The-13-known-failing-ids-are-pre-existing-and-unchanged.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 14 (quote ID-R50-01):**
> ## R50-01, header "S2 count"
>
> **Question as asked:** S2 (D50-09, CR40R4-08). The ruled fix prints 'the distinct count beside the length' in union-check's summary line. That line is pinned by exact equality at tests/test_suite_shard_six_tools.py:589 ('whole {count} runs [...] failed 13') and :1056-1057. An unconditional extra field changes both pinned assertions, which D50-09 ('no existing assertion changes') did not name. How should CR40R4-08 be done?
>
> **Options offered, in order:**
> - `Print only when they differ (Recommended)` -- "The summary line is unchanged when the run has no duplicate ids, which is the pinned case. When duplicates exist, a separate 'duplicates N' problem line is printed, and a new named test plants a duplicate. :589 and :1056-1057 stay unchanged."
> - `Always print, change the pins` -- "Add 'distinct N' to every summary line, and authorize changing the :589 and :1056-1057 expected strings to match."
> - `Record CR40R4-08 as a limit` -- "No code change. CR40R4-08 joins the procedure's Stated limits with the other recorded B3 items."
>
> **Option selected (verbatim):** "Print only when they differ (Recommended)"
**End of quote ID-R50-01.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 25 (quote ID-R50-02):**
> ## R50-02, header "S3 env"
>
> **Question as asked:** S3 (D50-11, CR43-11). The new outcome tuple for the five undriven exits (pre-run 35, mid-run 33, RAISED, PUBLISH_REFUSED, 36) needs a NEW test, because tests/test_run_service_command.py:810 asserts the observed cases equal OUTCOMES. Recording values/__len__ changes the shared _RecordingEnviron (:383-412), which the existing test at :795 also uses. If a newly driven path is found to read the environment, that is a src defect no Phase 50 plan may fix. How should CR43-11 be done?
>
> **Options offered, in order:**
> - `New test, extend recorder; src read is a stop (Recommended)` -- "Add a new test driving the five exits with its own tuple, so OUTCOMES and :810 are unchanged. Extend _RecordingEnviron to record values/__len__; the existing :795 test must still pass unchanged. If any newly driven path reads env, the executor stops and reports it as a src finding for you; nothing in src is edited."
> - `New test, separate recorder` -- "As the first option, but with a new recorder subclass, so _RecordingEnviron stays byte-unchanged and :795 is untouched. A src env read is still a stop."
> - `Record CR43-11 only` -- "No test change. The undriven exits and the recorder's blind spots are recorded with file:line and carried to the Phase 51 gate."
>
> **Option selected (verbatim):** "New test, extend recorder; src read is a stop (Recommended)"
**End of quote ID-R50-02.**
**Outcome (agent-prepared reading):** fixed -- fixed in v6.1 under HTST-04

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 36 (quote ID-R50-03):**
> ## R50-03, header "S4 scope"
>
> **Question as asked:** S4 (D50-11, R5-IN42-02). The ruled change resolves each load to its binding scope in the namespace rule (tests/test_run_service_store_gates.py:658-695). Research measured in memory that this does not clear the review's own reproduction: the nested-walk count in _bindings_of (:644-646) still reports 'bound more than once'. Scoping _bindings_of too isn't named, and the load-bearing leg at :1826 monkeypatches it. With or without the change, all 79 plants keep their message; only namespace_bound_twice goes from 2 messages to 1, and :1824 still holds. How should it be done?
>
> **Options offered, in order:**
> - `Scope both, keep :1826 leg (Recommended)` -- "Scope both the load resolution and _bindings_of's walk to their binding scope, so the review's reproduction clears. A new named test plants it, and the :1826 load-bearing leg still monkeypatches _bindings_of and still fails as before. Authorizes namespace_bound_twice going from 2 messages to 1 and the new test; the other 78 plants are unchanged."
> - `Loads only, record the rest` -- "Make exactly the ruled change (loads by scope). The _bindings_of nested-walk residual is recorded with file:line as carried debt. namespace_bound_twice goes 2 to 1."
> - `Record R5-IN42-02 only` -- "No change to the namespace rule. R5-IN42-02 is recorded with file:line; R5-IN42-03 (one report per name) still lands as ruled."
>
> **Option selected (verbatim):** "Scope both, keep :1826 leg (Recommended)"
**End of quote ID-R50-03.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 47 (quote ID-R50-04):**
> ## R50-04, header "Prose"
>
> **Question as asked:** S5-S7 (prose only). Three ruled changes leave prose that would become false, and the rulings didn't name it. S5: the pins module docstring (tests/test_run_service_pins.py:7-8) states the CRLF tolerance as intended (D50-07). S6: crash-matrix comments :8875 and :9136-9137 describe the old comparison (D50-07). S7: crash-matrix :8991-9006 and :9109-9110 say other spellings are accepted under R44-102 (D50-06). None of these is an assertion. How should they be handled?
>
> **Options offered, in order:**
> - `Rewrite to match (Recommended)` -- "Each passage is rewritten in the same plan as its code change, to state the new behaviour and cite D50-06/D50-07. Comments and docstrings only, with no assertion change. The pins-file text rule (no 'subprocess', no other 40-hex literal, :186-189) still holds."
> - `Append a correction line` -- "Leave the old text in place and add one line after each passage, noting it is superseded by D50-06/D50-07."
>
> **Option selected (verbatim):** "Rewrite to match (Recommended)"
**End of quote ID-R50-04.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 57 (quote ID-R50-05):**
> ## R50-05, header "S8 EMS"
>
> **Question as asked:** S8 (D50-14 ordering). D50-14 says your `!` EMS record (HEAD, branch, porcelain count of C:\temp\standars\ems) runs 'before the first HXF plan and after the last'. Plan 50-01, the diagnosis, is itself an HXF plan, and its one 13-id run and its timed demo0_summary build both read the EMS tree read-only. Disclosure: research already ran the 13 ids once (13 failed in 1137.64s) and read ems\.git\HEAD with the Read tool, before any bracket. Where does EMS record #1 go?
>
> **Options offered, in order:**
> - `Before 50-01 (Recommended)` -- "Record #1 is your `!` command before 50-01 starts, so the diagnosis's EMS-reading runs fall inside the bracket. Record #2 follows the last HXF fix plan. The research run is disclosed in the diagnosis as having run before the bracket. The command uses `git --no-optional-locks` so it can't write the EMS index."
> - `Before the first fix plan` -- "50-01 runs outside the bracket and is disclosed as such. Record #1 is taken after the F3 checkpoint, before the first HXF fix plan."
> - `Before 50-01 and after the checkpoint too` -- "Three records: before 50-01, after the checkpoint and after the last fix plan. Each pair must be equal."
>
> **Option selected (verbatim):** "Before 50-01 (Recommended)"
**End of quote ID-R50-05.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 68 (quote ID-R50-06):**
> ## R50-06, header "S1 list"
>
> **Question as asked:** S1 (D50-04, conditional on the F3 checkpoint). If any id is ruled fixed at the checkpoint, making the new live constant the default of union-check and measure-record breaks at least 12 of the 26 tests in tests/test_suite_shard_six_tools.py. They build plants from EXPECTED_FAILED_IDS and call the defaults (e.g. :361-371, :530-571, :589, :625-626, :680-682, :967-968, :1056-1057). The prior-record re-check at scripts/suite_shard_tools.py:811-813 also reads EXPECTED_FAILED_IDS, which D50-04 didn't name as a default. If all 13 are kept, nothing moves, provided the new constant equals EXPECTED_FAILED_IDS in the same order. When should this be ruled?
>
> **Options offered, in order:**
> - `Rule at the checkpoint (Recommended)` -- "The 50-02 fix-or-keep checkpoint also asks, only if any id is ruled fixed, how the six_tools plants and the :811-813 re-check follow. It quotes the measured set of affected tests. If all 13 are kept, the new constant equals EXPECTED_FAILED_IDS in order, and nothing moves."
> - `Pre-authorize now` -- "If any id is ruled fixed, the six_tools tests that build plants from the defaults are re-pointed to the historical EXPECTED_FAILED_IDS by passing it explicitly; :811-813 keeps reading the historical list for the committed records. Authorizes those named re-points only."
>
> **Option selected (verbatim):** "Rule at the checkpoint (Recommended)"
**End of quote ID-R50-06.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at d5427ae87f line 78 (quote ID-R50-07):**
> ## R50-07, header "Nyq evidence"
>
> **Question as asked:** Nyquist evidence (D50-13). The record-first pass sets both flags true where every requirement row maps to a 'passing named test'. About 25 test files named in 40-46-VALIDATION.md are outside the D50-15 gate run, so no ruled run gives them fresh passing evidence. What counts as passing evidence?
>
> **Options offered, in order:**
> - `One extra background run (Recommended)` -- "One background run of exactly the test files the seven VALIDATION files name that the D50-15 gate didn't cover, after the last code commit and before the Nyquist edits, pre-registered as 0 failed apart from listed known ids. Its summary line is cited per file."
> - `Fold into the D50-15 gate` -- "Widen the D50-15 gate run to include those files, so one run serves both."
> - `Existence at HEAD only` -- "A row maps when its named test exists at HEAD. Pass evidence is cited from the latest committed run that included it; rows with no such run become residuals for you."
>
> **Option selected (verbatim):** "One extra background run (Recommended)"
**End of quote ID-R50-07.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-PLAN.md at 5762221deb line 89 (quote ID-R50-08):**
> ## R50-08, header "More prose"
>
> The plan check (round 1, 2026-11-06) found two docstrings that R50-04 does not name. One more
> question was asked in the main session.
>
> **Question as asked:** The plan check found two more prose passages that R50-04 ('Rewrite to match', which covered S5-S7) doesn't name. (1) In 50-05, scoping _bindings_of under R50-03 makes its docstring false: tests/test_run_service_store_gates.py:645 'How many times `name` is bound anywhere inside `scope`'. (2) In 50-03, the planner appends one sentence to _frame_introspection's docstring so it describes the three new D50-06 rules. Both are docstrings only, with no assertion change. How should they be handled?
>
> **Options offered, in order:**
> - `Rewrite to match, as R50-04 (Recommended)` -- "Both docstrings are rewritten in the same plan as their code change, to state the new behaviour and cite R50-03 / D50-06. Comments and docstrings only, with no assertion change. Any further prose found false during execution is a stop."
> - `Leave them; disclose only` -- "Neither docstring is edited. The 50-05 SUMMARY discloses that the _bindings_of docstring is now inaccurate, with file:line, carried as debt."
>
> **Option selected (verbatim):** "Rewrite to match, as R50-04 (Recommended)"
**End of quote ID-R50-08.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at c16e55c891 line 9 (quote ID-R50-09):**
> ## R50-09, header "50-01 stop"
>
> **The stop.** The 50-01 executor finished Tasks 2 and 3. It made two commits: the check at
> e38c051266, then the diagnosis, alone, at 3f3fccc7d0. It then stopped under template rule 14 at
> Task 3's last acceptance check. `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` and
> `ls "$PH"/50-*-PLAN.md | wc -l` each printed 7 where 6 was registered.
>
> **Orchestrator reproduction at 3f3fccc7d0.** The seven matches are `50-01-PLAN.md` through
> `50-06-PLAN.md`, plus `50-RULINGS-PLAN.md`. Exactly 6 files match `^50-\d\d-PLAN\.md$`, and no
> HXF fix plan exists.
>
> **Question as asked:** Plan 50-01 stopped at its last acceptance check. T-50-06 expects `git ls-files -- "$PH/50-*-PLAN.md" | wc -l` and `ls "$PH"/50-*-PLAN.md | wc -l` to print 6; both printed 7. The seventh match is 50-RULINGS-PLAN.md, the planning-rulings record committed before the plans, which the glob also catches. Measured: exactly 6 files match ^50-\d\d-PLAN\.md$ (50-01..06), and no HXF fix plan exists. Every other 50-01 figure matched: 13 failed in 1094.13s with each cause as registered, check self-test 10/10, PROBLEMS 0, and the diagnosis committed alone at 3f3fccc7d0. How should the stop be judged?
>
> **Options offered, in order:**
>
> - `Glob over-match; accept (Recommended)` -- "The 7 is 6 numbered plans plus 50-RULINGS-PLAN.md, so T-50-06's intent (no fix plan before the diagnosis commit) is met. Record it as ruling R50-09 in 50-RULINGS-EXECUTE.md with the measured file list, commit the 50-01 SUMMARY, and mark 50-01 done. No file is edited. Later plans and the re-plan use the numbered pattern 50-[0-9][0-9]-PLAN.md for plan counts."
> - `Hold for me` -- "50-01's two commits stay as they are, and nothing further runs until you look."
>
> **Option selected (verbatim):** "Glob over-match; accept (Recommended)"
**End of quote ID-R50-09.**
**Outcome (agent-prepared reading):** developer-accepted -- accepted by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 46377a5544 line 31 (quote ID-R50-10):**
> ## R50-10, header "Stale line"
>
> **The stop.** The 50-03 executor made its three task commits: 33e369cce0, bd54f9159b and
> 66140ce14d. It then stopped on a guard denial: a read-only grep whose pattern contained the word
> "pytest". The orchestrator did not rerun that grep. It ran the plan's remaining checks itself:
> partition plus line length gave `19 passed in 33.07s`, and the S13 floor read shard-6 `1666`, as
> registered. The executor also asked for one judgement, which goes under R50-08's stop rule: the
> comment at `tests/test_run_service_crash_matrix.py:9264`.
>
> **Question as asked:** 50-03 is otherwise complete:
> - 3 task commits;
> - crash matrix 693 passed, pins + retained_gates 22 passed, all 39 run-service files 1413 passed;
> - partition + line length 19 passed;
> - shard-6 floor 1666, as registered;
> - every RED in memory.
> The executor stopped on a guard denial: a read-only grep whose pattern contained the word 'pytest'. I ran the two remaining checks myself and did not rerun that grep. One judgement remains under R50-08 ('Any further prose found false during execution is a stop'). The Phase 44 comment at tests/test_run_service_crash_matrix.py:9264 says 'This test asserts that no tracked src file does; the blob test is unchanged (T-44-107b).' Since 50-03, the paragraph's earlier sentence (:9260) says 'D50-07 limits the CR-stripped match to the seven allowlisted paths', so 'the blob test is unchanged' now reads as false in the present tense. The executor left it as a historical statement and asked for confirmation. How should it be handled?
>
> **Options offered, in order:**
>
> - `Rewrite in a small follow-up commit (Recommended)` -- "One comment-only edit, under R50-08: ':9264' becomes 'the blob test is unchanged by 44-22 (T-44-107b); D50-07 later limited its CR stripping'. It is committed alone before 50-04, and the crash matrix runs once more in the background. No assertion changes."
> - `Leave it, historical` -- "The comment stays as written and is read as describing 44-22. The 50-03 SUMMARY records your ruling."
>
> **Option selected (verbatim):** "Rewrite in a small follow-up commit (Recommended)"
**End of quote ID-R50-10.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 3007882d36 line 57 (quote ID-R50-11):**
> ## R50-11, header "EMS #2"
>
> The six initial plans are complete (50-06 at 1a0d10f762). The plan check's W10 left the ordering of
> EMS record #2 as an open item for the re-plan (`50-06-SUMMARY.md`). One question was asked in the
> main session on 2026-11-06, before the re-plan.
>
> **Question as asked:** Re-plan ordering (W10). All 13 expected failures were kept, so no HXF fix plan is needed. The remaining Phase 50 work is: the D50-04 constant (equal to EXPECTED_FAILED_IDS, in order, as R50-06 says when all are kept), your EMS record #2, the R50-07 extra run over the VALIDATION-named test files, the D50-15 gate run, and the D50-13 Nyquist pass with its end checkpoint. D50-14 places record #2 'after the last' HXF plan. R50-05 put record #1 before 50-01 precisely so the EMS-reading runs fall inside the bracket. Both the R50-07 run and the D50-15 gate run tests that read the EMS tree read-only (the 13-id files, DEMO-0). Where does EMS record #2 go?
>
> **Options offered, in order:**
>
> - `After the gate (Recommended)` -- "Order: D50-04 constant plan, then the R50-07 run, then the D50-15 gate, then your `!` EMS record #2, then Nyquist and its end checkpoint. Every EMS-reading Phase 50 run then falls between record #1 and record #2, and the two records must be equal for SC4."
> - `After the constant, as D50-14 reads` -- "Record #2 comes right after the D50-04 constant plan, the last HXF plan. The R50-07 run and the D50-15 gate fall outside the bracket, and that is disclosed in the record."
> - `Both points` -- "Record #2 after the constant, plus record #3 after the gate. All three must be equal."
>
> **Option selected (verbatim):** "After the gate (Recommended)"
**End of quote ID-R50-11.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 1f6f1887db line 75 (quote ID-R50-12):**
> ## R50-12, header "R50-07 files"
>
> The re-plan's 50-08 has a scope reading that is the planner's, not a ruling. One question was asked
> in the main session on 2026-11-06, while the plan check was running.
>
> **Question as asked:** R50-07 scope. Your ruling R50-07 is 'One extra background run (Recommended)': one run of 'exactly the test files the seven VALIDATION files name that the D50-15 gate didn't cover'. Measured by the planner: 40-46-VALIDATION.md name 21 test files outside the gate by explicit path. They also name the glob `tests/test_demo0_*.py`, which matches 29 more files outside the gate. The planner's reading, not a ruling, includes the glob's files: 50 files, an estimated 1.5-3 h, pre-registered 0 failed. With only the 21, rows citing the glob would have no fresh run evidence and would become residuals for you at the 50-12 checkpoint. Which files does the R50-07 run cover?
>
> **Options offered, in order:**
>
> - `All 50, glob included (Recommended)` -- "The run covers the 21 explicit files and the 29 files the tests/test_demo0_*.py glob matches, so every VALIDATION row the gate doesn't cover gets fresh pass evidence. One background run, about 1.5-3 h."
> - `Explicit 21 only` -- "Only the 21 explicitly named files. Rows that cite only the demo0 glob have no fresh evidence and come to you as residuals at the 50-12 checkpoint. Shorter run."
>
> **Option selected (verbatim):** "All 50, glob included (Recommended)"
**End of quote ID-R50-12.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 71cf3f6aaf line 96 (quote ID-R50-13):**
> ## R50-13, header "50-08 stop"
>
> **The stop.** The 50-08 executor ran the R50-07 extra run (50 files, R50-12) once, in the
> background, from P0 = 54805027d2. Its final summary line was `2 failed, 1460 passed in 4797.60s
> (1:19:57)` where `0 failed` was registered. It stopped under template rule 14 and committed
> nothing. The orchestrator reproduced the result by running
> `tests/test_demo1b_consumption_record.py` alone, which printed `2 failed, 23 passed in 38.18s`.
> The two failures were `test_no_test_writes_the_real_consumption_record` (`:1207`) and
> `test_the_binding_reach_sweep_fires_on_planted_sources` (`:1638`). Both flag
> `tests/test_run_service_retained_gaps.py:240`, which commit 094eed0d83 (49-05) added.
>
> **Question as asked:** Plan 50-08 stopped. The R50-07 extra run over 50 files ended '2 failed, 1460 passed in 4797.60s', where 0 failed was registered. I reproduced it by running the one file alone: '2 failed, 23 passed'. Both failures are in tests/test_demo1b_consumption_record.py, a v4.1 sweep that only allows the real run-directory name 'demo1b-riskmvp-' in three listed test files (the _FRAGMENT_HOMES tuple at :681-688). Phase 49's commit 094eed0d83 (plan 49-05, D49-09) added tests/test_run_service_retained_gaps.py:236-242. That code builds the path to evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses and reads the 12 recorded provenance files read-only. Phase 49 closed verified without running this sweep. None of the 13 kept expected failures is involved, and the other 49 files had 0 failures. How should this be handled?
>
> **Options offered, in order:**
>
> - `Add it as a measured home (Recommended)` -- "A one-line edit to the sweep: tests/test_run_service_retained_gaps.py becomes a fourth home of the 'demo1b-riskmvp-' fragment only, not of the record or marker fragments. It is committed alone as a fix for a Phase 49 defect, disclosed in the 50-08 record and carried into Phase 49's record of debt. Then this file and retained_gaps rerun in the background, and must pass. The 50 files are not rerun. 50-08 resumes from its record task, with the run's 2 failures and this ruling stated."
> - `Rewrite the 49-05 test` -- "Leave the sweep as it is and change test_run_service_retained_gaps.py so it no longer names the real run directory. For example, it could read a copied fixture of the 12 provenance files. This is a larger change that a new small plan would carry, with its own red/green."
> - `Hold for me` -- "Nothing is committed. 50-08 stays stopped with the uncommitted check file, and nothing further runs until you look."
>
> **Option selected (verbatim):** "Add it as a measured home (Recommended)"
**End of quote ID-R50-13.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at a03f8d96e6 line 119 (quote ID-R50-14):**
> ## R50-14, header "CR50-C1"
>
> **Context.** The Phase 50 code review (`50-REVIEW.md`, committed at 802509eccb) found one Critical.
> The orchestrator reproduced it with the reviewer's probe, which flips
> `NAMESPACE_SCOPE_RESOLUTION_ARMED` in memory only. `namespace_binding_problems` returned `[]` for all
> five plants under the R50-03 scoping, and 2-3 problems each under P0.
>
> **Question as asked:** Phase 50 code review CR50-C1 (Critical, reproduced by the orchestrator): R50-03's new scope resolution in tests/test_run_service_store_gates.py:622-730 makes the namespace-binding rule return [] for five plants the P0 rule caught (a parameter default, a lambda default, a decorator, a dead `global` binding, a dead `nonlocal` binding), e.g. `namespace = globals(); def g(namespace=namespace): return namespace.get("o"+"s")`. How should it be closed?
>
> **Options offered, in order:**
>
> - `Gap plan: fix in Phase 50 (Recommended)` -- "Recommended because the standing rule is to close a Critical before a phase closes. A gap plan makes scope resolution evaluate defaults/decorators in the enclosing scope and treat global/nonlocal as the outer binding, adds the five plants as must-fail cases, and re-runs the affected test files (and the gate, if you rule it)."
> - `Revert rule (c) to P0` -- "A gap plan restores the P0 any-scope binding rule, which caught all five plants, and drops R50-03's scoping. Whatever R50-03 was meant to allow is refused again."
> - `Carry to Phase 51 gate` -- "Nothing changes in Phase 50. CR50-C1 is listed open in the Phase 51 packet, and Phase 50 closes with a known Critical."
>
> **Option selected (verbatim):** "Gap plan: fix in Phase 50 (Recommended)"
**End of quote ID-R50-14.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at a03f8d96e6 line 138 (quote ID-R50-15):**
> ## R50-15, header "Warnings"
>
> **Question as asked:** CR50-W1 (suite_shard_tools.py --prior-record re-check still requires EXPECTED_FAILED_IDS while the record writes V61_EXPECTED_FAILED_IDS; latent while all 13 are kept), CR50-W2 (CRLF_WORKING_TREE_ALLOWLIST pinned by no test, can widen silently), CR50-W3 (D50-06 frame-introspection rules miss builtins.breakpoint(), __import__("pdb"), import_module("pdb"), getattr(builtins,"breakpoint"), sys.breakpointhook()). How should these be handled?
>
> **Options offered, in order:**
>
> - `Fix all three in the gap plan (Recommended)` -- "Recommended because each one fixes without changing an existing assertion: the record re-check reads V61, the allowlist gets a value-and-length pin, and the five variants become new must-fail cases."
> - `Fix W1 and W2; carry W3` -- "Fix the latent record bug and the allowlist pin; list W3 for the Phase 51 gate."
> - `Carry all three to Phase 51` -- "No change in Phase 50; all three are listed as open debt in the Phase 51 packet."
>
> **Option selected (verbatim):** "Fix all three in the gap plan (Recommended)"
**End of quote ID-R50-15.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at a03f8d96e6 line 152 (quote ID-R50-16):**
> ## R50-16, header "Info + rerun"
>
> **Question as asked:** CR50-I1..I5 are info-level (I1: xfail lines with a reason are untested; I2: collect-check misses repeated ids; I3: the read-once test counts only read_bytes; I4: a default checked by source substring; I5: same-file line citations in comments). And if any test file changes, what re-measurement closes it?
>
> **Options offered, in order:**
>
> - `Carry info; rerun changed files (Recommended)` -- "Recommended to keep the fix surface small. I1-I5 are listed as debt for Phase 51. After the fixes, only the changed test files are re-run in the background (under an hour), with their results recorded. The full D50-15 gate is left to Phase 51's governed suite."
> - `Carry info; rerun full D50-15 gate` -- "I1-I5 are carried. After the fixes, the 57-file D50-15 gate is re-run in the background (hours) and must show the same 13 kept failures and no others."
> - `Fix info too; rerun gate` -- "The gap plan also fixes I1-I5, then re-runs the full D50-15 gate."
>
> **Option selected (verbatim):** "Carry info; rerun changed files (Recommended)"
**End of quote ID-R50-16.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 6a389d99c5 line 196 (quote ID-R50-19):**
> ## R50-19, header "R2 Criticals"
>
> **Context.** Round-2 review `50-REVIEW-R2.md` (committed 50e3c6f400). The orchestrator reproduced both
> Criticals on the venv's Python 3.12.10: rule (c) returns `[]` for a lambda in a default, a lambda in
> a decorator, and a PEP 695 bound, while the R50-14 default plant still reports.
>
> **Question as asked:** Round-2 review of the Phase 50 gap fixes (50-REVIEW-R2.md, committed 50e3c6f400) found 2 new Criticals in 50-13's CR50-C1 fix, both reproduced by the orchestrator on the venv's Python 3.12.10 (rule (c) returns [] for each). CR50R2-C1: a lambda inside a parameter default or a decorator still resolves into the decorated function's own scope, e.g. `def g(f=lambda: namespace.get('o'+'s')): namespace = 0`. The reviewer's in-memory check found that replacing two `_binding_scope` calls with `_evaluation_scope` (store_gates :770, :777) closes it with every existing plant unchanged. CR50R2-C2: PEP 695 type-parameter bounds are judged inside the function, e.g. `def g[T: namespace.get('os')](): namespace = 0`. P0 caught both. How should they be closed?
>
> **Options offered, in order:**
>
> - `Gap plan 50-15: fix both (Recommended)` -- "Recommended because the standing rule is to close a Critical before a phase closes, and both are the same family R50-14 ruled to fix. One small plan: the two-call fix for C1, `type_params` handled in `_evaluation_scope`/`_enclosing_parts` for C2, the plants added as must-fail cases with a genuine RED and in-memory disarm legs, then store_gates, its importers and the walkers re-run. Then a round-3 review of just that diff."
> - `Fix C1 only; carry C2` -- "A gap plan fixes only the lambda case. PEP 695 bounds (a newer syntax nothing in src uses today) are carried open to the Phase 51 gate."
> - `Carry both to Phase 51` -- "No change in Phase 50; both Criticals are listed open in the Phase 51 packet, and Phase 50 closes with two known Criticals."
>
> **Option selected (verbatim):** "Gap plan 50-15: fix both (Recommended)"
**End of quote ID-R50-19.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 6a389d99c5 line 214 (quote ID-R50-20):**
> ## R50-20, header "R2 W1 + info"
>
> **Question as asked:** CR50R2-W1 (Warning): the W3 string-argument set adds `breakpoint` but not `breakpointhook`, so `getattr(sys, "breakpointhook")()`, `sys.__breakpointhook__()` and `getattr(sys, "__breakpointhook__")()` give []. Plan-check W2 narrowed the set to what round-1's Fix named, and R50-18 does not carry these, so they are neither caught nor ruled. CR50R2-I1 (a misleading 'bound more than once' message on a global-declared binding; fails closed) and CR50R2-I2 (redundant assertions in the CRLF pin test) are info. How should these be handled?
>
> **Options offered, in order:**
>
> - `Carry W1, I1, I2 to Phase 51 (Recommended)` -- "Recommended to keep 50-15 to the two Criticals and avoid another review round on the crash matrix. All three are listed as Phase 51 debt beside CR50-I1..I5 and the R50-17/18 items. W1 is a near relative of the R50-18 residue."
> - `Also fix W1 in 50-15` -- "50-15 also adds `breakpointhook` and `__breakpointhook__` to the string-argument and attribute sets, with must-fail cases, and re-runs the crash matrix. I1 and I2 are carried."
>
> **Option selected (verbatim):** "Carry W1, I1, I2 to Phase 51 (Recommended)"
**End of quote ID-R50-20.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 3226f898b4 line 229 (quote ID-R50-21):**
> ## R50-21, header "SC5 order"
>
> **Question as asked:** Verification round 1 (50-VERIFICATION.md, 4c70a78cd6) marks SC5/HNYQ-01 UNCERTAIN. ROADMAP criterion 5 says the VALIDATION flags are written 'after the last code commit', but the Nyquist edits (396772f08e, 057744a2b8) came before the 50-13/50-14 code commits, and 50-15 will add more. In their favour: no test def was removed or renamed after the map's baseline, and the changed files re-ran 1039 passed. How should the ordering be closed?
>
> **Options offered, in order:**
>
> - `Record-only re-confirmation (Recommended)` -- "Recommended because it checks the claim in code, with no VALIDATION edit. After 50-15's last code commit, a small committed check confirms that every one of the 86 mapped rows still resolves, and that each of its referenced nodes is either in a file unchanged since the map's baseline, or PASSED in the 50-14/50-15 re-run node lists. Recorded in a 50-15 task; any row that fails is a stop."
> - `Accept the ordering as ruled` -- "No check. The ordering is recorded as a developer-ruled exception to criterion 5's wording, citing the 1039-passed re-run and the absence of removed or renamed test defs."
> - `Re-run the Nyquist pass` -- "After 50-15, re-run 50-11's map and apply at the new HEAD, with new run evidence for every mapped row. That needs a fresh run over every VALIDATION-named file (the 50-08 + 50-09 scope, hours)."
>
> **Option selected (verbatim):** "Record-only re-confirmation (Recommended)"
**End of quote ID-R50-21.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 3226f898b4 line 243 (quote ID-R50-22):**
> ## R50-22, header "Ph49 debt"
>
> **Question as asked:** R50-13's selected option said the Phase 49 defect (094eed0d83, fixed by eeb2c5a295) is 'carried into Phase 49's record of debt'. The 50-08 executor left that entry undone, since it edits no completed phase's file, and the verifier flags it. Where should the orchestrator write it?
>
> **Options offered, in order:**
>
> - `Append to 49-REVIEW-DISPOSITION.md (Recommended)` -- "Recommended because that file already carries Phase 49's debt (CR49 W1-W5/I1-I3). An append-only section in the 50-15 plan names the defect, its fix commit and R50-13, with zero removed lines, committed alone. If 47-DEBT-ALL-CHECK or any test pins that file, it is a stop."
> - `Record it in Phase 50 only` -- "No completed-phase file is edited. The entry goes into a Phase 50 record (the 50-15 SUMMARY and the Phase 51 debt list), stating that it stands in for Phase 49's record of debt."
>
> **Option selected (verbatim):** "Append to 49-REVIEW-DISPOSITION.md (Recommended)"
**End of quote ID-R50-22.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at eda05b2474 line 258 (quote ID-R50-23):**
> ## R50-23, header "Comp scope"
>
> **Context.** The 50-15 plan-check (pre-commit, read-only) reported blocker B1 and warning W7. The
> orchestrator reproduced W7a and W7b at HEAD 3226f898b4: rule (c) returns `[]` for each, and each,
> executed with `os` imported, returns the `os` module.
>
> **Question as asked:** The 50-15 plan-check (blocker B1, warning W7) found that the namespace-rule scope resolver counts comprehension targets as bindings of the enclosing function, though Python 3 gives comprehensions their own scope. The orchestrator reproduced two real escapes at HEAD, each reaching `os` at runtime while rule (c) returns []: W7a, `def f(): [namespace for namespace in ()]; return namespace.get('os')` (opened by R50-03 in 50-05; P0 caught it), and W7b, the same comprehension in a nested def's default (opened by 50-13; R50-03 caught it). B1: 50-15's planned `_enclosing_parts` type-param addition would open a third shape of this family (a comprehension in a type-param bound), while its other half, the `_evaluation_scope` line alone, closes CR50R2-C2 as measured. How should 50-15 proceed?
>
> **Options offered, in order:**
>
> - `Add a comprehension-scope rule (Recommended)` -- "Recommended because it closes the root cause rather than one shape at a time, and both W7 shapes are real fail-opens. 50-15 drops the `_enclosing_parts` type-param half (B1), and adds one rule: a comprehension's targets bind only inside the comprehension. W7a, W7b and the B1 shape become must-fail plants with a genuine RED and their own disarm leg, and all kept plants must stay identical. Then a round-3 review of the diff."
> - `Drop the B1 half only; carry W7` -- "50-15 keeps to R50-19: it drops the `_enclosing_parts` addition, and adds the B1 shape as a kept/must-not-regress check. W7a and W7b are carried open to the Phase 51 gate as known fail-opens."
> - `Revert rule (c) to P0` -- "Restore the P0 any-scope binding rule, which caught every shape found in rounds 1-3. Drop the R50-03, 50-13 and 50-15 scoping; whatever R50-03 was meant to allow is refused again. Needs its own plan and a re-run."
>
> **Option selected (verbatim):** "Add a comprehension-scope rule (Recommended)"
**End of quote ID-R50-23.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at e69c75637e line 278 (quote ID-R50-24):**
> ## R50-24, header "B1 RED"
>
> **Question as asked:** R50-23's selected option says 'W7a, W7b and the B1 shape become must-fail plants with a genuine RED'. The revised 50-15 plan found that the B1 shape (a comprehension inside a type-param bound) cannot have a genuine RED at HEAD: HEAD already catches it, because the type-param half that would have opened it was dropped under R50-23 itself. The planner made B1 a must-not-regress row, plus an in-memory leg 'b1-guard': with the dropped half re-added and the comprehension rule off it gives [], and with the rule on it is caught. W7a and W7b keep genuine REDs. Accept that substitute for B1?
>
> **Options offered, in order:**
>
> - `Accept the b1-guard substitute (Recommended)` -- "Recommended because a RED is impossible when HEAD already catches the shape. The leg shows the comprehension rule is what would guard it against the dropped change. The SUMMARY records the substitution, citing this ruling."
> - `Keep B1 as a plain kept row` -- "No b1-guard leg. B1 joins the KEPT set as a must-not-regress plant only, and the plan drops the leg that re-adds the dropped code in memory."
>
> **Option selected (verbatim):** "Accept the b1-guard substitute (Recommended)"
**End of quote ID-R50-24.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 30389dd2b6 line 316 (quote ID-R50-26):**
> ## R50-26, header "Class attr"
>
> **Context.** The round-3 plan check of the uncommitted 50-15 (the R50-25 revert, HEAD 8cbf8138a1)
> reported blocker B1. The orchestrator reproduced it at HEAD: `class C: namespace = globals()` then
> `x = C.namespace.get("o" + "s")` gives `[]` at HEAD and with both scoping flags cleared, and, run
> with `import os` prepended, `x` is the `os` module.
>
> **Question as asked:** The round-3 plan check of the P0 revert (50-15) found an escape that P0 and HEAD both miss, so the revert does not cause it: it has been in rule (c) since Phase 42 (eac963013e). A namespace bound in a class body and read as an attribute, `class C: namespace = globals()` then `C.namespace.get("o"+"s")` (also via `self.namespace` or inside a function), gives [] from the whole gate and reaches os at runtime (reproduced by the orchestrator). Rule (c) only sees Name loads, never `C.namespace` attribute reads. The real store module does not do this. How should it be handled?
>
> **Options offered, in order:**
>
> - `Add one fail-closed rule in 50-15 (Recommended)` -- "Recommended because a refusal adds no scope logic, unlike the resolver that kept opening holes. A namespace call bound anywhere inside a class body is itself reported, as 'namespace bound in a class body', whatever the target. The four shapes become must-fail plants with a genuine RED and a disarm leg. The real store module must still give []."
> - `Carry to Phase 51 as open` -- "50-15 stays the plain P0 revert. The class-attribute escape is listed in the Phase 51 packet as an open Critical that predates Phase 50, and HTST-04 is recorded as not fully closed."
> - `Separate gap plan 50-16` -- "50-15 runs as the revert; a new 50-16 adds the class-body rule afterwards, with its own plan check and review."
>
> **Option selected (verbatim):** "Add one fail-closed rule in 50-15 (Recommended)"
**End of quote ID-R50-26.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 2b7b2c0f93 line 358 (quote ID-R50-28):**
> ## R50-28, header "R3 findings"
>
> **Question as asked:** Round-3 review of 50-15 (50-REVIEW-R3.md, 00c6504ab1) found 0 Criticals: the revert is exactly P0 plus the R5-IN42-03 guard and the class-body rule, and a 300-shape fuzz found no new fail-open. Two warnings remain. CR50R3-W1: no test checks that the class-body rule stays quiet where it should, so a mutant that also fires inside methods passes all tests; that would refuse legal code, which fails closed. CR50R3-W2: 50-SC5-RECONFIRM-CHECK.py.txt:156 ignores git diff's exit code, so a failed diff would make the check pass vacuously (a fail-open in a record check). I1-I3 are info. How should they be handled?
>
> **Options offered, in order:**
>
> - `Fix W2 in a tiny plan; carry W1, I1-I3 (Recommended)` -- "Recommended because W2 is the only fail-open, and its fix is a planning-file change with no code edit, so no test re-run is needed. A small gap plan 50-16 makes the check refuse on a non-zero git exit, with a self-test case s10, and commits it. W1 and I1-I3 go to the Phase 51 debt list."
> - `Carry all five to Phase 51` -- "No more Phase 50 plans. All five are listed as Phase 51 debt, W2 marked as a fail-open in a record check."
> - `Fix W1 and W2 in 50-16` -- "Also add a must-not-fire test for the class-body rule (the method and function shapes), which changes store_gates and needs a re-run of it, its importers and the walkers."
>
> **Option selected (verbatim):** "Fix W2 in a tiny plan; carry W1, I1-I3 (Recommended)"
**End of quote ID-R50-28.**
**Outcome (agent-prepared reading):** recorded -- agent reading, not confirmed by the developer

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 2b7b2c0f93 line 372 (quote ID-R50-29):**
> ## R50-29, header "HTST-04"
>
> **Question as asked:** Verification round 2 (8bedd97216) is human_needed 4/5: every requirement is satisfied except HTST-04, recorded 'not fully closed' as R50-27 ruled (the self-key escape, which predates Phase 50, is carried to Phase 51). R50-27 did not name the requirement tick or the phase close. How should HTST-04 and Phase 50 be recorded?
>
> **Options offered, in order:**
>
> - `Leave HTST-04 unticked; close Phase 50 (Recommended)` -- "Recommended because the box then states the truth. The other seven Phase 50 requirements are ticked by hand, with the derivation written. HTST-04 stays [ ], with a note citing R50-27 and the Phase 51 carry, and Phase 50 is marked Complete with that one requirement open."
> - `Tick HTST-04 with the carry noted` -- "All eight are ticked. HTST-04's line notes that the self-key escape is carried open to Phase 51 under R50-27."
> - `Keep Phase 50 open` -- "Phase 50 is not marked Complete until HTST-04 closes, so the self-key fix would need another Phase 50 plan before Phase 51."
>
> **Option selected (verbatim):** "Leave HTST-04 unticked; close Phase 50 (Recommended)"
**End of quote ID-R50-29.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Quoted verbatim from .planning/phases/50-test-governance-expected-failures-nyquist/50-RULINGS-EXECUTE.md at 2b7b2c0f93 line 386 (quote ID-R50-30):**
> ## R50-30, header "Scratch rows"
>
> **Question as asked:** Verification round 2 also flagged that three 50-15 threat rows (T-50-114, T-50-115, T-50-122) name as their enforcing check scripts that exist only in the session scratchpad, not in the repository. They were run and their outputs are quoted in the SUMMARY, but a later reader cannot re-run them. 50-13 and 50-14 used the same pattern for some rows. CLAUDE.md asks for 'a specific command a reader can run'. How should this be handled?
>
> **Options offered, in order:**
>
> - `Record it as Phase 51 governance debt (Recommended)` -- "Recommended because the checks did run and their outputs are recorded, so nothing is unverified. It is listed as a CLAUDE.md compliance finding for the Phase 51 gate, with the row ids, and future dispatch prompts ask planners to commit any script a mitigate row relies on."
> - `Commit the scripts now` -- "A small docs commit copies the named scratch scripts into the phase directory as .py.txt, and the rows are pointed at them. The scripts are not re-run."
>
> **Option selected (verbatim):** "Record it as Phase 51 governance debt (Recommended)"
**End of quote ID-R50-30.**
**Outcome (agent-prepared reading):** recorded -- carried open by developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_P50] (derived QUESTION-G_P50):**
> Phase 50: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings. Ids: CR40-04, CR40-05, CR40-06, CR40-09, CR40-14, CR40-15, CR40-16, CR40-17, CR40-18, CR40-19, CR40-20, CR40R4-08, CR40R4-09, CR40R4-10, CR40R4-11, CR40R4-12, CR40R4-13, CR40R4-14, CR40R4-15, CR40R4-17, CR40R7-02, CR40R7-03, CR40R7-04, CR40R8-02, CR40R5-03, CR40R5-04, CR40R5-06, CR40R5-09, IN41-05, R5-IN42-02, R5-IN42-03, CR43-11, UR44-07, CR45R2-I1, CR45R2-I3, "The 13 known failing ids are pre-existing and unchanged", R50-01, R50-02, R50-03, R50-04, R50-05, R50-06, R50-07, R50-08, R50-09, R50-10, R50-11, R50-12, R50-13, R50-14, R50-15, R50-16, R50-19, R50-20, R50-21, R50-22, R50-23, R50-24, R50-26, R50-28, R50-29, R50-30. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P50. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_P50: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_P50: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_P50: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_P50.**

## Section G_P4445

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[G_P4445] (derived TITLE-G_P4445):**
> The Phase 44 and 45 ids of groups B12 and B18 with owner 51 gate
**End of derived TITLE-G_P4445.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[G_P4445] (derived COVERS-G_P4445):**
> T-43-13
> T-43-31
> T-43-34
> T-43-38
> T-43-50
> T-43-54
> T-43-57
> T-43-68
> T-43-72
> T-43-77
> T-43-84
> T-43-86
> T-43-89
> R44-96
> R44-97
> R44-99
> R44-100
> R44-103
> R44-105
> R44-113
> R44-114
> R44-115
> R44-119
> CR45R2-W2
> CR45R2-W3
**End of derived COVERS-G_P4445.**

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 239 (quote ID-T-43-13):**
> | `T-43-13` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-13.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 241 (quote ID-T-43-31):**
> | `T-43-31` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-31.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 242 (quote ID-T-43-34):**
> | `T-43-34` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-34.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 243 (quote ID-T-43-38):**
> | `T-43-38` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-38.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 244 (quote ID-T-43-50):**
> | `T-43-50` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-50.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 246 (quote ID-T-43-54):**
> | `T-43-54` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-54.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 247 (quote ID-T-43-57):**
> | `T-43-57` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-57.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 248 (quote ID-T-43-68):**
> | `T-43-68` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-68.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 249 (quote ID-T-43-72):**
> | `T-43-72` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-72.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 250 (quote ID-T-43-77):**
> | `T-43-77` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-77.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 251 (quote ID-T-43-84):**
> | `T-43-84` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-84.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 252 (quote ID-T-43-86):**
> | `T-43-86` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-86.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 253 (quote ID-T-43-89):**
> | `T-43-89` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-T-43-89.**
**Outcome (agent-prepared reading):** recorded -- open, carried to this gate by its source record

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 271 (quote ID-R44-96):**
> | `R44-96` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-96.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 272 (quote ID-R44-97):**
> | `R44-97` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-97.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 273 (quote ID-R44-99):**
> | `R44-99` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-R44-99.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 274 (quote ID-R44-100):**
> | `R44-100` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-100.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 275 (quote ID-R44-103):**
> | `R44-103` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-103.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 276 (quote ID-R44-105):**
> | `R44-105` | B12 | OPEN | 51 gate | scoping B12; D47-03 |
**End of quote ID-R44-105.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 277 (quote ID-R44-113):**
> | `R44-113` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-113.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 278 (quote ID-R44-114):**
> | `R44-114` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-114.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 279 (quote ID-R44-115):**
> | `R44-115` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-115.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 280 (quote ID-R44-119):**
> | `R44-119` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-R44-119.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 289 (quote ID-CR45R2-W2):**
> | `CR45R2-W2` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-CR45R2-W2.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Quoted verbatim from .planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md at 9c0c6d8b4d line 290 (quote ID-CR45R2-W3):**
> | `CR45R2-W3` | B18 | OPEN | 51 gate | scoping B18; ratify or reopen at the gate, HGATE-01/HGATE-04 |
**End of quote ID-CR45R2-W3.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[G_P4445] (derived QUESTION-G_P4445):**
> The Phase 44 and 45 ids of groups B12 and B18 with owner 51 gate. Ids: T-43-13, T-43-31, T-43-34, T-43-38, T-43-50, T-43-54, T-43-57, T-43-68, T-43-72, T-43-77, T-43-84, T-43-86, T-43-89, R44-96, R44-97, R44-99, R44-100, R44-103, R44-105, R44-113, R44-114, R44-115, R44-119, CR45R2-W2, CR45R2-W3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P4445. Of these ids, R44-96, R44-97, R44-99, R44-100, R44-103, R44-105, R44-113, R44-114, R44-115, R44-119, CR45R2-W2, CR45R2-W3 were orchestrator picks under R44-95 or under the standing unattended delegation, quoted in the packet. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> Accept the outcome as recorded -- G_P4445: the outcome the packet records is kept for the ids this question names.
> Fix in a later milestone -- G_P4445: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> Not ruling now -- G_P4445: the ids this question names stay NOT_RULED and open.
**End of derived QUESTION-G_P4445.**

## Section Q_QR44_01

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_QR44_01] (derived TITLE-Q_QR44_01):**
> Orchestrator pick QR44-01
**End of derived TITLE-Q_QR44_01.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_QR44_01] (derived COVERS-Q_QR44_01):**
> QR44-01
**End of derived COVERS-Q_QR44_01.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at a77cb0ded9 line 1925 (quote ID-QR44-01):**
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
**End of quote ID-QR44-01.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_QR44_01] (derived QUESTION-Q_QR44_01):**
> QR44-01, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-01 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_QR44_01: the pick is recorded as ratified for the one id named.
> Reopen -- Q_QR44_01: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_QR44_01: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_QR44_01.**

## Section Q_QR44_02

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_QR44_02] (derived TITLE-Q_QR44_02):**
> Orchestrator pick QR44-02
**End of derived TITLE-Q_QR44_02.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_QR44_02] (derived COVERS-Q_QR44_02):**
> QR44-02
**End of derived COVERS-Q_QR44_02.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at a77cb0ded9 line 1925 (quote ID-QR44-02):**
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
**End of quote ID-QR44-02.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_QR44_02] (derived QUESTION-Q_QR44_02):**
> QR44-02, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-02 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_QR44_02: the pick is recorded as ratified for the one id named.
> Reopen -- Q_QR44_02: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_QR44_02: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_QR44_02.**

## Section Q_QR44_03

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_QR44_03] (derived TITLE-Q_QR44_03):**
> Orchestrator pick QR44-03
**End of derived TITLE-Q_QR44_03.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_QR44_03] (derived COVERS-Q_QR44_03):**
> QR44-03
**End of derived COVERS-Q_QR44_03.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at a77cb0ded9 line 1925 (quote ID-QR44-03):**
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
**End of quote ID-QR44-03.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_QR44_03] (derived QUESTION-Q_QR44_03):**
> QR44-03, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-03 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_QR44_03: the pick is recorded as ratified for the one id named.
> Reopen -- Q_QR44_03: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_QR44_03: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_QR44_03.**

## Section Q_QR44_04

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_QR44_04] (derived TITLE-Q_QR44_04):**
> Orchestrator pick QR44-04
**End of derived TITLE-Q_QR44_04.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_QR44_04] (derived COVERS-Q_QR44_04):**
> QR44-04
**End of derived COVERS-Q_QR44_04.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at a77cb0ded9 line 1925 (quote ID-QR44-04):**
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
**End of quote ID-QR44-04.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_QR44_04] (derived QUESTION-Q_QR44_04):**
> QR44-04, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-04 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_QR44_04: the pick is recorded as ratified for the one id named.
> Reopen -- Q_QR44_04: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_QR44_04: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_QR44_04.**

## Section Q_R44_98

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_R44_98] (derived TITLE-Q_R44_98):**
> Orchestrator pick R44-98
**End of derived TITLE-Q_R44_98.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_R44_98] (derived COVERS-Q_R44_98):**
> R44-98
**End of derived COVERS-Q_R44_98.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at d82813c061 line 1779 (quote ID-R44-98):**
> **Question:** PR44-03 (Info): on 3.13+ line 8497 skips the enumeration label-set check (the 3.14 set is a
> stable 7 labels) and the docstring still says "nine"; the independent C os.scandir reader still backs it,
> so it does not fail open. How should it be disposed?
>
> **Options:**
> - "Accept; correct the record (Recommended)": no code change; 44-22's SUMMARY records the skip and the
>   stale "nine" wording as accepted, citing this selection.
> - "Pin the 3.14 set in 44-22": additive pin of the 7-label set for 3.14.
>
> **Selection (orchestrator under R44-95):** "Accept; correct the record (Recommended)"
**End of quote ID-R44-98.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_R44_98] (derived QUESTION-Q_R44_98):**
> R44-98, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** PR44-03 (Info): on 3.13+ line 8497 skips the enumeration label-set check (the 3.14 set is a
> stable 7 labels) and the docstring still says "nine"; the independent C os.scandir reader still backs it,
> so it does not fail open. How should it be disposed?
>
> **Options:**
> - "Accept; correct the record (Recommended)": no code change; 44-22's SUMMARY records the skip and the
>   stale "nine" wording as accepted, citing this selection.
> - "Pin the 3.14 set in 44-22": additive pin of the 7-label set for 3.14.
>
> **Selection (orchestrator under R44-95):** "Accept; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_R44_98: the pick is recorded as ratified for the one id named.
> Reopen -- Q_R44_98: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_R44_98: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_R44_98.**

## Section Q_R44_101

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_R44_101] (derived TITLE-Q_R44_101):**
> Orchestrator pick R44-101
**End of derived TITLE-Q_R44_101.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_R44_101] (derived COVERS-Q_R44_101):**
> R44-101
**End of derived COVERS-Q_R44_101.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 87bea20865 line 1835 (quote ID-R44-101):**
> **Question:** 44-21's disclosed residual Z5: a CRLF-only change on disk to a src file committed with LF is
> invisible to the HEAD-blob test (it compares CR-stripped bytes). No ruling has accepted it. Line-ending-only
> changes do not change the Python token stream or AST; any other change is still caught, and PR44-02's new
> test catches a stray CR. How should it be disposed?
>
> **Options:**
> - "Accept as residual (Recommended)": recorded as accepted, citing this selection; 44-22's SUMMARY says
>   so. No code change.
> - "Fix in 44-22": an additive check that every LF-committed src file is LF on disk (would fail today: 7
>   tracked src files are CRLF on disk).
>
> **Selection (orchestrator under R44-95):** "Accept as residual (Recommended)"
**End of quote ID-R44-101.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_R44_101] (derived QUESTION-Q_R44_101):**
> R44-101, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** 44-21's disclosed residual Z5: a CRLF-only change on disk to a src file committed with LF is
> invisible to the HEAD-blob test (it compares CR-stripped bytes). No ruling has accepted it. Line-ending-only
> changes do not change the Python token stream or AST; any other change is still caught, and PR44-02's new
> test catches a stray CR. How should it be disposed?
>
> **Options:**
> - "Accept as residual (Recommended)": recorded as accepted, citing this selection; 44-22's SUMMARY says
>   so. No code change.
> - "Fix in 44-22": an additive check that every LF-committed src file is LF on disk (would fail today: 7
>   tracked src files are CRLF on disk).
>
> **Selection (orchestrator under R44-95):** "Accept as residual (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_R44_101: the pick is recorded as ratified for the one id named.
> Reopen -- Q_R44_101: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_R44_101: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_R44_101.**

## Section Q_R44_102

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_R44_102] (derived TITLE-Q_R44_102):**
> Orchestrator pick R44-102
**End of derived TITLE-Q_R44_102.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_R44_102] (derived COVERS-Q_R44_102):**
> R44-102
**End of derived COVERS-Q_R44_102.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 0af271504e line 1865 (quote ID-R44-102):**
> **Question:** The draft 44-22 frame sweep can be evaded by match-class keyword patterns
> (ast.MatchClass.kwd_attrs such as f_back=, f_locals=, __traceback__=, tb_frame=) on frames or exceptions
> obtained through sys._current_frames, logging.currentframe or sys.exception() (E1, E3, E4), and by dotted
> attrgetter strings such as "f_back.f_locals" (E2, E5; operator.attrgetter is in R44-82's accepted class).
> The plan's claim "no other tracked src module can read a frame or a traceback" is therefore false. Each
> review round so far has found a further spelling; frame introspection is an open-ended class. How should
> it be disposed?
>
> **Options:**
> - "Widen and narrow the claims (Recommended)": widen block 1 additively as measured (a pattern kind for
>   MatchClass kwd_attrs naming a listed name; a string-argument match on any dot-separated part of the folded
>   string; the frame-source names _current_frames, _current_exceptions, currentframe, last_traceback,
>   last_exc), with samples and RED legs E1-E5; and rewrite every claim (truths, Purpose, Task 1 done,
>   T-44-113b/c) to say only that the listed spellings are flagged, disclosing that frame introspection
>   beyond them is an open-ended class accepted on the same footing as R44-82.
> - "Widen only": widen as above, keep the broad claim.
> - "Narrow only": no widening; claims limited to the listed spellings; E1-E5 accepted as residual.
>
> **Selection (orchestrator under R44-95):** "Widen and narrow the claims (Recommended)"
**End of quote ID-R44-102.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_R44_102] (derived QUESTION-Q_R44_102):**
> R44-102, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** The draft 44-22 frame sweep can be evaded by match-class keyword patterns
> (ast.MatchClass.kwd_attrs such as f_back=, f_locals=, __traceback__=, tb_frame=) on frames or exceptions
> obtained through sys._current_frames, logging.currentframe or sys.exception() (E1, E3, E4), and by dotted
> attrgetter strings such as "f_back.f_locals" (E2, E5; operator.attrgetter is in R44-82's accepted class).
> The plan's claim "no other tracked src module can read a frame or a traceback" is therefore false. Each
> review round so far has found a further spelling; frame introspection is an open-ended class. How should
> it be disposed?
>
> **Options:**
> - "Widen and narrow the claims (Recommended)": widen block 1 additively as measured (a pattern kind for
>   MatchClass kwd_attrs naming a listed name; a string-argument match on any dot-separated part of the folded
>   string; the frame-source names _current_frames, _current_exceptions, currentframe, last_traceback,
>   last_exc), with samples and RED legs E1-E5; and rewrite every claim (truths, Purpose, Task 1 done,
>   T-44-113b/c) to say only that the listed spellings are flagged, disclosing that frame introspection
>   beyond them is an open-ended class accepted on the same footing as R44-82.
> - "Widen only": widen as above, keep the broad claim.
> - "Narrow only": no widening; claims limited to the listed spellings; E1-E5 accepted as residual.
>
> **Selection (orchestrator under R44-95):** "Widen and narrow the claims (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_R44_102: the pick is recorded as ratified for the one id named.
> Reopen -- Q_R44_102: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_R44_102: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_R44_102.**

## Section Q_R44_118

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:TITLE[Q_R44_118] (derived TITLE-Q_R44_118):**
> Orchestrator pick R44-118
**End of derived TITLE-Q_R44_118.**

**Covers ids:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:COVERS[Q_R44_118] (derived COVERS-Q_R44_118):**
> R44-118
**End of derived COVERS-Q_R44_118.**

**Quoted verbatim from .planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md at 0545d7fdbf line 2213 (quote ID-R44-118):**
> - R44-118 (U4): keep T5 and its one new in-memory one-shot fault at the SEALED seal (reusing
>   `_raise_planted_uncoded_error` and `crashing_seam`), so the RAISED residue is driven end to end; the
>   fault-only reachability stays recorded as accepted under R44-110 (T-44-136). The planner's
>   recommendation as drafted.
**End of quote ID-R44-118.**
**Outcome (agent-prepared reading):** recorded -- orchestrator pick, not a developer ruling

**Question as it will be asked:**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:QUESTION[Q_R44_118] (derived QUESTION-Q_R44_118):**
> R44-118, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> - R44-118 (U4): keep T5 and its one new in-memory one-shot fault at the SEALED seal (reusing
>   `_raise_planted_uncoded_error` and `crashing_seam`), so the RAISED residue is driven end to end; the
>   fault-only reachability stays recorded as accepted under R44-110 (T-44-136). The planner's
>   recommendation as drafted.
> QUOTE END
> Ratify or reopen this pick?
> Ratify -- Q_R44_118: the pick is recorded as ratified for the one id named.
> Reopen -- Q_R44_118: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> Not ruling now -- Q_R44_118: the one id named stays NOT_RULED and open.
**End of derived QUESTION-Q_R44_118.**

## Governed suite at F

Measured at F. Each figure below is read from the committed measurement record, and each names the command that wrote that record.

FIG suite_run_commit = efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_collected_total = 8929 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_count = 13 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_01 = tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_02 = tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_03 = tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_04 = tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_05 = tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_06 = tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_07 = tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_08 = tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_09 = tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_10 = tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_11 = tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_12 = tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_failed_id_13 = tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_1_collected = 57 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_1_passed = 57 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_1_failed = 0 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_1_skipped = 0 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_1_seconds = 271.98 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_2_collected = 1527 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_2_passed = 1525 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_2_failed = 2 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_2_skipped = 0 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_2_seconds = 739.67 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_3_collected = 1192 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_3_passed = 1186 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_3_failed = 6 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_3_skipped = 0 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_3_seconds = 1358.29 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_4_collected = 1497 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_4_passed = 1495 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_4_failed = 2 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_4_skipped = 0 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_4_seconds = 1336.76 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_5_collected = 1305 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_5_passed = 1304 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_5_failed = 1 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_5_skipped = 0 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_5_seconds = 1061.29 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_6_collected = 3351 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_6_passed = 3348 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_6_failed = 2 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_6_skipped = 1 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG shard_6_seconds = 2088.71 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_ceiling_seconds = 3600 | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json
FIG suite_shards_at_or_over_ceiling = none | source: .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json@68a12b922c | command: ./.venv/Scripts/python.exe scripts/suite_shard_tools.py measure-record --manifest $SP/manifest-pass-1.json --whole $SP/pass-1/collect-whole.txt --run $SP/pass-1/shard-1.txt --run $SP/pass-1/shard-2.txt --run $SP/pass-1/shard-3.txt --run $SP/pass-1/shard-4.txt --run $SP/pass-1/shard-5.txt --run $SP/pass-1/shard-6.txt --run-commit efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf --run-order shard-1,shard-2,shard-3,shard-4,shard-5,shard-6 --measured-on 2026-11-15 --pass-number 1 --phase 51 --write-record .planning/suite-runtime/SUITE-MEASURE-PHASE-51.json

Each shard's seconds is carried exactly as measured. A shard at or over the ceiling is reported, and nothing is adjusted (D51-07).

## EMS records before and after the suite

Computed by the committed EMS check over the committed record file; each figure names that check.

FIG ems_verdict = RECORDS_DIFFER | source: .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md@b7170a9092 | command: ./.venv/Scripts/python.exe .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt
FIG ems_differs_head = '663abf7551b39966c62a11178f064d4e1156760e'->'08214d8d7c630f8cc87ddc94574d30a36d221528' | source: .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-RECORD.md@b7170a9092 | command: ./.venv/Scripts/python.exe .planning/phases/51-closing-gate-review-packet-governed-suite-blocking-ruling/51-EMS-CHECK.py.txt

The two records differ, and this packet discloses it (D51-05).

## Questions as they will be asked

The orchestrator asks the items through its own AskUserQuestion calls in the main session, in the seven calls below, in that order.

Each entry below is derived by code from the gate module: the header, the question, and each offered label with its description, as the call will carry them.

Text typed under Other is recorded verbatim and never mapped onto an option.

No option carries a preference.

A ruling covers only the ids its question names.

An item answered `Not ruling now` stays NOT YET RULED.

The developer may decline to be asked.

### Call 1

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[SELFKEY] (derived ASK-SELFKEY):**
> header: Self-key
> question: The rule-(c) self-key escape carried to this gate by 50-15-SUMMARY.md. Ids: R50-27. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section SELFKEY. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- SELFKEY: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- SELFKEY: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- SELFKEY: the ids this question names stay NOT_RULED and open.
**End of derived ASK-SELFKEY.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[IN48] (derived ASK-IN48):**
> header: IN48
> question: The five Info items of the Phase 48 code review. Ids: IN48-01, IN48-02, IN48-03, IN48-04, IN48-05. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section IN48. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- IN48: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- IN48: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- IN48: the ids this question names stay NOT_RULED and open.
**End of derived ASK-IN48.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[P48_VERIF] (derived ASK-P48_VERIF):**
> header: 48 verif
> question: The deferred items of 48-VERIFICATION.md, under agent labels. Ids: WR48-04-ALIAS, SEALPATH-1, SEALPATH-2, SEALPATH-3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P48_VERIF. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- P48_VERIF: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- P48_VERIF: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- P48_VERIF: the ids this question names stay NOT_RULED and open.
**End of derived ASK-P48_VERIF.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[CR49] (derived ASK-CR49):**
> header: CR49
> question: The carried debt of 49-REVIEW-DISPOSITION.md. Ids: CR49-W1, CR49-W2, CR49-W3, CR49-W4, CR49-W5, CR49-I1, CR49-I2, CR49-I3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section CR49. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- CR49: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- CR49: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- CR49: the ids this question names stay NOT_RULED and open.
**End of derived ASK-CR49.**

### Call 2

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[P50_14] (derived ASK-P50_14):**
> header: 50-14 carry
> question: The items carried to this gate by 50-14-SUMMARY.md. Ids: CR50-I1, CR50-I2, CR50-I3, CR50-I4, CR50-I5, R50-17, R50-18. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P50_14. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- P50_14: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- P50_14: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- P50_14: the ids this question names stay NOT_RULED and open.
**End of derived ASK-P50_14.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[P50_15] (derived ASK-P50_15):**
> header: 50-15 carry
> question: The items carried to this gate by 50-15-SUMMARY.md, other than the self-key escape. Ids: R50-25, CR50R2-W1, CR50R2-I1, CR50R2-I2. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P50_15. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- P50_15: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- P50_15: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- P50_15: the ids this question names stay NOT_RULED and open.
**End of derived ASK-P50_15.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[P50_16] (derived ASK-P50_16):**
> header: 50-16 carry
> question: The review round 3 items carried to this gate by 50-16-SUMMARY.md. Ids: CR50R3-W1, CR50R3-I1, CR50R3-I2, CR50R3-I3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section P50_16. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- P50_16: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- P50_16: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- P50_16: the ids this question names stay NOT_RULED and open.
**End of derived ASK-P50_16.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[R50_30] (derived ASK-R50_30):**
> header: R50-30 rows
> question: The 50-15 threat rows that name session-scratchpad scripts. Ids: T-50-114, T-50-115, T-50-122. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section R50_30. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- R50_30: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- R50_30: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- R50_30: the ids this question names stay NOT_RULED and open.
**End of derived ASK-R50_30.**

### Call 3

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[DEBT_B6] (derived ASK-DEBT_B6):**
> header: B6 prose
> question: The 47-DEBT-DISPOSITION.md ids of groups B5 and B6 with owner 51 gate. Ids: CR40-21, CR40-22, CR40R4-16, CR40R8-01, CR40R8-03, CR40R8-04, "The slowest shard, shard-4, ran 3586.83 s", CR40R5-07, CR40R5-08, CR40R5-10. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section DEBT_B6. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- DEBT_B6: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- DEBT_B6: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- DEBT_B6: the ids this question names stay NOT_RULED and open.
**End of derived ASK-DEBT_B6.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[DEBT_NOOWN] (derived ASK-DEBT_NOOWN):**
> header: No owner
> question: The 47-DEBT-DISPOSITION.md ids with owner 51 gate and no clear owner. Ids: CR45R2-I2, "45-07 amended its own commit before any other commit", "The 45-07 judge waives three Phase 40 binding messages". Sources and recorded outcomes: 51-REVIEW-PACKET.md, section DEBT_NOOWN. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- DEBT_NOOWN: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- DEBT_NOOWN: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- DEBT_NOOWN: the ids this question names stay NOT_RULED and open.
**End of derived ASK-DEBT_NOOWN.**

### Call 4

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_V60_GATE] (derived ASK-G_V60_GATE):**
> header: v6.0 gate
> question: The v6.0 closing-gate items and their recorded outcomes. Ids: CR45-W2, T-45-62, T-43-63, T-43-64, CR43-07, T-44-119, T-44-120, T-44-118, T-44-136, ACCEPT, DEBT_ALL. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_V60_GATE. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_V60_GATE: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_V60_GATE: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_V60_GATE: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_V60_GATE.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_V60_C4C5] (derived ASK-G_V60_C4C5):**
> header: v6.0 C4/C5
> question: The v6.0 close items C4 and C5 and their recorded outcomes. Ids: WR41-02, WR44-03, CR45R3-W1, W1, W2, W3, Nyquist. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_V60_C4C5. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_V60_C4C5: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_V60_C4C5: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_V60_C4C5: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_V60_C4C5.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_P47] (derived ASK-G_P47):**
> header: Phase 47
> question: Phase 47: the ids it closed by record or fixed, and the v6.1 dispatch rule. Ids: R5-IN42-01, T-43-12, T-43-14, T-43-52, GC43-IN-08, HGOV-01. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P47. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_P47: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_P47: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_P47: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_P47.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_P48] (derived ASK-G_P48):**
> header: Phase 48
> question: Phase 48: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings. Ids: CR43-08, CR43-09, R48-01, R48-02, R48-03, R48-04, R48-05, R48-06, R48-07, R48-08, R48-09, R48-10, R48-11, R48-12, R48-13. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P48. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_P48: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_P48: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_P48: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_P48.**

### Call 5

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_P49] (derived ASK-G_P49):**
> header: Phase 49
> question: Phase 49: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings. Ids: IN41-01, IN41-02, IN41-03, IN41-04, IN41-06, IN41-07, R2-IN42-02, CR43-10, GC43-IN-05, GC43-IN-07, GC43B-IN-01, GC43B-IN-02, GC43C-IN-01, GC43C-IN-02, GC43C-IN-03, GC43D-IN-01, GC43D-IN-02, GC43D-IN-03, GC43D-IN-04, CR45-I1, CR45-I2, CR45-I3, CR45-I4, CR45-I5, CR45R3-I1, CR45R3-I2, R49-01, R49-02, R49-03, R49-04, R49-05, R49-06. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P49. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_P49: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_P49: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_P49: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_P49.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_P50] (derived ASK-G_P50):**
> header: Phase 50
> question: Phase 50: the 47-DEBT-DISPOSITION.md ids it owned and the outcomes of its rulings. Ids: CR40-04, CR40-05, CR40-06, CR40-09, CR40-14, CR40-15, CR40-16, CR40-17, CR40-18, CR40-19, CR40-20, CR40R4-08, CR40R4-09, CR40R4-10, CR40R4-11, CR40R4-12, CR40R4-13, CR40R4-14, CR40R4-15, CR40R4-17, CR40R7-02, CR40R7-03, CR40R7-04, CR40R8-02, CR40R5-03, CR40R5-04, CR40R5-06, CR40R5-09, IN41-05, R5-IN42-02, R5-IN42-03, CR43-11, UR44-07, CR45R2-I1, CR45R2-I3, "The 13 known failing ids are pre-existing and unchanged", R50-01, R50-02, R50-03, R50-04, R50-05, R50-06, R50-07, R50-08, R50-09, R50-10, R50-11, R50-12, R50-13, R50-14, R50-15, R50-16, R50-19, R50-20, R50-21, R50-22, R50-23, R50-24, R50-26, R50-28, R50-29, R50-30. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P50. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_P50: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_P50: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_P50: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_P50.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[G_P4445] (derived ASK-G_P4445):**
> header: 44/45 debt
> question: The Phase 44 and 45 ids of groups B12 and B18 with owner 51 gate. Ids: T-43-13, T-43-31, T-43-34, T-43-38, T-43-50, T-43-54, T-43-57, T-43-68, T-43-72, T-43-77, T-43-84, T-43-86, T-43-89, R44-96, R44-97, R44-99, R44-100, R44-103, R44-105, R44-113, R44-114, R44-115, R44-119, CR45R2-W2, CR45R2-W3. Sources and recorded outcomes: 51-REVIEW-PACKET.md, section G_P4445. Of these ids, R44-96, R44-97, R44-99, R44-100, R44-103, R44-105, R44-113, R44-114, R44-115, R44-119, CR45R2-W2, CR45R2-W3 were orchestrator picks under R44-95 or under the standing unattended delegation, quoted in the packet. Which outcome is recorded for exactly these ids? An answer covers only the ids this question names. Text typed under Other is recorded verbatim and never mapped onto an option.
> option: Accept the outcome as recorded -- G_P4445: the outcome the packet records is kept for the ids this question names.
> option: Fix in a later milestone -- G_P4445: the ids this question names are recorded for a fix in a later milestone; nothing is fixed in v6.1.
> option: Not ruling now -- G_P4445: the ids this question names stay NOT_RULED and open.
**End of derived ASK-G_P4445.**

### Call 6

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_QR44_01] (derived ASK-Q_QR44_01):**
> header: QR44-01
> question: QR44-01, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-01 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_QR44_01: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_QR44_01: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_QR44_01: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_QR44_01.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_QR44_02] (derived ASK-Q_QR44_02):**
> header: QR44-02
> question: QR44-02, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-02 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_QR44_02: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_QR44_02: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_QR44_02: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_QR44_02.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_QR44_03] (derived ASK-Q_QR44_03):**
> header: QR44-03
> question: QR44-03, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-03 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_QR44_03: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_QR44_03: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_QR44_03: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_QR44_03.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_QR44_04] (derived ASK-Q_QR44_04):**
> header: QR44-04
> question: QR44-04, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11). QR44-04 is one of four ids accepted by the one selection R44-104 quoted below.
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** Review round 10 found 0 Critical, 0 Warning and 4 Info. QR44-01: a pdb.Pdb driven by a command
> string can walk up the stack and store into entry's namespace; the reviewer places it inside R44-102's
> accepted frame class (it is frame introspection by an unlisted spelling). QR44-02: 44-22-SUMMARY.md:173 says
> "messages and paths are never sites", but strings passed to a call are flagged (errs toward flagging; 0
> sites today). QR44-03: the docstring at crash matrix 9157-9160 says the CR-stripped branch "cannot pass" a
> CR CR LF drift; the branch does pass it, and only the separate PR44-02 node fails. QR44-04:
> logging.traceback.walk_stack (R44-102 class) and a variable field string to string.Formatter().get_field
> (R44-82 class) are not flagged. How should QR44-01..04 be disposed?
>
> **Options:**
> - "Accept all four; correct the record (Recommended)": no code change. QR44-01 and QR44-04 are recorded as
>   found spellings inside the classes accepted by R44-102 and R44-82 (P1 pdb command strings; walk_stack;
>   variable get_field strings). QR44-02's true statement: string constants that are call arguments are
>   checked, so a message or path passed to a call can be flagged; docstrings and non-argument strings are
>   not. QR44-03's true statement: the HEAD-blob test's CR-stripped branch does pass a CR CR LF drift against
>   a raw-CRLF blob; test_no_swept_src_file_holds_a_cr_after_crlf_stripping is what fails it, so both nodes
>   must run together. These statements supersede the inaccurate wording at 44-22-SUMMARY.md:173 and crash
>   matrix 9157-9160.
> - "Fix QR44-01 in 44-23": additive block flagging imports of pdb/bdb and the name breakpoint, with RED legs.
> - "Fix QR44-01 and QR44-03 in 44-23": as above plus a named non-additive docstring edit.
>
> **Selection (orchestrator under R44-95):** "Accept all four; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_QR44_04: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_QR44_04: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_QR44_04: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_QR44_04.**

### Call 7

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_R44_98] (derived ASK-Q_R44_98):**
> header: R44-98
> question: R44-98, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** PR44-03 (Info): on 3.13+ line 8497 skips the enumeration label-set check (the 3.14 set is a
> stable 7 labels) and the docstring still says "nine"; the independent C os.scandir reader still backs it,
> so it does not fail open. How should it be disposed?
>
> **Options:**
> - "Accept; correct the record (Recommended)": no code change; 44-22's SUMMARY records the skip and the
>   stale "nine" wording as accepted, citing this selection.
> - "Pin the 3.14 set in 44-22": additive pin of the 7-label set for 3.14.
>
> **Selection (orchestrator under R44-95):** "Accept; correct the record (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_R44_98: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_R44_98: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_R44_98: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_R44_98.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_R44_101] (derived ASK-Q_R44_101):**
> header: R44-101
> question: R44-101, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** 44-21's disclosed residual Z5: a CRLF-only change on disk to a src file committed with LF is
> invisible to the HEAD-blob test (it compares CR-stripped bytes). No ruling has accepted it. Line-ending-only
> changes do not change the Python token stream or AST; any other change is still caught, and PR44-02's new
> test catches a stray CR. How should it be disposed?
>
> **Options:**
> - "Accept as residual (Recommended)": recorded as accepted, citing this selection; 44-22's SUMMARY says
>   so. No code change.
> - "Fix in 44-22": an additive check that every LF-committed src file is LF on disk (would fail today: 7
>   tracked src files are CRLF on disk).
>
> **Selection (orchestrator under R44-95):** "Accept as residual (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_R44_101: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_R44_101: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_R44_101: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_R44_101.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_R44_102] (derived ASK-Q_R44_102):**
> header: R44-102
> question: R44-102, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> **Question:** The draft 44-22 frame sweep can be evaded by match-class keyword patterns
> (ast.MatchClass.kwd_attrs such as f_back=, f_locals=, __traceback__=, tb_frame=) on frames or exceptions
> obtained through sys._current_frames, logging.currentframe or sys.exception() (E1, E3, E4), and by dotted
> attrgetter strings such as "f_back.f_locals" (E2, E5; operator.attrgetter is in R44-82's accepted class).
> The plan's claim "no other tracked src module can read a frame or a traceback" is therefore false. Each
> review round so far has found a further spelling; frame introspection is an open-ended class. How should
> it be disposed?
>
> **Options:**
> - "Widen and narrow the claims (Recommended)": widen block 1 additively as measured (a pattern kind for
>   MatchClass kwd_attrs naming a listed name; a string-argument match on any dot-separated part of the folded
>   string; the frame-source names _current_frames, _current_exceptions, currentframe, last_traceback,
>   last_exc), with samples and RED legs E1-E5; and rewrite every claim (truths, Purpose, Task 1 done,
>   T-44-113b/c) to say only that the listed spellings are flagged, disclosing that frame introspection
>   beyond them is an open-ended class accepted on the same footing as R44-82.
> - "Widen only": widen as above, keep the broad claim.
> - "Narrow only": no widening; claims limited to the listed spellings; E1-E5 accepted as residual.
>
> **Selection (orchestrator under R44-95):** "Widen and narrow the claims (Recommended)"
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_R44_102: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_R44_102: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_R44_102: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_R44_102.**

**Derived from tests/v61_closing_gate.py at ec4ed8f081 by gate:ASK[Q_R44_118] (derived ASK-Q_R44_118):**
> header: R44-118
> question: R44-118, an orchestrator pick under R44-95 (delegation quoted in 51-REVIEW-PACKET.md, section Q11).
> QUOTE BEGIN (44-RULINGS-REVIEW.md, verbatim):
> - R44-118 (U4): keep T5 and its one new in-memory one-shot fault at the SEALED seal (reusing
>   `_raise_planted_uncoded_error` and `crashing_seam`), so the RAISED residue is driven end to end; the
>   fault-only reachability stays recorded as accepted under R44-110 (T-44-136). The planner's
>   recommendation as drafted.
> QUOTE END
> Ratify or reopen this pick?
> option: Ratify -- Q_R44_118: the pick is recorded as ratified for the one id named.
> option: Reopen -- Q_R44_118: the pick is recorded as reopened for the one id named; nothing is changed in v6.1.
> option: Not ruling now -- Q_R44_118: the one id named stays NOT_RULED and open.
**End of derived ASK-Q_R44_118.**
