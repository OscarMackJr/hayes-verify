# Phase 55 -- planning picks

## What this record is

Seven picks made while planning Phase 55 (2026-11-18). They settle the Open Questions of `55-RESEARCH.md` and the
gate-shape readings CONTEXT left open. **Every entry is an agent pick, not a developer selection.** R55-01 to R55-04
were made by the orchestrator when it dispatched the planner; each is marked "orchestrator pick, not a developer
selection". R55-05 to R55-07 were made by the planner (gsd-planner); each is marked "planner pick, not a developer
selection". None was asked through `AskUserQuestion`, and none rules on anything a developer ruling names
(D55-01..D55-07, the v6.2 start rulings, R53-01, R53-03, R53-08). They are recorded so that they can be reviewed and
reversed.

Each pick is carried to the closing gate as its own question (D55-05, one question per item) and quoted in
`55-REVIEW-PACKET.md`, section `R55_0k`. The orchestrator shows the packet's pick sections to the developer,
verbatim and as agent picks, before the first `AskUserQuestion` call (plan 55-09).

## R55-01 -- one question per item: the gate count (orchestrator pick, not a developer selection)

**Options considered:**
- (a) Research reading A3/A4: NEXT and NEXT_NONE as one question for the pair; W52-01 and R52-03 as two (28
  questions in 7 calls).
- (b) W52-01 and R52-03 merged into one question (finding plus its pick).
- (c) D55-05 read item by item: NEXT and NEXT_NONE are two questions, as in v6.0; W52-01 and R52-03 are two
  questions; R53-01 is asked like every other carried id (its outcome is now D55-02's implementation).

**Pick (orchestrator pick, not a developer selection):** (c). With R55-05 (four run items) and the seven R55 picks
themselves, the gate holds 40 questions, asked in 10 calls of four: 14 finding items (options `Accept the outcome
as recorded`, `Fix in a later milestone`, `Not ruling now`), 24 pick items (`Ratify`, `Reopen`, `Not ruling now`)
and the NEXT pair (R55-07). The call order is fixed in plan 55-02. The developer's D55-07 ("40, one per item, as
ruled (Recommended)", 55-CONTEXT.md, committed at `7531fa7bdf`) keeps the 40 questions and puts the gate-shape
picks R55-01, R55-05 and R55-07 in call 1. D55-07 thereby confirmed R55-01's count of forty; R55-01 is still asked,
as a call-1 question. The D55-07 question's own composition text miscounted (WR2-3); the packet discloses it.

**Basis:** D55-05 says every carried item is its own question so that a partial ruling closes exactly what it
names; splitting never widens what one answer covers.

**Carried to the packet:** yes

## R55-02 -- the v6.2 opening commit for SC1 (orchestrator pick, not a developer selection)

**Options considered:**
- (a) `8e8c6c0773` (the first v6.2 commit, the start rulings Q1-Q5).
- (b) `13529b2646` (the v6.1 close, tag v6.1); the diff of `tests/v61_closing_packet.py` from it is identical.

**Pick (orchestrator pick, not a developer selection):** (a). `tests/v61_closing_gate.py` must equal its blob at
`8e8c6c0773`. `tests/v61_closing_packet.py` may differ from its blob at `8e8c6c0773` at exactly two lines, 690
(KWR-04, start ruling Q12) and 725 (R53-03, selected verbatim "Fix it too, line-neutral (Recommended)"), both
changed in `a25cadc197`, line count 2309 unchanged. The SC1 test allows exactly those two lines and cites R53-03.

**Basis:** research measured both bases give the same diff; the first v6.2 commit is the narrower reading of "the
v6.2 opening commit".

**Carried to the packet:** yes

## R55-03 -- measured anomalies of the governed suite (orchestrator pick, not a developer selection)

**Options considered:**
- (a) Treat a shard at or over 3600 s as the procedure's automatic pass-2 re-sharding, and an unexpected failure
  as a stop before the gate.
- (b) Record every anomaly as measured and put it to the developer at the gate as its own item.

**Pick (orchestrator pick, not a developer selection):** (b). A shard at or over 3600 s, a failed id outside the
nine or an expected id that passes (including a #10/#11 timeout under D55-03), a Kernel-Power 506/507 standby event
during a shard, or a difference between the two Phase 55 EMS records is recorded exactly as measured and is put to
the developer at the gate as its own item. Nothing is adjusted and nothing is re-run to match. `measure-record` is
never given `--write-manifest`, because it would rewrite existing manifest rows, which no v6.2 ruling names (a
developer stop under start ruling Q7). A `measure-record` refusal other than the CEILING exit is a stop reported to
the developer, not an item.

**Basis:** D55-03 ("Run as is, report"), D55-04, D55-06 and start ruling Q7.

**Carried to the packet:** yes

## R55-04 -- the SC1 wording against the two changed lines (orchestrator pick, not a developer selection)

**Options considered:**
- (a) Read ROADMAP SC1's "only by the KWR-04 comment line" literally and report SC1 failed.
- (b) Disclose in the packet that the v6.1 packet module differs from the opening commit at two lines, the second
  by R53-03, and let the developer rule it at the gate (this pick is itself a gate question).

**Pick (orchestrator pick, not a developer selection):** (b). The packet's Disclosures section states the
two-line difference, cites R53-03 and `a25cadc197`, and names the SC1 test that measures it.

**Basis:** R53-03 is a developer ruling that widened "that one comment line" before Phase 55; the ROADMAP text was
written before it.

**Carried to the packet:** yes

## R55-05 -- the four run items are always asked (planner pick, not a developer selection)

**Options considered:**
- (a) Add an item only when an anomaly occurs (the item set depends on the measured result, so the gate tables and
  the skeleton change after F).
- (b) Four fixed items, asked whatever the measurement shows: RUN_FAILED (the failed ids against the nine),
  RUN_CEILING (each shard's seconds against 3600), RUN_STANDBY (the Kernel-Power 506/507 reads) and EMS55 (the two
  Phase 55 EMS records). Each question points at the packet section that holds the measured figures.

**Pick (planner pick, not a developer selection):** (b). The gate's 40 items, its questions and its skeleton are
fixed before F and never change after it; each anomaly class under R55-03 is its own item, and a clean result is
still ruled by the developer rather than taken as read by an agent.

**Basis:** KGATE-02 asks for a measured result equal to the ruled set; whether it is, is the developer's call at
the gate. Fixed tables keep the F-suite and the post-F record checks state-tolerant.

**Carried to the packet:** yes

## R55-06 -- the freeze commit F (planner pick, not a developer selection)

**Options considered:**
- (a) F is a records-only commit made by the orchestrator after the last tests/scripts commit, with both EMS
  records committed after the run.
- (b) F is the commit that records the developer's EMS Record 1 alone, made directly after the ready-to-freeze
  commit of plan 55-06, as v6.1 did (51-09).

**Pick (planner pick, not a developer selection):** (b). After F, exactly these commits precede the ruling
commit R: E2 (EMS Record 2 alone, after shard 6) and REC (the records commit). Nothing else is committed between
F and R. The packet's suite, EMS and run-condition sections are keyed on the suite state, so committing Record 1
changes nothing the packet renders.

**Basis:** D55-06 brackets the run with the developer's two `!` records "immediately before the first shard and
after the last"; recording Record 1 as F puts the bracket and the frozen surface in one commit.

**Carried to the packet:** yes

## R55-07 -- the options of NEXT and NEXT_NONE (planner pick, not a developer selection)

**Options considered:**
- (a) Re-ask the v6.0 questions with their v6.0 option sets.
- (b) Ask, for each v6.0 item, whether its recorded v6.0 selection is kept or withdrawn: `Keep the v6.0 NEXT
  selection` / `Withdraw the v6.0 NEXT selection` / `Not ruling now`, and the same for NEXT_NONE. The v6.0 labels
  are quoted in the packet, never in a question or option.

**Pick (planner pick, not a developer selection):** (b). No option offers a next step that prepares or starts
anything (CLAUDE.md section Scope; start ruling Q2 "Fixture-only"), so the no-action sweep holds with no pinned
exception.

**Basis:** start ruling Q19 asks that the contradictory pair be put to the developer again; keeping both is a
recordable answer, and it stays visible as a contradiction in the packet.

**Carried to the packet:** yes
