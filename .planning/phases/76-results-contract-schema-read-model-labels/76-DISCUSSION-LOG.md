# Phase 76: Results Contract -- Schema, Read Model & Labels - Discussion Log

> **Audit trail.** Decisions are captured in 76-CONTEXT.md. This log preserves the alternatives considered. It is
> also the verbatim record of the label-wording ruling (D76-11..14), which the developer chose as that ruling's form.

**Date:** 2026-12-07
**Phase:** 76-results-contract-schema-read-model-labels
**Areas discussed:** Phase 75 carried debt; Ruled table as data + module home; Live-label wording (3 cases);
Measured-shape fixture + 13/14

**Relay path.** The developer ran `/gsd-discuss-phase 76` in the main session. Every question below was asked by the
orchestrator's own `AskUserQuestion`. No subagent sat between any question and its answer. The calls were:
1. one area selection (multiSelect);
2. four calls of four questions each (`multiSelect` false);
3. one closing call.

No free-text notes were given to any question. The (Recommended) marker was in the label as offered. Option texts are
given verbatim; quoted label words keep the typographic quotes as offered.

---

## Area selection

**Question:** "Which areas do you want to discuss for Phase 76 (Results Contract: Schema, Read Model & Labels)?"
(multiSelect)

**Options:**
- "Phase 75 carried debt"
- "Ruled table as data + module home"
- "Live-label wording (3 cases)"
- "Measured-shape fixture + 13/14"

**Selected:** all four.

---

## Phase 75 carried debt

**Q1:** "Where do the Phase 75 debt fixes go in Phase 76?"

| Option | Description | Selected |
|--------|-------------|----------|
| Dedicated first plan (Recommended) | Plan 76-01 fixes the debt in the Phase 75 test files before any contract code exists. The contract plans then build on a closure gate that is known to be sound. | ✓ |
| Fold into contract plans | Each fix rides in whichever contract plan is nearest to it. Fewer plans, but debt and new work mix in one diff. | |
| Last plan, after the contract | Build the contract first and clear the debt at the end. The risk is that the read model consumes a table whose closure gate still has CR-01. | |

**Q2:** "How much of the carried debt does Phase 76 close?"

| Option | Description | Selected |
|--------|-------------|----------|
| All of CR-01, WR-01..08 and IN-01..10 (Recommended) | Close everything that was carried, so nothing is carried twice. Each fix is small and in test code. | ✓ |
| CR + WR now, IN carried on | Fix the critical issue and the 8 warnings. The 10 info items carry to Phase 77 as named debt. | |
| Only items touching the Phase 76 surface | IN-01 (origin of a control with no slots), WR-05 (retyped Gate-4 map) and WR-08 (shard counts). The rest carry on. | |

**Q3:** "If a debt fix would change an existing assertion (not just add one), who decides?"

| Option | Description | Selected |
|--------|-------------|----------|
| Keep fixes additive; a forced assertion change STOPs for you (Recommended) | Matches the Phase 27 precedent for hardening governance tests. New plants and legs are agent work. Changing what an existing test asserts goes to you. | ✓ |
| Agent may change assertions when the review prescribes the fix | Faster, but a governance test's meaning could shift without a ruling. | |

**Q4:** "In the read model, what happens to a control whose results cite no evidence record at all? (This is IN-01's
case.)"

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse: the read model raises (Recommended) | Consistent with the unknown-token refusal in D5SEM-03. C7 ruled four origin labels and none fits, so no default is invented. A planted control proves the refusal fires. | ✓ |
| Ask for a fifth origin label | For example, 'no evidence cited'. This would need a new semantics ruling before Phase 76 can use it. | |

---

## Ruled table as data + module home

**Q1:** "Where does the report-read semantics table (and the results schema) live?"

| Option | Description | Selected |
|--------|-------------|----------|
| docs/demo5/ (Recommended) | SEMANTICS_TABLE.json and RESULTS.schema.json sit beside the code that reads them. This follows the docs/demo3/ precedent, where demo3_support_derivation reads PER_CONTROL_DESIGN_RECORD.json. | ✓ |
| Package data under src/hayes_verify/ | The JSON ships inside the package, next to the module. New ground for this repo. | |
| schemas/ for the schema, docs/demo5/ for the table | Matches where the run_service terminal-record schema lives (schemas/). | |

**Q2:** "How is the data file tied to what you ruled in sitting 1?"

| Option | Description | Selected |
|--------|-------------|----------|
| Copy the ruled rows; a test proves equality (Recommended) | The rows are copied from 75-DRAFT at the draft sha that S1 ruled. A named test asserts the file equals ruled_rows over the committed sittings, after CR-01 is fixed, so a later re-ruling turns it red. The code never reads .planning/. | ✓ |
| Hand-written table in code; a test proves equality | A Python mapping with no default branch. But D5SEM-03 says 'data file', so this would bend the requirement wording. | |

**Q3:** "How are the new modules split? None may carry a pinned prefix (D5GOV-01)."

| Option | Description | Selected |
|--------|-------------|----------|
| Split by concern, demo5_ prefix (Recommended) | For example, demo5_semantics (table load and category lookup, refusing unknown tokens), demo5_read_model (pure rows) and demo5_labels (live label and origin). Each gets its own purity test. The planner fixes the exact names. | ✓ |
| One module, demo5_results | Fewer files and one purity test. The module gets larger, and Phase 77's renderer imports all of it. | |
| You decide | The planner picks, within D5GOV-01. | |

**Q4:** "Where is the results schema enforced?"

| Option | Description | Selected |
|--------|-------------|----------|
| In the read model and in tests (Recommended) | The read model validates its own output against the schema and refuses on failure, so it fails closed. The tests also carry the planted negative controls (D5SCH-01/02). | ✓ |
| Tests only | The schema documents the shape, and only the tests validate fixture outputs. At runtime a malformed result would pass silently. | |

---

## Live-label wording (3 cases) -- the wording ruling (D76-11..14)

**Q1:** "What does the label say when manifest.retained_set_sha256 is null (case a)?"

| Option | Description | Selected |
|--------|-------------|----------|
| "Fixture run: no material was retained from the target" (Recommended) | States what the record proves (no retained set) and nothing more. | ✓ |
| "Fixture run" | Terse. The reader has to infer what that means. | |

**Q2:** "What does it say when retained_set_sha256 is non-null but no consumption record matches the run's run_id and
manifest_sha256, because the record is absent or does not match (case b)?"

| Option | Description | Selected |
|--------|-------------|----------|
| "Retained replay, not matched to an authorized run" (Recommended) | Honest about the middle state: a retained set exists, but no committed authorization binds this run. The label still renders. | ✓ |
| Refuse to render the label | The read model raises. Safer, but a fixture test of a retained replay without a record could not produce a report at all. | |

**Q3:** "What does it say when a consumption record matches (case c, the v6.7 run)?"

| Option | Description | Selected |
|--------|-------------|----------|
| "Authorized run under <authorization>, target <repo>@<sha>", without the word "live" (Recommended) | Every field comes from the consumption record. It avoids "live", which would overclaim when most controls rest on synthetic evidence. The per-control origin (C7) carries the rest. | ✓ |
| "Live run under <authorization>, target <repo>@<sha>" | Matches the roadmap's 'live label' phrasing, but invites a reading that every result describes RiskMVP. | |

**Q4:** "Does your answer here count as the ruling on the label wording (open research item 6)?"

| Option | Description | Selected |
|--------|-------------|----------|
| Yes: recorded verbatim in 76-DISCUSSION-LOG with the relay path (Recommended) | These questions are asked by the orchestrator's own AskUserQuestion with no subagent in between. CONTEXT cites them as the wording ruling, and no extra checkpoint is needed. | ✓ |
| No: hold a separate blocking checkpoint in a Phase 76 plan | The drafted words are shown again at a checkpoint:human-verify sitting before any label code is committed. | |

---

## Measured-shape fixture + 13/14

**Q1:** "D5READ-02 wants a fixture whose shapes and values are 'measured from the real v6.7 package', but Q10 lets
only the Phase 78 render read the store. Where do the fixture values come from?"

| Option | Description | Selected |
|--------|-------------|----------|
| In-repo sources only (Recommended) | Values come from the committed clean fixture, run through the existing run service into tmp_path, plus the values already measured and committed in 74-OUTCOME.md and RESEARCH §1.2, each one cited. Phase 76 reads nothing under C:/temp/v67-run. Phase 78 checks the fixture against the real package. | ✓ |
| One read-only measurement of the store in Phase 76 | Widens Q10; this answer would be the ruling. The values would be exact, but a second phase would touch the real store. | |

**Q2:** "ROADMAP Phase 76 SC4 says '13 synthetic-only'. D5LABEL-02 was corrected to 14 under Q11. How is SC4 read?"

| Option | Description | Selected |
|--------|-------------|----------|
| Read as 14; correct the SC4 text by hand, citing Q11 and this answer (Recommended) | The fixture reproduces 14 / 2 / 1 / 4. The roadmap text then agrees with the requirement the verifier checks. | ✓ |
| Read as 14; leave the ROADMAP text | No edit to the roadmap. The verifier has to be told that SC4's 13 is superseded. | |

**Q3:** "When the retained set is NOT supplied, how does the read model derive each control's evidence origin?"

| Option | Description | Selected |
|--------|-------------|----------|
| From the package's own record ids/sources; cross-check and refuse on disagreement when the set IS supplied (Recommended) | Same derivation as the Phase 75 disclosure (fixture:synthetic prefix, WORKFLOW_SLOTS, supplied[]). With the retained set present, the origins must agree with retained_index, or the read model refuses. | ✓ |
| Require the retained set for any origin label | Without it, no origin is shown. That needs a fifth 'origin not established' label and a new ruling. | |

**Q4:** "The case-c label test needs a matching consumption record. Which one does it use?"

| Option | Description | Selected |
|--------|-------------|----------|
| A synthetic record built in tmp_path, plus a read-only shape leg over the committed v6.7 record (Recommended) | The three-case and load-bearing legs use synthetic records. A separate leg reads the committed .planning record, which is in-repo, read-only. It reaches the name only through the run_service_store constant and never binds monkeypatch, so the consumption sweeps stay green. | ✓ |
| Synthetic records only | The committed v6.7 record is not touched until Phase 78. | |

---

## Closing

**Question:** "We've covered Phase 75 debt, the table as data and module home, the label wording, and the fixture with
the 13/14 count. All 16 answers were the Recommended option. Anything still unclear?"

**Options:**
- "I'm ready for context"
- "Explore more gray areas"

**Selected:** "I'm ready for context"

## Claude's Discretion

- File names.
- Test names.
- The plan split after 76-01.
- How the read model accepts its optional inputs.
- Shard placement, by measured duration (P4).

## Deferred Ideas

- The Markdown renderer and its gates: Phase 77.
- Checking the fixture against the real package: Phase 78.
- Any change to `fixture_statement` or `FIXTURE_LIMITATION`: needs a developer ruling (P1).
