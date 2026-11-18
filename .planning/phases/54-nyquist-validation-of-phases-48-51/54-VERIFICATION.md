---
phase: 54-nyquist-validation-of-phases-48-51
verified: 2026-11-18T00:00:00Z
status: passed
score: 7/7 must-haves verified (SC1-SC4, D54-05, 54-08 gap closure, scope)
overrides_applied: 0
---

# Phase 54: Nyquist Validation of Phases 48-51 -- Verification Report

**Phase goal:** After the Phase 53 code has landed, each of `48-VALIDATION.md` to `51-VALIDATION.md` is
brought to Nyquist compliance or its remaining gaps are put to the developer as residuals, and Phase 47
is recorded N/A as records-only (Q14). Residuals are ruled at a developer checkpoint that is never
auto-approvable and never satisfied by agent-authored text.
**Verified:** 2026-11-18, independently, by gsd-verifier. Pins: P0 `16d6df9c5de7176231a848b639c36ba9ccc0facc`,
C8 `2196f98b9de9d8d6c6acb8fb5a133b1cd17805f4`, HEAD `9538a8f748`.
**Status:** passed
**Re-verification:** No. This is the initial verification; there was no earlier 54-VERIFICATION.md.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence (re-measured by the verifier) |
|---|-------|--------|----------------------------------------|
| 1 | SC1: each of 48-51 reads `nyquist_compliant: true` and `wave_0_complete: true`, or records each gap as a developer-ruled residual citing the ruling, written after Phase 53's last code commit. Any test added is in `tests/suite_shards.json` | VERIFIED | All four files read `nyquist_compliant: true` / `wave_0_complete: true` at HEAD. There are 49 Per-Task rows (8+16+8+17). Each status cell reads `✅ green` (42) or `residual, ruled (54-CHECKPOINT-NYQ.md NYQ nn:L)` (7), and none reads pending or anything else. The set of residual cells is exactly {48:46, 48:49, 49:51, 49:56, 49:62, 50:48, 51:61}. Every one of them is "Accept as ruled residual" in the record (verifier script `sc_check.py`, PROBLEMS 0). Line counts are unchanged (84/93/81/108) and no file has a CR. The edits are at 2b0eeff5aa (2026-11-18). The last code commit before P0 is 7a5671a976 (53-06, 2026-11-17), and c95b93889f is an ancestor of P0. The two 54-02 files are listed in `tests/suite_shards.json` (lines 61 and 321), and the partition test passes |
| 2 | SC2: a written record says Phase 47 is N/A as records-only, citing commits with no `src/`/`schemas/`/`tests/` change | VERIFIED | `47-VALIDATION.md` exists with `status: not-applicable` and `records_only: true`. Its base 4ef0f890af is the parent of the first Phase 47 commit c8cbc4a60d (checked with `git rev-parse c8cbc4a60d^`). `git diff --name-only 4ef0f890af a066f886d8 -- src schemas tests` prints 0 lines. The range holds 18 commits and touches 28 paths, all under `.planning/`. No `(47` commit comes after a066f886d8 |
| 3 | SC3: no 48-51 file states compliance while its own nyquist sign-off box is unticked | VERIFIED | The nyquist boxes are 48:82, 49:91, 50:79 and 51:106, all `- [x]`, and all four frontmatters read true. No `- [ ]` box remains in any of the four files. The 49:5 / 49:91 contradiction is resolved: 49:91 is ticked |
| 4 | SC4: answers recorded verbatim from the orchestrator's own AskUserQuestion; record committed; a partial ruling closes only what it names | VERIFIED (mechanical part); provenance is procedural, see below | `54-CHECKPOINT-NYQ.md` reads `Status: PERFORMED`. A verifier script (`sc4_compare.py`) compared all 7 questions and all 4 option label/description lines per question **byte-equal** to `54-CHECKPOINT-NYQ-PACKET.md`. The call split is 4/3 and matches the packet. Each selection is a quoted string that equals an offered label. fe62f369bf adds only that one file (`git show --name-status`), after the packet commit 6ba353db96 and before the apply commit 2b0eeff5aa. `54-CHECKPOINT-NYQ-CHECK.py.txt` reads PROBLEMS 0 at C8 and at HEAD and SELF-TEST 12/12. That self-test includes the partial-ruling case c3 (4 accept + 3 "not ruled"), the forged-status case c5, and the not-committed-alone case c12. The map check's `outcomes_from_record` and apply logic keep an unruled gap's status and set the flag false (s16 and the rehearse branches) |
| 5 | D54-05: `54-CITED-LINES.md` lists the ten citations with every cited line before and after | VERIFIED | 10 `## C1..C10` sections and 53 cited-line rows (35 changed, 18 unchanged). The default check at C8 re-renders it and requires byte equality (`render_cited` at :1130), and it read PROBLEMS 0. A verifier probe over every tracked file found no citation of a changed 48-51 line outside the ten, other than the two 54-02 test docstrings that cite their own rows (49:51, 51:61) |
| 6 | 54-08 CRLF gap closure is sound | VERIFIED | The ce1286fe72 diff changes only `render_cited`. `_strip_cr` is `text.removesuffix("\r")` and applies only to the quoted citing line. `CRLF_NOTE` is added only when the citing file contains `\r\n` (one occurrence, C10 `ROADMAP.md`). The cited VALIDATION before/after texts are not stripped. `run_cited`'s refusal `if problems or b"\r" in data` is unchanged. s21 has an armed leg and an in-memory disarmed leg, and SELF-TEST is 21/21 |
| 7 | Scope: P0..HEAD touches only the two 54-02 test files under src/schemas/scripts/tests; `tests/suite_shards.json`, `.gitignore`, `CLAUDE.md` unchanged | VERIFIED | `git diff --name-only P0 HEAD -- src schemas scripts tests tests/suite_shards.json .gitignore CLAUDE.md pyproject.toml` lists only `tests/test_run_service_store_gates.py` and `tests/test_suite_shard_six_tools.py`. Both diffs are append-only (+56, +70 lines, nothing removed) |

**Score:** 7/7

### SC4: what is enforced and what is procedural

**Enforced by code:**
- The questions and options in the record are byte-equal to the packet.
- Each selection is an offered label.
- Status is derived from the answers.
- The record was committed alone.
- A typed answer, or an unasked question, closes nothing.

**Procedural, not checkable mechanically:** that the selections came from the developer through the
orchestrator's own AskUserQuestion, and were not written by an agent. No mechanism in the tree can tell
an agent-written "Accept as ruled residual" from the developer's. The only evidence is the record's
Provenance line ("Asked by the orchestrator's own AskUserQuestion in the main session ... not relayed
through any subagent") and the orchestrator's own account. This verifier was dispatched by that
orchestrator and cannot attest to it independently. SC4's authorship clause therefore rests on the
orchestrator's attestation. Status `passed` assumes that attestation.

### Required Artifacts

| Artifact | Status | Details |
|----------|--------|---------|
| `47-VALIDATION.md` | VERIFIED | N/A records-only. Range and evidence re-measured |
| `48..51-VALIDATION.md` | VERIFIED | Line-neutral. Flags and boxes set. 42 green and 7 ruled residuals |
| `54-NYQUIST-CHECK.py.txt` | VERIFIED | `--base P0 --end C8`: ROWS 49 MAPPED 42 GAPS 7, PROBLEMS 0, exit 0. `--end HEAD`: same, so the tracking commit did not turn it red. `--self-test`: 21/21 |
| `54-CHECKPOINT-NYQ-CHECK.py.txt` | VERIFIED | `--base P0 --end C8` and `--end HEAD`: 7 OUTCOME accept, PROBLEMS 0. `--self-test`: 12/12 |
| `54-NYQUIST-MAP.md`, `54-CHECKPOINT-NYQ-PACKET.md`, `54-CHECKPOINT-NYQ.md`, `54-CITED-LINES.md` | VERIFIED | See truths 1, 4 and 5 |
| 54-02 tests (4 functions in 2 shard-listed files) | VERIFIED | Run by node id together with `tests/test_suite_shard_partition.py`: `15 passed in 17.93s` |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| VALIDATION residual status cells | `54-CHECKPOINT-NYQ.md` answers | `NYQ nn:L` key | WIRED. The 7 cells equal the 7 accepts |
| Approval lines (4 files) | record commit fe62f369bf | literal `at fe62f369bf` | WIRED |
| 49:51 and 51:61 command cells | 54-02 test node ids | appended text (R54-06) | WIRED. The tests exist and pass |
| `54-CITED-LINES.md` | `render_cited(P0, AP)` | default-check byte equality | WIRED |

### Behavioral Spot-Checks (run by the verifier)

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Map check at C8 / HEAD | `54-NYQUIST-CHECK.py.txt --base P0 --end C8` / `--end HEAD` | PROBLEMS 0 / PROBLEMS 0 | PASS |
| Map check self-test | `--self-test` | SELF-TEST 21/21 | PASS |
| Record check at C8 / HEAD, self-test | `54-CHECKPOINT-NYQ-CHECK.py.txt` | PROBLEMS 0 / PROBLEMS 0 / SELF-TEST 12/12 | PASS |
| 54-02 tests + partition | `pytest -q -p tests.aa4_suite_netblock <4 node ids> tests/test_suite_shard_partition.py` | `15 passed in 17.93s` | PASS |
| Sample of mapped nodes, mostly substitute rows (49:48, 49:59, 49:61, 50:43, 50:44, 50:47, 50:49, 50:46 item CR40-09, 49:56 codes, 51:56, 51:67) | `pytest -q -rA -p tests.aa4_suite_netblock <15 node ids>` | `15 passed in 2.24s` | PASS |
| 51:57 git leg | `git diff --quiet 2fba8776f0 6b36fa17b0 -- src/hayes_verify/run_service_store.py`; no commit after 2fba8776f0 touches the store | exit 0 | PASS |
| 51:69 git leg | `git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` | exit 0 | PASS |

The D48-08 gate (48:52), `tests/test_demo0_terminal_determinism.py` and the shards were not run, as the
dispatch rules require. 48:52 rests on the committed transcript `54-GATE48-RUN.txt` (1554 collected, `1554 passed`).

### Mapping probe: do "mapped" rows hide gaps?

The verifier sampled the substitute-mapped (S) rows and the 50:46 item table against the original plans.

- **49:59** (49-05-T1, "every P0 retained gap now a coded refusal"). The 49-05 plan's measure covered I3,
  I4, I2, the three method plants, the eight spellings, and the 24 sources staying False. The row's
  substitute refs cover method, look-alikes, the None directory and deep JSON. They omit I2 (int index
  version) and the 24-source negative. Those behaviours are pinned by
  `test_an_index_schema_version_must_be_the_int_one` (row 49:61) and
  `test_every_existing_fixture_source_passes_the_allowlist` (row 49:60). Both PASSED in the committed run,
  and the verifier re-ran the first. No behaviour is uncovered; the row's ref list is incomplete (WARNING W1).
- **49:48** (49-01-T1, "`.git` refused on every surface"). The refs cover stage 1 and the authorization
  scope. The three schema surfaces are pinned by `test_a_dot_git_target_is_refused_by_all_three_schema_patterns`
  under row 49:50. This is the same class as W1 (W1).
- **50:46** (HTST-04). The verifier compared all 35 id-map rows of `50-GOVERNANCE-RECORD.md`. Every
  "fixed" outcome is credited MAPS to its named test. "Recorded" and "closed by record" items are shown as
  disclosure, not credited. CR45R2-I3 ("fixed in part ... residual accepted as T-50-43") is disclosed, not
  mapped. That is conservative: it claims no false credit.
- The red-set rows (48:46, 48:49, 49:51, 49:56) and the unrepeatable-run rows (49:62, 50:48, 51:61) were
  not claimed as mapped. They were put to the developer, and the developer ruled them.

No mapped row was found to rest on a missing or failing test.

### Requirements Coverage

| Requirement | Source plans | Status | Evidence |
|-------------|--------------|--------|----------|
| KNYQ-01 | 54-01..54-08 | SATISFIED | Truths 1-4. REQUIREMENTS.md:61 is ticked and :108 holds the derivation. No orphaned requirement is mapped to Phase 54 |

### Anti-Patterns Found

No TBD, FIXME, XXX, TODO or HACK in any line added over P0..HEAD.

### Warnings (non-blocking)

- **W1. Two substitute rows list fewer refs than their behaviour cell claims.** Row 49:59 omits I2 and
  the 24-source negative. Row 49:48 omits the schema surfaces. Tests under sibling rows 49:61, 49:60 and
  49:50 cover the behaviour and pass, so this is a precision issue in the map, not a coverage gap.
- **W2. The command cells of S rows still name scratch scripts.** The command cells of 49:48 and 49:59
  (`$SP/p49-01-measure.py --after`, `$SP/p49-05-measure.py --after`) are unchanged under R54-06 and name
  scratch scripts that no longer exist. Their `✅ green` is reproducible only through `54-NYQUIST-MAP.md`'s
  substitute refs, not from the VALIDATION row alone.
- **W3. SC4 provenance is procedural.** See the SC4 section above.
- **W4. Phase 54's own `54-VALIDATION.md` reads `nyquist_compliant: false`.** It is outside SC1-SC4, which
  cover 48-51 only.

### Human Verification Required

None open. The developer performed the residual checkpoint. The procedural provenance in W3 is a
disclosure; it is not a new judgement request.

### Gaps Summary

No gaps. All four ROADMAP success criteria hold by their own terms, and SC1's residual branch is met by
seven developer-ruled residuals. D54-05 and the 54-08 CRLF fix are sound. Scope is confined to the two
appended 54-02 test files.

---

_Verified: 2026-11-18_
_Verifier: Claude (gsd-verifier)_
