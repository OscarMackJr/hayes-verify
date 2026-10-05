# Phase 34 code review — orchestrator disposition

Review: `34-REVIEW.md` (gsd-code-reviewer, standard depth, scoped explicitly with `--files` to the 18
Phase 34 source and test files). Result: 0 Critical, 7 Warning (CR34-01..07), 6 Info (CR34-08..13).

Standing ruling (2026-09-17): Criticals are gap-closed before the phase closes; Warnings and Info may be
carried as disclosed debt. No Critical was raised. The developer ruled in session on 2026-10-05, after
the findings were presented: "ok, carry them as debt and finish". Fixing in Phase 34 was also
outside 34-01 § S4 (no later plan edits an earlier plan's file) and the shard-run freeze (template
rule 15). Each Warning was checked against the evidence this phase actually produced before it was
carried.

| Finding | Orchestrator check | Bearing on Phase 34's evidence | Disposition |
|---------|--------------------|--------------------------------|-------------|
| CR34-01 `derive` lets an UNSUPPORTED_REASON row with an empty `code` fall through to fixture-evaluable | read the committed design record: the four UNSUPPORTED rows carry `OWNER_ISSUED_RECORD_ONLY` ×2, `SHAPE_UNKNOWN`, `EMS_ISSUED_RECORD_ONLY`, all non-empty | none: no empty code exists; the orchestrator's pre-registered `derive` output (before 34-08) shows those four rows blocked by their own codes | carried |
| CR34-02 a malformed ruled body is downgraded to unruled, not refused | the ruled record parses to the seven selections the developer gave (`ruled_selection` at the write, and 34-07's ruling map, both equal to the AskUserQuestion results) | none for the committed record: no selection was lost | carried |
| CR34-03 the agent-conclusion scan skips non-header item lines and trailing text | read the record at R in full: outside the skeleton it holds only the orchestrator-written question, options and ruling lines | none: no agent prose in an item section or after the last ruling | carried |
| CR34-04 ruling-commit and record digests are read from the record under test | reproduced each independently from git: checkpoint at R `864d4a2b…` = `sha256_at_ruling_commit`; design record `275c8f5c…`; packet at K `bde84c1d…`; ruling record `b18c3250…` = the counts record's citation; both records cite R `01bd6f1720…` | none: every cited digest and commit matches an independent recomputation | carried |
| CR34-05 "no network-capable import" is enforced only for the derivation module and `demo3_w1_builder.py` | not run (read) | partial: the claim is sourced to REQUIREMENTS.md design decisions; builders are test helpers run offline under `tests.aa4_suite_netblock` | carried; Phase 35 adds a sweep over every `demo3_*` module |
| CR34-06 builders stamp `FROZEN_DESIGN_RECORD_SHA256` without hashing the loaded file | the record's sha256 on disk equals the stamped value `275c8f5c…` | none at HEAD | carried |
| CR34-07 no independent oracle for derived counts (`derive` vs `derive`) | the orchestrator called `derive` itself before 34-08 ran and pre-registered every field; 34-08's built record matched field by field | partly mitigated by the pre-registration; no committed permissive-ruling oracle | carried |
| CR34-08..13 (Info) tautological asserts, fitted schemas, `subprocess` git in the gate test, in-place writers, edge cases, style | — | none observed | carried |

**Carried debt for Phase 35/36:** refuse an empty or malformed UNSUPPORTED `code` in `derive`
(CR34-01); make malformed ruled bodies, quoted notes and duplicate headings refusals (CR34-02);
constrain non-header checkpoint lines to the skeleton (CR34-03); pin the ruling commit and record
digests as literals in the binding tests (CR34-04); sweep every `demo3_*` module for network-capable
imports, transitively (CR34-05); hash the loaded design record in the builders (CR34-06); commit a
permissive-ruling count oracle (CR34-07).

**Also carried (developer ruling 2026-10-05, "Record and continue (Recommended)"):** the
`test_demo0_terminal_determinism.py` 180 s `_SUMMARY_BUILD_TIMEOUT` has about 3% headroom per build
when the file runs alone, and two builds timed out under 34-08's full DEMO-0 run.
