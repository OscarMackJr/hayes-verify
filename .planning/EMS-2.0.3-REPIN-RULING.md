# Hayes ruling -- re-pin to EMS applicability authority 2.0.3 (2026-11-20)

## What this record is

After v6.3 shipped (cc895019dc, local tag v6.3), the developer asked: "i need a   Hayes ruling to re-pin to 1544dc1, then
the code that reads the decisions." (verbatim). The orchestrator put three questions to the developer. This file records
the answers verbatim and is committed alone. It is to be cited as a start ruling of milestone v6.4; it opens nothing by
itself, changes no pin, and authorizes no run.

**Relay path.** Asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-20, three questions
in one call, `multiSelect` false; no subagent sat between any question and its answer. The option marked "(Recommended)"
was the orchestrator's recommendation.

**The input.** The EMS notice "demo pin and status", pasted by the developer into the main session on 2026-11-19 (during
Phase 57; recorded then as outside v6.3, not applied): EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-2.0.3 at
`1544dc19ba235d732c832d1651895550ed5a265d` (signed off 2026-11-17); EMS demo commit
`755cb275564f44b0af15dcad86267d809fe23f79`; EMS frozen until after the demo; verify via the three steps in EMS
`docs/DEMO3_W1_REQ_001_NOTICE_2_0_3.md` "How to verify" before re-pinning; consumption rules: a no-rule decision is a
decision, never "not applicable"; NOT_YET_DECIDED shows as undecided; UNKNOWN never resolves to not-applicable. The
Hayes side pins EMS `62a8955` today (`docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, the demo1a/1b packets), which
carries none of the 21 decisions. None of these EMS claims has been verified from the Hayes side.

---

## E1 -- Re-pin

**Question as asked:** Hayes re-pin ruling. The EMS 2.0.3 notice (pasted 2026-11-19) pins EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-2.0.3 at 1544dc19ba235d732c832d1651895550ed5a265d (signed off 2026-11-17; demo commit 755cb275564f44b0af15dcad86267d809fe23f79): 3 not_applicable rules and 18 no-rule decisions (AA4-GOV-001..021), 59 controls NOT_YET_DECIDED. It says to re-pin only when its three verify steps all print PASS (--validate --at-pin at 1544dc1; plain --validate at 87a46d1 or later; the notice check). Hayes pins EMS 62a8955 today. What is the Hayes ruling?

**Options offered, in order:**

- `Re-pin once 3 steps PASS (Recommended)` -- "Hayes re-pins its EMS applicability authority from 62a8955 to 1544dc19ba (2.0.3), conditional on you running the notice's three verify steps and all three printing PASS, with the output recorded before any pin changes. A non-PASS stops the re-pin for you."
- `Re-pin now, verify later` -- "Hayes re-pins to 1544dc19ba now; the three verify steps are run and recorded afterwards. This departs from the notice's 'verify before re-pinning'."
- `Not ruling yet` -- "Nothing is recorded; the pin stays 62a8955."

**Option selected (verbatim):** "Re-pin once 3 steps PASS (Recommended)"

**Free-text notes (verbatim):** none

## E2 -- Vehicle

**Question as asked:** Where does the work go? No milestone is open, and code that reads the decisions edits src/, tests/ and the pinned records.

**Options offered, in order:**

- `Open v6.4 for it (Recommended)` -- "Commit this ruling alone now, then /gsd-new-milestone v6.4 with it as a start ruling (fixture-only; src/tests edits allowed for this work only; CLAUDE.md § Scope unchanged: no run). Then research, roadmap and phases: verify and re-pin first, then the decision reader."
- `Quick task, no milestone` -- "A /gsd-quick task re-pins and adds the reader outside any milestone. Faster, but with no roadmap, no phase verification and no audit, which is unlike every milestone here so far."

**Option selected (verbatim):** "Open v6.4 for it (Recommended)"

**Free-text notes (verbatim):** none

## E3 -- Reader scope

**Question as asked:** How much should the decision-reading code cover? Without the target's classification facts, the 3 rule-based controls resolve to APPLICABILITY_UNRESOLVED (UNKNOWN never resolves to not-applicable), so the resolved count stays at 0 for them.

**Options offered, in order:**

- `Read decisions, rules as given (Recommended)` -- "Read the v2 authority shape at the pin and apply the three consumption rules exactly: a no-rule decision is a decision, never 'not applicable'; NOT_YET_DECIDED shows as undecided; UNKNOWN never resolves to not-applicable. Supplying the eight classification facts on the target is a later, separate decision."
- `Also add the 8 facts` -- "Also extend the target description to carry the eight classification facts, so the 3 rule-based controls can resolve to not-applicable when every condition is KNOWN_FALSE."

**Option selected (verbatim):** "Read decisions, rules as given (Recommended)"

**Free-text notes (verbatim):** none

---

## Scope as read by the orchestrator, stated so it can be corrected

- The pin changes only after the developer runs the notice's three verify steps on the EMS tree (they are commands on
  the EMS repository, run by the developer with `!`, not by an agent) and all three print PASS, with the output
  recorded in v6.4 before any pin write. Any non-PASS is a stop for the developer.
- v6.4 is opened with `/gsd-new-milestone`, citing E1-E3 as start rulings; its own start questions settle the rest
  (fixture-only, the permitted `src/`/`schemas/`/`tests/` paths, the expected-failure changes a re-pin causes).
- The decision reader applies the three consumption rules exactly. The eight classification facts on the target are
  not in scope (E3); the three rule-based controls therefore resolve to APPLICABILITY_UNRESOLVED until a later ruling.
- Hayes tests that expect all 21 controls to refuse under 62a8955 may change outcome after the re-pin; that is expected
  and is ruled inside v6.4, never repaired silently.
- Not decided here: anything beyond E1-E3. CLAUDE.md § Scope is unchanged: no run, push, merge, workflow dispatch,
  binding activation or contact with a target repository. The developer's uncommitted CLAUDE.md swap and
  `tests/demo3_run_request_draft.py` re-pin stay uncommitted.

---

## Addendum 2026-11-20 -- the developer's follow-up message, and rulings E4-E5

Appended after aca959a35f; nothing above this line is changed. E3 above is **superseded by E4** and is kept as
history.

**The developer's message (verbatim, typed into the main session after aca959a35f):**

```
1. Re-pin to 1544dc19ba235d732c832d1651895550ed5a265d. It replaces ae15c7458e49c8f55cc58c61bab04bc716aa9892 (2.0.2) and 31addfa95ffc5c2d6805c73fa1f34d6ccbe313eb (2.0.1); if Hayes pins either, move straight to 1544dc19ba235d732c832d1651895550ed5a265d.
2. The target description must carry the eight classification facts.
3. Hayes must read the published v2 shape.
```

**What the orchestrator checked before asking.** No tracked file outside `.planning/` names `ae15c7458e`,
`31addfa95f` or `1544dc19ba` (Grep over the tree, `.planning/**` excluded): Hayes pins neither 2.0.2 nor 2.0.1; it
pins EMS `62a8955`, so the move is `62a8955` -> `1544dc19ba`, the move E1 already rules. Point 2 contradicts E3. Point
3 matches E3's "read the v2 authority shape".

**Relay path.** The orchestrator's own `AskUserQuestion` in the main session, 2026-11-20, two questions in one call,
`multiSelect` false; no subagent between question and answer.

## E4 -- E3 versus the eight classification facts

**Question as asked:** Your point 2 says the target description must carry the eight classification facts. Committed ruling E3 (aca959a35f) put those facts out of scope. How should this be recorded?

**Options offered, in order:**

- `E4 supersedes E3 (Recommended)` -- "Append E4 to EMS-2.0.3-REPIN-RULING.md, quoting your three points verbatim. v6.4 then also extends the target description with the eight facts. Their values for the target are yours to give, asked fact by fact in v6.4 and never guessed. Any fact left UNKNOWN still gives APPLICABILITY_UNRESOLVED. E3 stays in the file, marked as superseded."
- `Keep E3, facts later` -- "Record your message as received, but E3 stands: v6.4 leaves out the facts and a later milestone adds them."
- `These are EMS's words, not a ruling` -- "Your message relays EMS requirements. Record it as input only, and keep E1-E3 unchanged."

**Option selected (verbatim):** "E4 supersedes E3 (Recommended)"

**Free-text notes (verbatim):** none

## E5 -- Verify first

**Question as asked:** Point 1 says to re-pin to 1544dc19ba. Does the E1 condition still hold: you run the notice's three verify steps on the EMS tree and all three print PASS before any pin changes?

**Options offered, in order:**

- `Keep verify-first (Recommended)` -- "E1 stands unchanged: no pin write until your three EMS verify steps print PASS and their output is recorded."
- `Re-pin without the steps` -- "Drop the E1 condition: the pin moves in v6.4 without the three steps. This departs from the notice's 'verify before re-pinning'."

**Option selected (verbatim):** "Keep verify-first (Recommended)"

**Free-text notes (verbatim):** none

## Scope after E4-E5, as read by the orchestrator, stated so it can be corrected

- E1 stands unchanged (E5): the pin moves `62a8955` -> `1544dc19ba235d732c832d1651895550ed5a265d` only after the
  developer's three EMS verify steps print PASS, with the output recorded in v6.4 before any pin write.
- E2 stands: the work goes in milestone v6.4.
- v6.4 does three things (E4, on the developer's points 1-3): re-pin; read the published v2 authority shape and apply
  the three consumption rules (a no-rule decision is a decision, never "not applicable"; NOT_YET_DECIDED shows as
  undecided; UNKNOWN never resolves to not-applicable); and extend the target description to carry the eight
  classification facts.
- The value of each fact for the target is the developer's to give, asked fact by fact inside v6.4; no agent infers or
  defaults one. A fact left UNKNOWN keeps a rule-based control at APPLICABILITY_UNRESOLVED.
- Not decided here: the fact values, the permitted paths, and the tests whose outcome changes. CLAUDE.md § Scope is
  unchanged: no run, push, merge, workflow dispatch, binding activation or contact with a target repository.
