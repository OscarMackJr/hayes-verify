# Phase 60: Target Classification -- Schema & RiskMVP Eight-Fact Record - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in 60-CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-21
**Phase:** 60-target-classification-schema-riskmvp-eight-fact-record
**How asked:** through the orchestrator's own `AskUserQuestion` in the main session, in six calls: area selection, four
area calls, and the closing call. The question text and options below are as asked. Selections are verbatim. No
free-text notes were given.

---

## Area selection (multiSelect true)

**Question as asked:** Phase 60 (Target Classification) has a few open decisions. Which do you want to discuss? The ones you don't pick go to my defaults, listed in each description.

| Option | Description |
|---|---|
| The 4 undefined facts | v2 defines no meaning for owner, tier, service_criticality or data_classification, and says none of them is usable in rules. What does KNOWN_TRUE mean for 'owner'? My default: record this as a finding for you, and ask only the three-state value for each. |
| How each fact is asked | What each of the 8 questions shows you: the v2 definition, and whether to say which controls the answer affects (production KNOWN_FALSE makes CTRL-030 and CTRL-039 not applicable). When to ask: at a blocking checkpoint during execution, after the schema is committed. My default: no option marked 'Recommended', and the v2 definition quoted. |
| Where the record lives | The RiskMVP record must be a new file. tests/fixtures/ems_v2/ would break the demo2 fixture census, which pins json_files at 34; that is why Phase 59 put the copy in docs/ems_v2/. My default: docs/ems_v2/, next to the pin record. |
| Record vs ruling check | How a test proves the record equals your verbatim answers: parse the ruling file, or keep a pinned copy in the test. And what a partial ruling leaves for the facts it doesn't name: absent (the schema rejects the record) or UNKNOWN. My default: parse the ruling record; the RiskMVP record isn't written until all 8 are answered. |

**Selected (verbatim):** "The 4 undefined facts, How each fact is asked, Where the record lives, Record vs ruling check"

---

## The 4 undefined facts

**Question as asked:** The vendored v2 authority gives owner, tier, service_criticality and data_classification the three states (KNOWN_TRUE / KNOWN_FALSE / UNKNOWN). It gives them no meaning and says they are 'not usable in rules in this version', so none of them changes any control's result. How should Phase 60 handle them?

| Option | Description |
|---|---|
| Finding, then ask state (Recommended) | A finding record quotes the v2 text and states that v2 defines no meaning for these four. Each of their questions repeats that, and your answer is recorded as given. No agent supplies a meaning. |
| Finding, all four UNKNOWN | The same finding. These four are still put to you, but each question says that, with no definition, UNKNOWN is the only state that asserts nothing. You still choose. |
| Ask EMS to define them | Draft a request to EMS, like DEMO3-W1-REQ-001, for you to send. The four questions wait for the reply, and Phase 60 cannot finish until it comes. |

**Selected (verbatim):** "Finding, then ask state (Recommended)" (D60-01)

**Question as asked:** Should the RiskMVP record also hold the real value behind a fact, such as the owner's name or the tier number, next to its three-state value?

| Option | Description |
|---|---|
| States only (Recommended) | Each fact is exactly KNOWN_TRUE, KNOWN_FALSE or UNKNOWN, as EFACT-01 says. The schema forbids extra fields. There's nothing that could be mistaken for a value an agent supplied. |
| Optional note per fact | Each fact may also have a free-text note, given by you, verbatim. The schema allows it, and the Phase 61 reader ignores it. |

**Selected (verbatim):** "States only (Recommended)" (D60-02)

---

## How each fact is asked

**Question as asked:** What should each of the 8 fact questions show you besides the three states? (None of the three options will be marked 'Recommended'.)

| Option | Description |
|---|---|
| Definition + effect (Recommended) | Quote the v2 definition, or say there isn't one for the undefined four. Then state neutrally what each state does: production KNOWN_FALSE makes CTRL-030 and CTRL-039 not applicable; KNOWN_TRUE makes them applicable; UNKNOWN leaves them unresolved. |
| Definition only | Quote the v2 definition and nothing about the controls, so the controls can't sway the answer about RiskMVP. |
| Bare states | Only the fact name and the three states. |

**Selected (verbatim):** "Definition + effect (Recommended)" (D60-03)

**Question as asked:** When are the 8 values asked?

| Option | Description |
|---|---|
| Execution checkpoint (Recommended) | In an orchestrator-run plan, after the schema and its tests are committed. A blocking checkpoint, never auto-approved. The ruling record is committed alone, and then the RiskMVP record is written from it by script. |
| Now, in this discussion | Ask the 8 now and commit them as a ruling record before planning. Planning then works from known values. |

**Selected (verbatim):** "Execution checkpoint (Recommended)" (D60-04)

**Question as asked:** How are the 8 questions grouped, and what happens to an 'Other' free-text answer?

| Option | Description |
|---|---|
| One per call; Other is a finding (Recommended) | 8 separate AskUserQuestion calls, each with exactly the three states. Free text is recorded verbatim as a finding and that fact stays unasked until you give one of the three states. It is never mapped by an agent. |
| Four per call; Other is a finding | Two calls of four questions, one fact per question. Free text is handled the same way. |

**Selected (verbatim):** "One per call; Other is a finding (Recommended)" (D60-05)

---

## Where the record lives

**Question as asked:** Where should the RiskMVP classification record go? Both locations are permitted under Q9.

| Option | Description |
|---|---|
| docs/ems_v2/ (Recommended) | Next to the 2.0.3 copy and pin record. No fixture sweep reads it, which is why R59-02 moved the copy there. The Phase 61 reader takes it as its input. |
| tests/fixtures/ems_v2/ | Where the roadmap first pictured test inputs. A new JSON file there would change the demo2 fixture census, which pins json_files at 34. That existing test would go red, and the change would come to you as an EREG finding. |

**Selected (verbatim):** "docs/ems_v2/ (Recommended)" (D60-06)

**Question as asked:** Besides the eight facts, what identifies the record?

| Option | Description |
|---|---|
| Target + ruling ref (Recommended) | Repository URL https://github.com/oscarmackjr-twg/RiskMVP, the full commit 42aa362c76980a934fbaa470e603b48c7ef4b0b7, a schema version, and the path of the Phase 60 ruling record the values came from. additionalProperties false. |
| Target only | Repository URL and full commit. The link to the ruling exists only in the test that compares the record with it. |

**Selected (verbatim):** "Target + ruling ref (Recommended)" (D60-07)

---

## Record vs ruling check

**Question as asked:** How should a committed test prove that the RiskMVP record's eight values equal your verbatim answers?

| Option | Description |
|---|---|
| Parse the ruling record (Recommended) | The test reads the committed Phase 60 ruling file, takes each fact's 'Option selected (verbatim)' line, and compares it with the record. It also checks the ruling has exactly 8 fact sections, one per fact, with no duplicates. Each rule has an in-memory leg that shows it can fail, as in Phase 59. |
| Pinned copy in the test | The test holds the 8 answers as constants and compares the record with them. This is simpler, but the answers then live in two places, and the test would not notice if the ruling file changed. |

**Selected (verbatim):** "Parse the ruling record (Recommended)" (D60-08)

**Question as asked:** If the checkpoint stops partway, for example after 5 of 8 facts, what happens?

| Option | Description |
|---|---|
| Keep answers, pause (Recommended) | The answered facts are committed verbatim in the ruling record. No RiskMVP record is written, because the schema needs all 8 and no agent may default one. The phase pauses at the checkpoint, and only the unanswered facts are asked later. |
| Start over next time | A partial set is not committed. All 8 are asked again in one later session. |

**Selected (verbatim):** "Keep answers, pause (Recommended)" (D60-09)

---

## Closing

**Question as asked:** We've covered the four areas: the undefined facts, how each fact is asked, where the record lives, and the record-vs-ruling check. Is anything else unclear, or shall I write 60-CONTEXT.md?

| Option | Description |
|---|---|
| I'm ready for context | Write 60-CONTEXT.md and 60-DISCUSSION-LOG.md, with these answers recorded verbatim as D60-01 onwards, and commit them alone. |
| Explore more gray areas | I'd suggest 2-4 more, for example how strict the schema is, or the version field. |

**Selected (verbatim):** "I'm ready for context"

## Claude's Discretion

The schema's `$id`, title and version, the file names inside the Q9 patterns, how the effect text is derived from the
copy, and the plan split. See 60-CONTEXT.md.

## Deferred Ideas

Raw values behind facts, and an EMS request to define the four undefined fields. See 60-CONTEXT.md.
