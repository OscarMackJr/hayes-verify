# Phase 63 -- code review rulings (63-REVIEW.md, CR63-)

Written and committed alone by the orchestrator. Each question was put to the developer on 2026-11-23 through the
orchestrator's own AskUserQuestion, in the main session. Questions and selections are copied verbatim. The
orchestrator reproduced CR63-WR-01 and WR-02 before asking: all six plants returned `[]` from every builder gate, and
the unmodified builder stayed clean. A ruling covers only the items its question named.

## RV1 -- CR63-WR-01 + CR63-WR-02

**Question as asked:** "CR63-WR-01 + WR-02 (reproduced by me): the new builder gate `_construct_problems` (D63-04, 'Fix WR in 63') still lets a writer-only capability reach shared state. Routes: a module-level list or dict (append, subscript store, setdefault), a mutable class attribute, passing `tmp.write_bytes` as an argument, or rebinding `self` so the `self.problems` exemption matches a class store. All 6 plants pass every builder gate. This is the 4th round of the same leak class (memory: denylists keep leaking). How should it be handled?"

**Options offered, in order:**

- `Gap-close in Ph 63 (Recommended)` -- "Plan a Phase 63 gap plan, test file only. Writer-only callables (write_bytes, replace, with_name, load_inputs, build_records_bytes) are refused unless they are the direct target of a call. The self exemption is dropped or pinned to the method's first parameter. Each of the 6 plants is a load-bearing case. Then re-review."
- `Carry to Phase 64` -- "Record WR-01/02 as carried debt and close Phase 63 with D63-04 only partly met. Phase 64 decides."
- `Accept as residual` -- "Accept the remaining leak class as a known limit of AST gating; no further fix rounds."

**Option selected (verbatim):** "Gap-close in Ph 63 (Recommended)"

**Free-text notes (verbatim):** none

## RV2 -- CR63-WR-03

**Question as asked:** "CR63-WR-03: the WSPLIT-01 test `test_each_pin_is_checked_in_its_own_place` (tests/test_run_service_entry_sources.py:408-454), named by the split record docs/ems_v2/ems_v2_pin_split_record.md, says the profile pin is checked only by `_ems_pin_matches`. In fact the stage-1 check `_ems_authority_path_ok` (run_service_request.py:184-186) also refuses the v2 path, and runs first. Nothing fails open; the stated property is false. How should it be handled?"

**Options offered, in order:**

- `Fix test + record wording (Recommended)` -- "In the gap plan, correct the test's claim and the record's wording to name both checks (stage 1 path, stage 2 pin), and assert both in the test. This changes the ruled record's wording, so this answer is the ruling for that change."
- `Carry to Phase 64` -- "Leave the test and record as they are; carry WR-03 as debt."
- `Accept as is` -- "Accept: the pin is checked twice and nothing fails open."

**Option selected (verbatim):** "Fix test + record wording (Recommended)"

**Free-text notes (verbatim):** none

## RV3 -- CR63-IN-01..04

**Question as asked:** "CR63-IN-01..04 (info): two stale 'the request's EMS triple' docstrings in run_service_entry.py (:26, :571); a pin test still named 'confirmed_triple' that now asserts 2.0.3, plus one duplicate test; `_citation_source_problems` misses from-import reads; two gate branches that can only fire together with another refusal. How should the info items be handled?"

**Options offered, in order:**

- `Carry to Phase 64 (Recommended)` -- "Record all four as carried info debt, as Phase 62's info items were. No Phase 63 edit."
- `Fix IN-01 docstrings too` -- "Add the two docstring corrections in run_service_entry.py (seam file, not byte-pinned) to the gap plan; carry IN-02..04."

**Option selected (verbatim):** "Carry to Phase 64 (Recommended)"

**Free-text notes (verbatim):** none

## RV4 -- N1, nested-def closure route (found by the 63-07 planner, reproduced by the orchestrator)

**Question as asked:** "N1 (found by the gap planner, reproduced by me): a 7th leak route passes every builder gate, including the new capability gate in plan 63-07. Inside `write_staged`, `def record(): tmp.write_bytes(b'')` is passed out (`canonical_bytes(record)`) and called outside, so no writer-only callable is ever named as a value. Your RV1 ruling named only the 6 plants, so it does not cover this. Measured candidate rule: refuse any nested FunctionDef/ClassDef (allowed only at module top level, plus `__init__` directly inside `RunRecordsRefusal`). The builder stays [] and the closure plant is refused. How should N1 be handled?"

**Options offered, in order:**

- `Add nested-def rule to 63-07 (Recommended)` -- "Revise 63-07 before dispatch: add the measured nested-def refusal, the closure plant as a named load-bearing case (node count moves), and re-run the plan-checker. This is a structural (allowlist-shaped) rule, not another denylist name."
- `Carry to Phase 64` -- "Leave 63-07 as planned; record N1 as an accepted known route (T-63-52 accept) carried to Phase 64."
- `Stop and rethink` -- "Pause the gap round: four rounds of AST gating have leaked, so reconsider the approach (e.g. a runtime capability check) before more gates."

**Option selected (verbatim):** "Add nested-def rule to 63-07 (Recommended)"

**Free-text notes (verbatim):** none

## RV5 -- N2, module-level or class-body containers

**Question as asked:** "N2 (reviewer's defence-in-depth suggestion, not ruled): also refuse module-level or class-body List/Dict containers in the builder, so a mutable shared container can't exist at all. The 63-07 capability gate already refuses the 6 plants without it. Include it?"

**Options offered, in order:**

- `Carry, not planned (Recommended)` -- "Leave it out of 63-07 and list it as carried debt; the capability gate covers the measured plants."
- `Add to 63-07` -- "Add the container refusal to the same revision (measure the builder stays clean first)."

**Option selected (verbatim):** "Carry, not planned (Recommended)"

**Free-text notes (verbatim):** none

## RV6 -- CR63R2-WR-01 + CR63R2-WR-02 (round-2 review 63-REVIEW-R2.md, afcfc4e78d; both reproduced by the orchestrator)

**Question as asked:** "Round-2 review (63-REVIEW-R2.md, committed afcfc4e78d) found two gaps that slip past every gate in the tests that check the builder's code, and I reproduced both. CR63R2-WR-01: `import json as self` inside RunRecordsRefusal.__init__ rebinds `self`, and a second `self.problems = …` is then also accepted. CR63R2-WR-02: an `__init__(inst, /, self, …)` signature makes the gate accept a store onto a plain argument rather than onto the exception object. Neither can let a write-only method such as `write_bytes` escape, because the writer-only-callable check still catches that. But the 63-07 SUMMARY and threat row T-63-50 claim CR63-WR-02 is closed, and that claim is false. How should these be handled?"

**Options offered, in order:**

- `Gap-close in Ph 63 (Recommended)` -- "Plan 63-08, which edits test files only and adds nothing else: reject any import below module level, take the instance parameter from positional-only and regular parameters, and reject an __init__ with other parameter shapes. Each change gets its own plant and its own check that the test fails when the rule is disarmed. Then a round-3 re-review."
- `Carry to Phase 64` -- "Record WR-01/02 as carried debt and correct the 63-07 SUMMARY / T-63-50 wording to 'partly closed'; proceed to the verifier."

**Option selected (verbatim):** "Gap-close in Ph 63 (Recommended)"

**Free-text notes (verbatim):** none

## RV7 -- CR63R2-IN-01, rebind-only plant

**Question as asked:** "CR63R2-IN-01: none of the eight test inputs that plant a leak (plants) is refused by the self-rebind rule alone, so that rule's test proves it reports, not that it closes a route. I measured that a plant which only rebinds `self` is refused by that rule and nothing else. Should it be added?"

**Options offered, in order:**

- `Add plant with WR fix (Recommended)` -- "If WR-01/02 are gap-closed, the same plan adds the rebind-only plant. If they are carried, carry this with them."
- `Carry to Phase 64` -- "Record as info debt, no plant added now."

**Option selected (verbatim):** "Add plant with WR fix (Recommended)"

**Free-text notes (verbatim):** none

## RV8 -- CR63R2-IN-02 + CR63R2-IN-03

**Question as asked:** "CR63R2-IN-02: the record names one of stage 1's five profile-pin checks, and the new required lines are hard-coded text, not built from the code's constants. CR63R2-IN-03: the test never calls evaluate_request, so it does not pin that stage 1 runs before stage 2. Changing the record's wording would need your ruling. What should happen to these two?"

**Options offered, in order:**

- `Carry to Phase 64 (Recommended)` -- "Both listed as carried info debt alongside CR63-IN-01..04; record and test left as they are now."
- `Fix in the gap plan` -- "Reword the record line and add an evaluate_request order assertion in the same gap plan (needs the record wording drafted for your ruling)."

**Option selected (verbatim):** "Carry to Phase 64 (Recommended)"

**Free-text notes (verbatim):** none

## RV9 -- N-route U1, unbound `__init__` call with a foreign first argument (found by the 63-08 planner, reproduced by the orchestrator)

**Question as asked:** "N-route U1 was found by the 63-08 planner, and I reproduced it against its candidate gate. If `super().__init__(...)` is removed from RunRecordsRefusal.__init__ and `RunRecordsRefusal.__init__(json, ['p'])` is called elsewhere in the builder, the one allowed `.problems` store lands on the `json` module. Every gate gives [] on this, including the new shape gate. The builder as committed is safe, because `super()` runs first and raises TypeError. The planner's candidate rule: refuse every Attribute inside __init__ except a zero-argument `super()` call and the pinned store; the builder stays clean. This is the 6th route in this leak class. How should U1 be handled?"

**Options offered, in order:**

- `Add rule to 63-08 (Recommended)` -- "Revise 63-08 before the checker: add the measured rule as a 4th shape sub-rule with the U1 plant as its sole-refusal case, plus its own disarm leg; node count moves. Structural, allowlist-shaped."
- `Carry to Phase 64` -- "Plan 63-08 as written; record U1 as an accepted known route (accept row, harmless while super() is first) carried to Phase 64."
- `Stop and rethink` -- "Pause the gap round. After six leak routes, replace this AST gating with a different approach, for example a runtime check or a much smaller allowlist of what __init__ may contain, before planning more gates."

**Option selected (verbatim):** "Add rule to 63-08 (Recommended)"

**Free-text notes (verbatim):** none

## RV10 -- reading of RV6 "other parameter shapes" (the 63-08 planner's flagged agent pick)

**Question as asked:** "The planner's agent pick, which it flagged as the one most worth putting to you: RV6 says 'take the instance parameter from positional-only and regular parameters, and reject an __init__ with other parameter shapes.' The planner reads 'other shapes' as *args, keyword-only, **kwargs or no positional parameter, and admits positional-only, so the instance-pin rule has a plant only it refuses. The stricter reading also rejects any positional-only parameter, so the posonly plant is refused by two rules and instance-pin is never the only one. Both fail closed. Which reading?"

**Options offered, in order:**

- `Planner's reading (Recommended)` -- "Positional-only admitted; the first of posonly+args is the instance; vararg/kwonly/kwarg/no-positional refused. Every rule has a plant only it refuses."
- `Stricter reading` -- "Also refuse any positional-only parameter (init-signature), so the posonly plant gives {init-signature, instance-pin}; instance-pin has no sole plant."

**Option selected (verbatim):** "Planner's reading (Recommended)"

**Free-text notes (verbatim):** none

## RV11 -- the rule that realises RV9 (init-body)

**Question as asked:** "RV9 adopted 'Add rule to 63-08', but my question described the U1 rule as 'refuse every Attribute inside __init__ except a zero-argument super() call and the pinned store'. Measured, that exact wording misses U1 when the super() line is simply deleted, and it fires on the builder's own `\"; \".join`. The planner instead uses an init-body rule: __init__'s first statement must be a `super().__init__(...)` call with a zero-argument super(). I reproduced it: it refuses both U1 variants and an aliased `found = RunRecordsRefusal.__init__; found(json, ['p'])`, the builder stays [], and no existing plant's set changes. Purity goes 58 to 87 tests, with 0 deleted lines. Adopt the init-body rule as the rule that realises RV9?"

**Options offered, in order:**

- `Adopt init-body rule (Recommended)` -- "Checks __init__'s first statement where it is defined, whatever the call spelling. Measured: refuses both U1 variants and the alias form; builder clean."
- `Use planner's rule (B) instead` -- "Refuse every `__init__` Attribute anywhere whose value is not a zero-argument super() call. Also refuses both U1 variants and leaves the builder clean, but it keys on how the call is spelled; the alias form was not measured under it."

**Option selected (verbatim):** "Adopt init-body rule (Recommended)"

**Free-text notes (verbatim):** none

## RV12 -- N-route U2, shadowing `super` (found by the 63-08 plan-checker, reproduced by the orchestrator)

**Question as asked:** "N-route U2 was found by the 63-08 plan-checker and reproduced by me. The init-body rule assumes `super` is the builtin. A top-level `def super() -> object: return json`, or `from pathlib import Path as super`, plus an unbound `RunRecordsRefusal.__init__(json, ['p'])` call, passes every gate, init-body included. On a toy class the store lands on the foreign module. RV9/RV11 named U1 and init-body, not this. The checker's measured candidate: refuse any binding of the name `super` anywhere in the builder (def/class named super, Store/Del Name, import alias, argument). The builder and all 17 plants stay [], and both probes are refused. This is the 7th route in this leak class. How should U2 be handled?"

**Options offered, in order:**

- `Add rule to 63-08 (Recommended)` -- "A 5th shape sub-rule 'super-binding' with both U2 plants as its sole cases and its own disarm leg; node count moves again. Allowlist-shaped: the name super may only be read."
- `Accept, carry to Phase 64` -- "Plan 63-08 without it; T-63-74 is reworded to 'while super is the builtin', and an accept row is carried."
- `Stop and rethink` -- "Pause the gap round. Seven routes in a row suggest the AST denylist/allowlist approach won't converge; decide on a different enforcement design (e.g. a runtime test that the records file can only be written by write_staged) before more gates."

**Option selected (verbatim):** "Add rule to 63-08 (Recommended)"

**Free-text notes (verbatim):** none

## RV13 -- ROUND4_SOLE and the capability sole-route test (63-08 plan-checker warning)

**Question as asked:** "The checker's warning: 63-08 adds ROUND4_SOLE and `test_each_capability_rule_alone_closes_a_route` (4 test nodes, one per capability rule, proving each has a plant only it refuses). The plan files these under RV7, but RV7's question named only the rebind-only plant. Keep the sole-route test?"

**Options offered, in order:**

- `Keep it (Recommended)` -- "It is the check that RV7's purpose (IN-01, the self-rebind leg was vacuous) cannot silently regress; recorded under this ruling, not RV7."
- `Drop it` -- "Keep only the rebind-only plant and its disarm cells; node count drops by 4."

**Option selected (verbatim):** "Keep it (Recommended)"

**Free-text notes (verbatim):** none

## RV14 -- Stop and rethink (supersedes RV12's direction and the pending 63-08)

**Context:** after RV12/RV13 were recorded, the orchestrator reported that 63-08 was being revised to add the
super-binding rule, and noted: "This is the seventh route in a row. You chose to keep adding rules, and I've followed
that. The \"Stop and rethink\" option, a runtime check that only `write_staged` can write the records file, is still
open whenever you want it."

**Developer message (verbatim, typed directly, not an AskUserQuestion selection):** "\"Stop and rethink\""

**Recorded effect:** the 63-08 planner was stopped mid-revision; 63-08-PLAN.md is left uncommitted and is not
executed. The developer's earlier "run /gsd-execute-phase 63 --gaps-only unattended when ready" does not fire. RV6,
RV7, RV9..RV13 stay recorded as asked and answered, but no plan realising them is committed. CR63R2-WR-01/02 and
U1/U2 remain open until the developer rules on the replacement design.

## RV15 -- replacement design after RV14

**Question as asked:** "Replacement design for the builder purity gate after RV14's 'Stop and rethink'. All seven leak routes (CR63-WR-01/02, the nested-def route, CR63R2-WR-01/02, U1, U2) need an edit to src/hayes_verify/ems_v2_run_records.py; the committed builder is clean under every gate. Which design should replace the open-ended gate rounds?"

**Options offered, in order:**

- `Pin the builder (Recommended)` -- "One test, test-file only: pin a digest of the builder's parsed code (sha256 of ast.dump, so comments and whitespace don't trip it). Any edit fails until you rule a re-pin, with the existing gates re-run as a review aid. Closes all seven routes at once, because each needs an edit. This is the repo's existing byte-pin pattern; 63-07's gates stay as committed."
- `Split writer out (src change)` -- "Move write_staged into its own small module so the builder has no I/O at all. This needs a src edit that Phase 63 forbids (dispatch rule), so it would be a Phase 64 item or a dispatch-rule change. It still needs a pin or gate to stop I/O being added back."
- `Runtime capability test` -- "Run the builder against a filesystem patched to refuse every write, and allow write_staged only to the target. This proves behaviour on the paths the test runs, but misses latent routes; all seven are latent, so it is weak against this class."
- `Accept and carry` -- "Keep 63-07 as shipped. Record WR-01/02, U1 and U2 as accepted known routes (each needs a builder edit) and correct the false 'WR-02 closed' claim in a new record. Carry to Phase 64 with no new test."

**Option selected (verbatim):** "Pin the builder (Recommended)"

**Free-text notes (verbatim):** none

## RV16 -- T-63-89, re-pin without a ruling; the ruled pin value (63-08 plan-checker blocker)

**Question as asked:** "Plan-checker blocker on 63-08, threat row T-63-89 ('the builder re-pinned without a ruling'). The planner made it 'accept' citing RV15, but RV15's question named the re-pin control, not acceptance that nothing executable stops an unruled re-pin. An executable check is possible: the pin test also asserts that the pinned digest ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e appears in the committed 63-REVIEW-RULINGS.md. This question, recorded verbatim, would put the digest there. Any future re-pin would then need a new committed ruling carrying the new digest. It raises the bar; it is not proof of a human ruling. How should T-63-89 be handled?"

**Options offered, in order:**

- `Mitigate via ruling record (Recommended)` -- "Add the assertion to the pin test, and T-63-89 becomes 'mitigate' naming it. This ruling, recorded verbatim, carries the digest ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e as the ruled pin value. Test-file only; one assertion; the numstat moves slightly."
- `Accept, attribution corrected` -- "Keep T-63-89 as 'accept', citing this ruling rather than RV15, with the overstated rationale corrected (an executable check is possible; the STOP rule covers Phase 63 only)."

**Option selected (verbatim):** "Mitigate via ruling record (Recommended)"

**Free-text notes (verbatim):** none

**Ruled pin value:** `ca9abfc83bc50bd3efea4c34daba43deacecc314f10d7c1ba54bc3ccc033dc9e` (sha256 of `ast.dump(ast.parse(src), annotate_fields=True, include_attributes=False)` of `src/hayes_verify/ems_v2_run_records.py`, Python 3.12.10, byte sha256 `bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3`).

## RV17 -- CR63R3-CR-01, coding-declaration smuggle past the ast pin (round-3 review 63-REVIEW-R3.md, 88acd4e6ee; reproduced by the orchestrator)

**Question as asked:** "CR63R3-CR-01 (critical, reproduced by me): the RV15 pin hashes the builder decoded as UTF-8, but Python honours a coding declaration. With `# coding: raw_unicode_escape` on line 1, code hidden in a comment via `\\u000a` runs at runtime (STAMP became 'SMUGGLED'), and the pinned digest and every gate are unchanged. Five of the seven routes can be hidden this way. Every normalisation the pin allows has turned out to be a hole. How should it be fixed?"

**Options offered, in order:**

- `Add a byte pin (Recommended)` -- "Plan 63-09 adds an assertion that the builder's raw-byte sha256 is bedd48b5…ce9d3, alongside the AST pin. There is no normalisation left to exploit, but any edit, including a comment or whitespace, then needs a re-pin ruling. The ruled byte value is recorded in this ruling, so an RV16-style record check can cover it."
- `Parse as the interpreter does` -- "Reviewer's fix: hash ast.parse(raw bytes), which honours the coding line, and assert the source encoding is utf-8. The committed file keeps ca9abfc8 and comments stay free, but it is one more normalisation rule to trust."
- `Carry to Phase 64` -- "Record CR-01 as open critical debt and correct the 63-08 SUMMARY; Phase 63 closes with a known pin bypass."

**Option selected (verbatim):** "Add a byte pin (Recommended)"

**Free-text notes (verbatim):** none

**Ruled builder byte sha256:** `bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3` (raw bytes of `src/hayes_verify/ems_v2_run_records.py`, 8393 B, 0 CR, at HEAD 88acd4e6ee).

## RV18 -- CR63R3-WR-01 + CR63R3-WR-02, runtime-environment routes (.pyc, import-time rebinding)

**Question as asked:** "CR63R3-WR-01/WR-02: two routes outside the plans' threat model, which only covers edits to the builder file. A planted .pyc in the git-ignored __pycache__ runs instead of the pinned source. And another module, a .pth file or sitecustomize can rebind the builder's attributes at import; string concatenation slips past the not-wired walk. No test covers either. What should happen to them?"

**Options offered, in order:**

- `Carry to Phase 64 (Recommended)` -- "These are runtime-environment threats, a different class from builder edits. Record them as carried debt with threat rows ('accept', citing this ruling) in 63-09, so the gap is registered and not silent."
- `Close in 63-09 too` -- "Add tests in the same plan (for example, assert no __pycache__ entry for the builder or that sys.flags rule out stale pycs, and an import-graph check). These would be new designs, measured and planned before being built."

**Option selected (verbatim):** "Carry to Phase 64 (Recommended)"

**Free-text notes (verbatim):** none

## RV19 -- CR63R3-WR-03, CR63R3-WR-04, CR63R3-IN-01..03, records and wording

**Question as asked:** "Record and wording findings. CR63R3-WR-03: the RV16 check reads the working-tree rulings file, not the committed one, though the docstring, T-63-89 and the SUMMARY say 'committed'. CR63R3-WR-04: the 63-08 SUMMARY claims CR63-WR-02 'is now closed' and that the routes are pinned, which CR-01 disproves. IN-01..03 are minor. How should these be handled?"

**Options offered, in order:**

- `Fix with CR-01 in 63-09 (Recommended)` -- "63-09 makes the RV16 read match its wording (read the committed record via git, or reword to 'working tree', measured first). It also records the correction of the 63-08 SUMMARY claims in its own SUMMARY (closed records stay unedited). IN-01..03 are carried."
- `Carry all to Phase 64` -- "List WR-03, WR-04 and IN-01..03 as carried debt; no wording changes in Phase 63."

**Option selected (verbatim):** "Fix with CR-01 in 63-09 (Recommended)"

**Free-text notes (verbatim):** none

## RV20 -- CR63R4-WR-01 + CR63R4-WR-02, the HEAD record read (round-4 review 63-REVIEW-R4.md, cc5d884526; WR-01 reproduced by the orchestrator)

**Question as asked:** "Round-4 review (63-REVIEW-R4.md, committed cc5d884526): the byte pin held against every new route probed (zip, junction, case alias, .pth/dir shadows). Two warnings concern the RV19 'committed record' read. CR63R4-WR-01 (reproduced by me): `git cat-file blob HEAD:<record>` obeys the GIT_DIR env var and follows replace refs, so a record never committed here can satisfy both ruled-line checks. A `git replace` inside this repo would not show in git status or the snapshots; this repo has 0 replace refs today. CR63R4-WR-02: the in-test git leg's fake ignores its arguments, so it doesn't prove the read is at HEAD. The measured fix is to add `--no-replace-objects` and `--git-dir=<repo>/.git` to the argv, and have the fake assert the argv. How should these be handled?"

**Options offered, in order:**

- `Fix in 63-10 (Recommended)` -- "A small test-only plan: harden the argv (measured to resist both routes), make the git leg assert the argv, and record the correction of the 63-09 SUMMARY's 'reads committed bytes' claim. Then a round-5 review of that small diff."
- `Carry to Phase 64` -- "Same class as RV18 (control of the test's environment or git objects). Record WR-01/02 as carried, with the correction, and go to the verifier and close Phase 63 now."

**Option selected (verbatim):** "Fix in 63-10 (Recommended)"

**Free-text notes (verbatim):** none

## RV21 -- CR63R4-IN-01 + CR63R4-IN-02

**Question as asked:** "CR63R4-IN-01: the restore of `_mod_text` isn't asserted, though MonkeyPatch guarantees it. CR63R4-IN-02: the `_mod_bytes` docstring says 'as the interpreter reads them' (the .pyc route is RV18's), and the `_rulings_text` docstring doesn't say 'at HEAD'. What should happen to them?"

**Options offered, in order:**

- `Fold into 63-10 if it runs (Recommended)` -- "Fix both in 63-10 if WR-01/02 are fixed there; otherwise carry them to Phase 64."
- `Carry to Phase 64` -- "Carried info debt either way."

**Option selected (verbatim):** "Fold into 63-10 if it runs (Recommended)"

**Free-text notes (verbatim):** none

## RV22 -- N-route N1, PATH-resolved git (found by the 63-10 planner)

**Question as asked:** "N-route N1 (found by the 63-10 planner): the hardened read runs whichever `git` comes first on PATH, so a binary named git placed earlier on PATH would decide the record bytes. Pinning an absolute git path would just move the trust to that path, since it depends on the environment too. This is the same class as RV18 (control of the test's runtime environment: .pyc, import-time rebinding). The planner wrote it as an unruled 'accept' row (T-63-138). How should it be handled?"

**Options offered, in order:**

- `Carry with RV18 (Recommended)` -- "T-63-138 stays 'accept', citing this ruling as RV18's class; listed as carried to Phase 64 alongside the .pyc and rebinding routes."
- `Fix in 63-10` -- "Revise 63-10 to resolve git once and assert it is the expected executable (for example via shutil.which plus a pinned path or version check). This needs design and measurement, and the checker runs again."

**Option selected (verbatim):** "Carry with RV18 (Recommended)"

**Free-text notes (verbatim):** none

## RV23 -- 63-10 accept rows T-63-139 and T-63-140

**Question as asked:** "Two more 63-10 'accept' rows are agent picks, not rulings. T-63-139: other git environment variables (GIT_WORK_TREE, GIT_INDEX_FILE, GIT_NAMESPACE, GIT_REPLACE_REF_BASE, alternates, GIT_COMMON_DIR, GIT_OBJECT_DIRECTORY, GIT_CONFIG_PARAMETERS) were measured to have no effect on the hardened read, or to make it fail closed. T-63-140: git missing, no .git, or the record absent at HEAD makes the read raise, which fails closed (the T-63-106 class). Accept both?"

**Options offered, in order:**

- `Accept both (Recommended)` -- "Both rows cite this ruling; the measurement for T-63-139 is evidence in the plan's scratch file."
- `Ask me per row` -- "I'll put each row to you separately with its measurement."

**Option selected (verbatim):** "Accept both (Recommended)"

**Free-text notes (verbatim):** none

## RV24 -- CR63R5-WR-01 + CR63R5-WR-02, and the correction of RV23's premise (round-5 review 63-REVIEW-R5.md, 9caa05aa5a; WR-01 reproduced by the orchestrator)

**Question as asked:** "Correction first: I told you for RV23 that GIT_COMMON_DIR and GIT_OBJECT_DIRECTORY 'fail closed'. That was wrong. Round 5 (CR63R5-WR-01, reproduced by me) shows either variable, pointed at a scratch object store, makes the hardened read silently return a different record (ruled-line counts 1 1 to 0 0, no error); the planner's test only failed because its store was incomplete. CR63R5-WR-02: overwriting the record's loose object inside .git/objects does the same, with no ref, no commit and no porcelain change. Only git fsck sees it. Both need control of the test's environment or of .git itself, the class you carried in RV18 and RV22. How should they be handled?"

**Options offered, in order:**

- `Carry both with RV18 (Recommended)` -- "No more code in Phase 63. RV23 is corrected for T-63-139 (those two variables do redirect; carried, not 'fail closed'). WR-01/02 are carried to Phase 64 with RV18/RV22, and the false claims (the SUMMARY's 'env scrubbing unneeded', the docstring 'of this repository') are recorded as corrections. Then verifier and close."
- `Fix WR-01 in 63-11, carry WR-02` -- "A small plan runs git with every GIT_* variable removed (measured to return the real record under both routes) and asserts the env keyword, plus a round-6 review. WR-02 (object-store tampering) is carried with RV18."
- `Fix both in 63-11` -- "As above, plus the test verifies the object hash chain from the HEAD commit down to the record blob. This is a larger design that needs measurement, a review round, and possibly more routes."

**Option selected (verbatim):** "Carry both with RV18 (Recommended)"

**Free-text notes (verbatim):** none

**Recorded corrections (agent-written, under RV24):**

- RV23's question stated that GIT_COMMON_DIR and GIT_OBJECT_DIRECTORY make the hardened read fail closed. That was false: pointed at a complete scratch object store, either variable makes the read return a different record without error (63-REVIEW-R5.md § CR63R5-WR-01, reproduced by the orchestrator). Under RV24, row T-63-139's accept stands only as carried with the RV18 class, not on a fail-closed premise.
- 63-10-SUMMARY.md's "No env scrubbing: measured unneeded" and the `_rulings_text` docstring and comment phrase "of this repository" / "neither a foreign repository" overstate the read: the read returns this repository's committed record only while the test's environment and `.git` object store are not controlled by an adversary (RV18/RV22/RV24 class). The closed records and the test file are not edited in Phase 63; the wording fix is carried to Phase 64.

## RV25 -- CR63R5-IN-01

**Question as asked:** "CR63R5-IN-01: the test's expected argv is built from the same REPO_ROOT as the reader, so a wrong REPO_ROOT couldn't be caught (no such defect today). Suggested fix: also compare `git rev-parse --absolute-git-dir` with (REPO_ROOT/.git).resolve(). What should happen to it?"

**Options offered, in order:**

- `Carry to Phase 64 (Recommended)` -- "Info debt. It would go into 63-11 only if a 63-11 runs."
- `Fold into 63-11 if it runs` -- "Add the check to the plan if WR-01 is fixed in Phase 63; otherwise carry it."

**Option selected (verbatim):** "Carry to Phase 64 (Recommended)"

**Free-text notes (verbatim):** none
