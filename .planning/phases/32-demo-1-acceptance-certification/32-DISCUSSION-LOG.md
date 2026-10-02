# Phase 32: DEMO-1 Acceptance Certification - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md; this log preserves the alternatives considered.

**Date:** 2026-10-02
**Phase:** 32-demo-1-acceptance-certification
**Areas discussed:** Replay proof durability, Packet content boundary, Open run observations, Acceptance gate shape

**Relay path.** Every question was asked by the orchestrator's own AskUserQuestion in the main session. Every
selection below is quoted verbatim as that tool returned it, and no subagent sat between any question and its
answer. Options marked "(Recommended)" were the orchestrator's recommendations, each labelled "Agent
recommendation" in its description; selecting one is the developer's ruling.

**Not asked, and not ruled here:** whether the sealed package meets the charter's acceptance criterion. That
is reserved for the blocking acceptance checkpoint. Every question below is about how the phase is built.

**A correction made during the discussion.** The orchestrator first presented the three Phase 31 run
observations as open, from 31-06-SUMMARY.md. Before asking about them it read 31-RED-OBSERVATIONS.md and told
the developer that they had been reconciled by offline inspection on 2026-10-01 (12 = 3 + 4 + 5; `SECURITY.md`
and `CODEOWNERS` absent from the retained tree listing; `deploy.yml` read by design for EMS-CTRL-042), and that
the developer had ruled "the wording doesn't matter to my Go ruling, record that" (`1e53ee1c3b`), a ruling
that is explicitly not an acceptance of the result. The area's questions were asked on that footing.

---

## Areas selected

**Question:** "Which areas do you want to discuss for DEMO-1 Acceptance Certification?" (multi-select)

**Offered:** Replay proof durability; Packet content boundary; Open run observations; Acceptance gate shape.

**Selected, verbatim:** "Replay proof durability, Packet content boundary, Open run observations, Acceptance gate shape"

## Replay proof durability

**Question:** "The named replay test reads the real package under evidence/demo1a_runs/, which exists only on
this machine. What should that test do on a tree where the package is absent?"

| Option | Description |
|---|---|
| Skip, named reason (Recommended) | Agent recommendation. pytest.skip with a pinned reason string: the proof was not performed here, and says so. It never passes without the package. The always-on mechanism test over the synthetic corpus stays green everywhere. |
| Fail closed | The test goes red wherever the package is missing. Strictest reading of 'missing evidence is a governed stop', but the full suite is then red on every other tree and after the package is ever removed. |
| Absent-or-exact | Mirror test_aa4_run_record_sink.py: pass when evidence/ is absent, and when present require the exact pinned digest and a byte-identical replay. Green everywhere, but a pass on an absent package can be misread as a proof. |

**Selected, verbatim:** "Skip, named reason (Recommended)"

**Question:** "With a skip on other trees, the only durable trace of the performed replay is whatever gets
committed. What record of the certifying replay should be committed?"

| Option | Description |
|---|---|
| Digest-only JSON record (Recommended) | Agent recommendation. A docs/demo1b/ record in the DEMO_1A_CERTIFYING_MEASUREMENT.json pattern: the commit it was measured at, the exact command, sealed and replayed package sha256, the 12 retained artifact digests, exit codes, netblock on. No evidence bytes. The acceptance packet cites it, and a test pins the record to the digests the run printed. |
| Ledger quote only | The command and its verbatim output go into 32-RED-OBSERVATIONS.md and the packet quotes them. No new record type or schema; nothing machine-checkable beyond the test itself. |
| Inside the packet only | The replay result is a section of the acceptance packet's JSON rather than its own record. One artifact fewer, but the packet then has to exist before the replay is recorded. |

**Selected, verbatim:** "Digest-only JSON record (Recommended)"

**Question:** "\"Reproduces the sealed package\" under PACKAGE-03 means package.json is byte-identical. The
replayed run also re-retains every response it is served. How much must match for the replay to count as
proven?"

| Option | Description |
|---|---|
| Package and retained set (Recommended) | Agent recommendation. package.json byte-identical, every re-retained RESP-nnnn .json and .body byte-identical to the sealed one, and every retained artifact consumed exactly once. Catches a response the pipeline read but never bound into the package. |
| package.json only | Exactly the PACKAGE-03 rule and what the existing synthetic test asserts: package bytes equal, no unconsumed artifact. Smallest claim, and the one Success Criterion 1 literally names. |
| You decide | Leave the comparison scope to the researcher and planner, provided package.json byte-identity is the minimum. |

**Selected, verbatim:** "Package and retained set (Recommended)"

**Question:** "The replay can only ever be re-performed while the one untracked copy of the package exists,
and it holds private RiskMVP content. How should Phase 32 treat that single copy?"

| Option | Description |
|---|---|
| Stays one copy, disclosed (Recommended) | Agent recommendation. Nothing copies the package anywhere. The packet discloses that the proof is re-performable only on this machine while the copy exists; the committed digest record is what survives its loss. No agent duplicates private content. |
| I back it up myself | You make a copy outside the repository, in your own environment. No agent copies it. The packet records that a developer-held copy exists, without its location. |
| Agent makes a local backup | An agent copies the run directory to a path you name outside the repository before any replay touches it. A second copy of private content, made by an agent; needs your wording on whether that is within the Scope amendment. |

**Selected, verbatim:** "Stays one copy, disclosed (Recommended)"

**Question:** "More questions about Replay proof durability, or move to the next area? (Remaining: Packet
content boundary, Open run observations, Acceptance gate shape)"

**Offered:** Next area; More questions.

**Selected, verbatim:** "Next area"

## Packet content boundary

**Question:** "The acceptance packet is committed, and RiskMVP is a private repository. What may the packet
carry from the retained evidence?"

| Option | Description |
|---|---|
| Identifiers and digests only (Recommended) | Agent recommendation. Control ids, states, stage and limitation codes, evidence record ids, repository paths, sha256 digests, counts. No retained response body, file content or excerpt. A named test sweeps the packet for any retained body bytes. Paths such as deploy.yml are already in the committed 31 ledger. |
| Digests, no paths | Stricter: evidence is named by record id and digest only, and target file paths are withheld from the packet too. Harder for you to read at the gate; the paths already committed in Phase 31 stay as they are. |
| Excerpts allowed | The packet may quote short excerpts of retained evidence where it helps you judge traceability. Commits private content to this repository's history. |

**Selected, verbatim:** "Identifiers and digests only (Recommended)"

**Question:** "Success Criterion 2 checks \"the packet's schema\" for score and compliance fields, so the
packet needs a machine-readable form. What form and home should it take?"

| Option | Description |
|---|---|
| JSON + schema + rendered .md (Recommended) | Agent recommendation. docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json validated by a new closed schema (additionalProperties: false at every level), plus a .md rendered from it for you to read at the gate, with a test that the .md says nothing the JSON does not. Mirrors DEMO_1A_CERTIFICATION.json/.md. |
| JSON + schema only | One artifact; you read the JSON (or the review packet quotes it) at the gate. No render to keep in step. |
| Markdown packet in the phase dir | A 32-ACCEPTANCE-PACKET.md like 31-GO-NO-GO-PACKET.md, with the 'schema' being a pinned heading and field list the test inspects. Lighter, but the no-score check is then a text sweep rather than a schema property. |

**Selected, verbatim:** "JSON + schema + rendered .md (Recommended)"

**Question:** "How should the packet's contents come into being?"

| Option | Description |
|---|---|
| Built by code from the sealed package (Recommended) | Agent recommendation. A pure builder derives the packet from package.json, the committed prediction, the consumption record and the replay record. The committed packet is pinned by digest; where the package is present a test rebuilds it and requires byte equality, and skips with the same named reason where it is absent. Disclosures come from a pinned, cited list. |
| Agent-written, test-pinned | An agent writes the JSON by reading the package; tests pin its counts and per-control rows against the package when present. No builder module (no new SEC-23-01 registration), but transcription is the only link between package and packet. |
| You decide | Leave it to research and planning, provided every figure in the packet is checked against the sealed package by a named test. |

**Selected, verbatim:** "Built by code from the sealed package (Recommended)"

**Question:** "\"No aggregate score and no compliance claim\" has to be enforced by a named check. How wide
should that check reach?"

| Option | Description |
|---|---|
| Schema keys and all text (Recommended) | Agent recommendation. (1) A walk of the closed schema proving no property name is score-, grade-, percentage- or compliance-shaped; (2) a sweep of every string value in the JSON and every line of the rendered .md for a pinned vocabulary (compliant, compliance, score, grade, percent, %, pass rate, certified) with pinned, counted exceptions such as the 'not a compliance claim' statement itself; (3) no numeric field other than the per-state counts and listed totals. |
| Schema keys only | Exactly what Success Criterion 2 names: a code-inspection check over the schema's property names. Free text in the packet is not swept. |
| Schema keys plus JSON values | The schema walk and the value sweep over the JSON, but the rendered .md is covered only by the 'says nothing the JSON does not' test. |

**Selected, verbatim:** "Schema keys and all text (Recommended)"

**Question:** "More questions about Packet content boundary, or move to the next area? (Remaining: Open run
observations, Acceptance gate shape)"

**Offered:** Next area; More questions.

**Selected, verbatim:** "Next area"

## Open run observations

**Question:** "The three observations were reconciled in Phase 31 by an agent's inspection, recorded as
ledger prose. How should they enter the acceptance packet?"

| Option | Description |
|---|---|
| Re-derived by the builder (Recommended) | Agent recommendation. The packet builder derives them from the sealed package itself: the retained-request ledger grouped by stage (3 + 4 + 5), the evidence record list (five records, EV-1003 included), and each ruled path without a record shown against the retained tree listing. Tests pin the figures; the Phase 31 ledger is cited as the earlier reading, not as the source. |
| Cited from the Phase 31 ledger | The packet carries them as disclosure entries that cite 31-RED-OBSERVATIONS.md by section. Nothing is re-measured; the packet rests on the earlier inspection. |
| Both, with a cross-check | Builder-derived figures plus a test that they equal the figures the Phase 31 ledger recorded, so a disagreement between the two readings turns a test red before the gate. |

**Selected, verbatim:** "Re-derived by the builder (Recommended)"

**Question:** "ACCEPT-02 wants \"actual against predicted per-control outcome\". The Phase 28 prediction
registered 21 UNSUPPORTED and NO_CONTROL_RESOLVED. How deep should the packet's comparison go?"

| Option | Description |
|---|---|
| Every field the prediction registered (Recommended) | Agent recommendation. One row per control comparing each field the committed prediction actually carries (state, refusing check, code), each marked equal or different by a test, with no summary verdict. Anything the prediction never registered (evidence record set, request count, absent paths) goes in a separate 'not predicted' section, never shown as a match. |
| Per-control state only | 21 rows of predicted state against actual state, plus the per-state counts. Exactly what ACCEPT-02 names; refusal codes and stage are not compared. |
| State, plus run-level outcome | Per-control state rows, and one run-level row for exit code and NO_CONTROL_RESOLVED. Per-control refusal codes are not compared. |

**Selected, verbatim:** "Every field the prediction registered (Recommended)"

**Question:** "A field-by-field comparison could show a difference the state-level match hid (for example a
refusal code unlike the predicted one). If the builder finds any 'different' row, what happens before the
acceptance gate?"

| Option | Description |
|---|---|
| Stop for your ruling first (Recommended) | Agent recommendation. Any 'different' row is a developer-ruling trigger: the phase stops, shows you the rows as measured, and you rule how the packet presents them before the acceptance gate is prepared. No agent explains a divergence away. |
| Report it, proceed to the gate | The rows appear in the packet as measured, flagged 'different', with no agent explanation, and the phase runs on to the acceptance gate where you see them. |
| Agent explains, then gate | An agent investigates the cause offline and the packet carries the rows plus a labelled agent analysis; you see both at the gate. |

**Selected, verbatim:** "Stop for your ruling first (Recommended)"

**Question:** "The go/no-go packet said Contents: read covers \"the workflow file\", singular, while the
platform provider read two. You ruled the wording did not matter to your Go, and that ruling is not an
acceptance of the result. Should the acceptance packet carry this?"

| Option | Description |
|---|---|
| Yes, as a disclosure with the ruling cited (Recommended) | Agent recommendation. One disclosure entry: what the go/no-go packet said, what the run read, and your 2026-10-01 ruling quoted verbatim with its commit (1e53ee1c3b) and its stated limit. You see it again at the acceptance gate rather than having to remember it. |
| No, Phase 31's record suffices | The acceptance packet lists EV-1003 among the evidence records and nothing more; the wording gap and its ruling stay in the Phase 31 ledger. |
| Yes, and ask it as a gate item | Carry the disclosure and also put a separate acceptance-gate item asking whether the two-workflow read affects acceptance. |

**Selected, verbatim:** "Yes, as a disclosure with the ruling cited (Recommended)"

**Question:** "More questions about Open run observations, or move to the next area? (Remaining: Acceptance
gate shape)"

**Offered:** Next area; More questions.

**Selected, verbatim:** "Next area"

## Acceptance gate shape

**Question:** "The charter's acceptance criterion has two limbs: every control in the declared scope
accounted for, and every machine conclusion traceable to authoritative EMS semantics and retained evidence.
How many items should the acceptance gate ask?"

| Option | Description |
|---|---|
| Three: each limb, then acceptance (Recommended) | Agent recommendation. ACCOUNTED, TRACEABLE and ACCEPTANCE, each its own AskUserQuestion call and its own verbatim ruling. Only the ACCEPTANCE item can record the package as accepted; it is never inferred from the two limb rulings, and a test proves that. |
| One: ACCEPTANCE | A single item asking whether the package meets the charter's criterion as a whole. Simplest record; your reasoning on each limb is not captured separately. |
| Two: the limbs only | ACCOUNTED and TRACEABLE, with acceptance defined as both ruled met. Shorter, but acceptance is then derived by rule from two rulings rather than stated by you. |

**Selected, verbatim:** "Three: each limb, then acceptance (Recommended)"

**Question:** "Which options should each acceptance-gate item offer? As at the Phase 27 and 31 gates, no
option carries a preference when asked, and Other records a free-text condition verbatim."

| Option | Description |
|---|---|
| Meets / Does not meet / Not ruling now (Recommended) | Agent recommendation. Three options per item. 'Not ruling now' leaves that item unruled and recorded as such, as ID_LOOKUP allowed in Phase 31; nothing is inferred from it. |
| Meets / Does not meet | Two options per item, as GO_NO_GO offered. Declining to rule is done by not answering, and the item stays NOT YET RULED. |
| Add 'Meets, with stated limits' | Four options: Meets / Meets, with stated limits / Does not meet / Not ruling now. The limits are the packet's disclosures; choosing it records acceptance subject to them. |

**Selected, verbatim:** "Meets / Does not meet / Not ruling now (Recommended)"

**Question:** "ACCEPT-03 needs a structural test that a sealed package is never recorded as accepted without
your verbatim ruling in the record. What is 'the record', and what does it bind?"

| Option | Description |
|---|---|
| Checkpoint .md plus a closed JSON acceptance record (Recommended) | Agent recommendation. The checkpoint record (Phase 27/31 pattern) holds the verbatim rulings and is committed alone. A docs/demo1b/ JSON record, written only after that commit, binds the package sha256, the consumption record commit, the packet and replay-record digests and the ruling commit; its closed schema makes the verbatim option text and provenance required, and negative controls prove an 'accepted' record without them is refused. |
| Checkpoint .md only | The Phase 31 pattern unchanged: one markdown record, with record-shape tests proving no accepted state can be read from it while any ruling field is NOT YET RULED. No second artifact, but 'structurally' rests on text-shape tests. |
| JSON record only | The rulings are written straight into a schema-validated JSON record. Fully machine-checked, but departs from the checkpoint-record pattern every earlier gate used. |

**Selected, verbatim:** "Checkpoint .md plus a closed JSON acceptance record (Recommended)"

**Question:** "REQUIREMENTS.md says DEMO-1B is where the acceptance criterion \"is met or not\". Once the gate
is performed, which rulings let Phase 32 close?"

| Option | Description |
|---|---|
| Any recorded Meets or Does not meet (Recommended) | Agent recommendation. ACCEPT-03 is satisfied by your verbatim ruling on ACCEPTANCE being recorded, whichever way it goes. 'Does not meet' is recorded as not accepted and the phase closes; no rework, no second run. 'Not ruling now' or an unresolved Other on ACCEPTANCE keeps the phase open at the gate. |
| Only a ruling on all three items | The phase stays open until ACCOUNTED, TRACEABLE and ACCEPTANCE each carry Meets or Does not meet. A limb left 'Not ruling now' blocks the close. |
| 'Does not meet' holds the phase open | A 'Does not meet' stops the close and returns to you for what happens next (gap work without a run, or closing as not accepted), rather than closing automatically. |

**Selected, verbatim:** "Any recorded Meets or Does not meet (Recommended)"

**Question:** "Phases 30 and 31 ran unattended up to their blocking gate (D30-08, D31-06). How far should
Phase 32 run without stopping?" (asked in the same call as the area check below)

| Option | Description |
|---|---|
| Unattended to the gate (Recommended) | Agent recommendation. Research, planning, execution, review and fix rounds, the certifying replay and building the packet run without stopping. Stops: the blocking acceptance gate, any 'different' comparison row, and the usual ruling triggers (a forced assertion change, an off-limits file, an unlisted SEC-23-01 trip, a review loop producing new Criticals inside earlier fixes, an open threat row I cannot close). |
| Stop after planning | Research and planning run unattended; you review the plans before any execution starts. |
| Stop before the certifying replay | Unattended through the build, then a stop before the first replay reads the real package, then on to the gate. |

**Selected, verbatim:** "Unattended to the gate (Recommended)"

**Question:** "More questions about Acceptance gate shape, or is that area done? (No areas remain after it.)"

**Offered:** Area done; More questions.

**Selected, verbatim:** "Area done"

## Closing check

**Question:** "We've discussed Replay proof durability, Packet content boundary, Open run observations and
Acceptance gate shape (17 selections). Which gray areas remain unclear?"

**Offered:** I'm ready for context; Explore more gray areas.

**Selected, verbatim:** "I'm ready for context"

## Asked during planning (2026-10-02, /gsd-plan-phase 32, while research was running)

Put by the orchestrator's own AskUserQuestion in the main session after it measured, read-only, that the
prediction registers `predicted_refusal_position` and `predicted_refusing_check` per control and the sealed
package carries neither field. No option was marked as recommended.

**Question:** "The prediction registers a refusal position (4) and a refusing check
(demo1a_applicability_resolution.py:_entry_refusal) for each control, but the sealed package carries neither
field. D32-10 offered only 'equal' or 'different'. How should the packet treat these two predicted fields?"

| Option | Description |
|---|---|
| Third status: not carried by the package | Rows for these two fields are marked 'not carried by the package': neither equal nor different, never shown as a match, and not a D32-11 stop. The packet says plainly that the run cannot confirm or refute them. |
| Derive from source at the run's commit | The builder takes each control's actual refusal code from the package and finds, in the source at the package's recorded hayes_commit (016d0e73d8), which function and return position emit that code. That derived value is compared with the prediction and marked equal or different, labelled as derived, not recorded. |
| Both | The row carries 'not carried by the package' as its status, plus a separately labelled derived value from source at the run's commit. Only package-carried fields can ever be 'equal' or 'different'. |
| Treat as different, stop | A predicted field the run did not record is a divergence under D32-11: the phase stops and you rule how the packet presents it before the gate is prepared. |

**Selected, verbatim:** "Third status: not carried by the package"

Recorded in CONTEXT.md as D32-18.

## Asked during planning (2026-10-02, /gsd-plan-phase 32, after research returned)

Put by the orchestrator's own AskUserQuestion in the main session. Before asking, the orchestrator told the
developer what research found and what it had checked in source itself: `run_live_assessment` reads this
repository's HEAD at run time into `run_manifest.hayes_commit` (`demo1b_evidence_acquisition.py:999`); the
sealed package records `016d0e73d8...`; PACKAGE-03's allowlist is exactly `run_id`, `started_at_utc` and
`finished_at_utc`; nothing under `src/` or `schemas/` changed since the run; DEMO-1A compared under four
pointers and the v4.0 audit filed that as W2; and none of this had been run over the real package.

**Question:** "A replay at today's HEAD cannot reproduce package.json byte for byte without help: run_id,
the start and finish instants, and hayes_commit all differ. Which identity rule should the certifying replay
be recorded under? No option carries a preference."

| Option | Description |
|---|---|
| Strict, with disclosed injection | The replay test injects a clock returning the sealed start and finish instants and patches the HEAD read to return the sealed hayes_commit, then requires package.json byte-identical. The record names both injected inputs and says this proves the run is deterministic given them; it does not independently reproduce them. |
| PACKAGE-03's three pointers, plus hayes_commit | No injection. The replay runs with the real clock at today's HEAD and compares after stripping four pointers: PACKAGE-03's three plus /run_manifest/hayes_commit. This is the DEMO-1A rule the v4.0 audit logged as W2, and it adds a field to the allowlist; the record discloses that. |
| Both, reported separately | Two replays, each recorded with its own result and no agent judgement between them: one strict with disclosed injection, one uninjected under the four-pointer comparison. The packet shows both. |
| Inject the clock only | The sealed instants are injected, so PACKAGE-03's three pointers match exactly; hayes_commit is not injected and is the single stripped pointer, disclosed as outside PACKAGE-03's allowlist. |

**Selected, verbatim:** "Strict, with disclosed injection"

Recorded in CONTEXT.md as D32-19.

## Asked during planning (2026-10-02, /gsd-plan-phase 32, after the planner returned)

Put by the orchestrator's own AskUserQuestion in the main session, two questions in one call, while the
plan-checker was running. The planner had flagged that D32-18's question named only two fields. Before
asking, the orchestrator told the developer what it had measured in the package: no exit-code key; no
refusal-code field, with `EMS_NOT_APPLICABLE_RULE_ABSENT` among each control's condition codes (21 of 21);
no applicability field, with each control's unresolved-condition code `APPLICABILITY_UNRESOLVED` (21 of 21);
and the repository held as host, owner and name, which compose to the predicted URL. Options marked
"(Recommended)" were the orchestrator's recommendations, labelled "Agent recommendation".

**Question:** "The prediction registers run.exit_code (0), and the sealed package carries no exit code. How
should the packet mark that row?"

| Option | Description |
|---|---|
| Not carried by the package (Recommended) | Agent recommendation. Same treatment as D32-18: neither equal nor different, never shown as a match, not a D32-11 stop. The packet's comparison rests on the package alone. |
| Compare with your recorded run output | The row is compared with the exit_code: 0 line you printed on 2026-10-01, as committed verbatim in the Phase 31 ledger, and the row names that source as outside the package. |
| Compare with the certifying replay | The row is compared with the exit code the certifying replay returns, labelled as replay-derived, not as the original run's. |

**Selected, verbatim:** "Not carried by the package (Recommended)"

Recorded in CONTEXT.md as D32-20.

**Question:** "Three predicted fields have no same-named field in the package but can be compared through a
mapping: refusal code (membership in the control's condition codes), applicability (the control's
unresolved-condition code), and target repository (URL composed from host, owner and name). May such a row
be marked 'equal'?"

| Option | Description |
|---|---|
| Equal, each naming its rule (Recommended) | Agent recommendation. All three may be 'equal' or 'different', and every row states its rule and the exact package source it read, so the reader sees a membership or composition match is not an identical-field match. |
| Refusal code not carried; other two by rule | Applicability and repository are compared by their named rule. The refusal code is marked 'not carried by the package', because membership in the condition codes does not show which code was the refusing one. |
| All three not carried | Only a field of the same name and shape can be 'equal' or 'different'. All three rows are marked 'not carried by the package'. |

**Selected, verbatim:** "Equal, each naming its rule (Recommended)"

Recorded in CONTEXT.md as D32-21.

## Claude's Discretion

- Exact module, schema, record and file names; the pinned skip-reason string; JSON shapes beyond what the
  selections name.
- Who launches the certifying replay and where the replayed run writes, outside `evidence/`.
- How the review packet presents the material for each limb, with no option preference and no agent
  conclusion.
- The counted exception list for the vocabulary sweep.

## Deferred Ideas

None.
