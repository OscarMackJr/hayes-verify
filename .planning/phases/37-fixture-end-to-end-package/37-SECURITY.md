---
phase: 37
slug: fixture-end-to-end-package
status: verified
threats_total: 115
threats_closed: 115
threats_open: 0
asvs_level: 1
block_on: high
created: 2026-10-11
---

# Phase 37 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail. Audited
> 2026-10-11 against the code at HEAD `29946f685f`. Standard applied: CLAUDE.md § "Threat models:
> a mitigation must name what enforces it".

Register source: the last `<threat_model>` block of each of the ten plans. An independent awk
count of table rows per plan gives 6, 9, 10, 12, 13, 11, 13, 12, 8, 21 = 115, equal to the
supplied register (98 mitigate, 17 accept). No duplicate id. IDs are T-37-01..T-37-112 plus the
three carried rows T-36-48, T-36-89, T-36-115.

Evidence abbreviations (all under `C:\temp\standars\hayes-verify`):

- `E` tests/test_demo3_fixture_run_entry.py, `S` ..._seal.py, `L` ..._launcher.py,
  `C` ..._corpus.py, `SC` ..._schemas.py, `EE` ..._end_to_end.py, `G` ..._goldens.py,
  `R` ..._replay.py, `CM` ..._comparison.py, `H` ..._file_hygiene.py.
- `BND` tests/test_demo1a_profile_boundaries.py.
- `LED` .planning/phases/37-fixture-end-to-end-package/37-RED-OBSERVATIONS.md.
- `SUM-NN` the 37-NN-SUMMARY.md in the same directory; `RUN` 37-SUITE-RUN.md.
- "re-run today" means the auditor re-executed a cheap read-only command on 2026-10-11.

For every test-type row the named function exists at the cited `file:line` and its body was read
and found to assert the stated property; where the row names a leg or control, that leg exists
and was read.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| fixture manifest -> entry | `demo3_fixture_run.py` reads a committed manifest under a caller root | synthetic fixture text, no credentials |
| caller -> output directory | the entry seals files under a caller-chosen directory | package bytes; must never land in `evidence/` or `generated/` |
| EMS checkout -> launcher | `fixture_package_launcher.py` reads authority from a sibling git repo at a pin | real applicability records, stamped `EMS_AUTHORITY` |
| test-only seam -> src | `TEST_ONLY_SEAM` records exist only under `tests/` | must never reach a src import closure or a package |
| host OS file sharing | share-form tests address `localhost` / `127.0.0.1` administrative shares | local path spellings only (see Unregistered Flags) |

---

## Threat Register

Status: `closed` = mitigation verified in code or by a committed record; `closed (accepted)` =
accept disposition with a recorded rationale. `closed*` = closed, with a caveat listed under
Findings. No row is open.

| Threat ID | Category | Disp | Status | Evidence |
|-----------|----------|------|--------|----------|
| T-37-01 | Repudiation | mitigate | closed | Four PASSED lines quoted SUM-01:31-34; functions exist: tests/test_demo3_criteria_ruling_record.py:232 and :448, tests/test_demo3_expected_counts_post_criteria.py:272, tests/test_demo3_layer_hygiene.py:136; bodies read (refusal/rejection plants) |
| T-37-02 | Tampering | mitigate | closed | SUM-01:45 `EXIT=0`; SUM-01:47-55 six digests, `VERIFY_EXIT=0`; re-run today: sha256sum of the six files equals SUM-01:49-54 |
| T-37-03 | Tampering | mitigate | closed | SUM-01:57 and :76 `EVIDENCE_UNCHANGED 28 c9bf0b72...`, porcelain 266 (267 with SUMMARY), HEAD unchanged; re-run today: 37-01 snapshot script `compare` prints the same line; scratch script still exists |
| T-37-04 | Spoofing | mitigate | closed | SUM-01:20 and LED:8 print `...\hayes-verify\src\hayes_verify\__init__.py`; re-run today prints the same under this repo |
| T-37-05 | Denial of Service | mitigate | closed | SUM-01:72 count 21 and code set `EMS_NOT_APPLICABLE_RULE_ABSENT`; scratch `ems.py` still present |
| T-37-06 | Repudiation | accept | closed (accepted) | Rationale confirmed in 36-VERIFICATION.md:66 ("did not independently re-trace them beyond ... passing tests"); see Accepted Risks |
| T-37-07 | Tampering | mitigate | closed | C:83 (bytes equal fresh build, flipped-field control C:90-92) |
| T-37-08 | Spoofing | mitigate | closed | C:217 (sweep over new root; planted no-marker and EMS-issuer controls C:221-236) |
| T-37-09 | Tampering | mitigate | closed | C:254 (four planted classes) and leg C:262 (disarm/undo, asserts True, False, True) |
| T-37-10 | Repudiation | mitigate | closed | C:95 (differing slots == RULED_SLOTS) and C:106 (ruled values) |
| T-37-11 | Tampering | mitigate | closed | C:122 (entries equal recorded Phase 35 artifacts and digests) |
| T-37-12 | Tampering | mitigate | closed | LED:35 verify output starts `True` (census), LED:11 `git ls-files tests/fixtures` 47 before and after, LED:68-69 `88 passed` including tests/test_demo2_fixture_sweep.py; C:217-220 also asserts the census |
| T-37-13 | Spoofing | mitigate | closed | C:205 (zero-slot and two-slot sources each yield one problem, C:210-214) |
| T-37-14 | Tampering | mitigate | closed | C:273 (CRLF copies give equal corpus digest, unequal raw digest) |
| T-37-15 | Information Disclosure | accept | closed (accepted) | Rationale's claim holds: tests/test_aa4_suite_credential_sweep.py:351 exists; 29 passed over the finished tree LED:1721 |
| T-36-48 | Spoofing | mitigate | closed | SC:179 (all 21 stamped TEST_ONLY_SEAM refused; repointed-ref control SC:182-187), SC:334 (`_result_variant` rebind, 0 then >=1 errors) |
| T-36-89 | Tampering | mitigate | closed | SC:179, SC:334, SC:157 (schema == builder output, closed, no unconstrained strings) |
| T-37-16 | Spoofing | mitigate | closed | SC:191 (artifact schema refuses EMS_AUTHORITY and null), SC:203 (kind and statement swaps refused) |
| T-37-17 | Information Disclosure | mitigate | closed | SC:224 (undeclared key injected at every dict path, >100 paths, each refused), SC:233; `open_object_problems == []` SC:150 |
| T-37-18 | Tampering | mitigate | closed | SC:233 (exact property-name set; no clock, run-root, bundle fields) |
| T-37-19 | Tampering | mitigate | closed | SC:308 (cap problems empty; widened-pattern control SC:314-316) |
| T-37-20 | Tampering | mitigate | closed | SC:324 (two pins plus in-test `git diff --quiet`); plan command re-run today `git diff --quiet -- schemas docs/demo3/EVALUATOR_OUTPUT.schema.json` exit 0; SUM-03:85-86 P5 `EXIT=0` |
| T-37-21 | Repudiation | mitigate | closed | SC:157 and SC:168 via `_assert_closed_and_equal` SC:145-154 (`name_shape_problems == []` SC:153) |
| T-37-22 | Tampering | mitigate | closed | SC:268 (short, long, swapped, duplicated all refused) |
| T-37-23 | Repudiation | accept | closed (accepted) | Rationale's follow-up check exists: E:261 compares entry output with the sample |
| T-36-115 | Spoofing | mitigate | closed | E:514 (four bad-source plants refused; agreement with collector `_slot_is_bound` over every record), leg E:544 |
| T-37-24 | Elevation of Privilege | mitigate | closed | E:173 and E:180 with planted socket, subprocess-reaching and seam imports E:175-195 |
| T-37-25 | Spoofing | mitigate | closed | E:572 (seven bad stamp variants all refused), APPLICABILITY_STAMPS_NOT_UNIFORM case in FIRING_CASES E:476 and leg via E:647 |
| T-37-26 | Tampering | mitigate | closed | E:198 (marker, outcome token, outcome-set name, bare assert each planted E:203-214) |
| T-37-27 | Tampering | mitigate | closed | E:647 (per-code disarm: refused, follow-on differs, restored), E:665 (exactly one leg per code, with duplicate and missing controls) |
| T-37-28 | Tampering | mitigate | closed | E:247 (21 results, valid under own schema, invalid under the other); DOCUMENT_SCHEMA_INVALID case E:484 driven by E:506 |
| T-37-29 | Tampering | mitigate | closed* | `git show ed99d44479`: tripwire 50 to 51 plus docstring; diff shows 2 removed lines, not 1 (disclosed SUM-04:37-40); `grep -c "assert len(outside - new_since_phase_23) == 35"` re-run today prints 1; BND:1047 and BND:1056 exist |
| T-37-30 | Information Disclosure | mitigate | closed | E:679 (no tmp_path form or absolute-path regex in any of 11 refusal details) |
| T-37-31 | Tampering | mitigate | closed | LED:325-341: orchestrator run `2 failed, 1117 passed in 5087.20s`, exactly the two ruled ids; ruling verbatim 35-GAP-RULINGS.md:87 |
| T-37-32 | Repudiation | mitigate | closed | LED:322 `DIFFERENCES 0`; SUM-04:74 `git diff --quiet HEAD -- src tests/demo3_run_fixtures docs/demo3` EXIT=0; re-run today `git diff --quiet HEAD -- docs/demo3 src` exit 0 |
| T-37-33 | Tampering | mitigate | closed | E:261 (entry document equals `builder.sample_document` for both regimes) |
| T-37-34 | Repudiation | accept | closed (accepted) | Rationale cites a plan stop condition and orchestrator audit, not a test; the orchestrator table exists (37-ORCHESTRATOR-PREREGISTRATION.md) |
| T-37-35 | Tampering | mitigate | closed | S:378, S:436 (OUTPUT_UNDER_PROTECTED_TREE leg), S:846 (before/after evidence state); LED:522 and :529 `EVIDENCE_UNCHANGED 28 a87635ac...`; re-run today (37-10 script) same line |
| T-37-36 | Elevation of Privilege | mitigate | closed | S:378 junction cases (S:384, S:410), OUTPUT_ROOT_IS_A_LINK leg via S:436 and driver S:291 |
| T-37-37 | Tampering | mitigate | closed | S:610 (five names refused with PATH_TRAVERSAL_SEGMENT, nothing written) |
| T-37-38 | Tampering | mitigate | closed | S:624 (second write refused, bytes unchanged), leg S:706 (writer call counts 0, 1, 0) |
| T-37-39 | Tampering | mitigate | closed | S:358 (signatures of `_confined_target`, `_atomic_write_bytes` incl. keyword-only; round trip); decoy RED LED:486-494 |
| T-37-40 | Information Disclosure | mitigate | closed | S:809 (two runs byte-equal; no run-root, interpreter or repo path in bytes; no volatile key), S:834 (canonical, LF) |
| T-37-41 | Tampering | mitigate | closed | S:650 (six bad documents refused, directory still empty), leg S:672 (disarmed writes, restored refuses) |
| T-37-42 | Information Disclosure | mitigate | closed* | EE:270 (no fixture text >= 10 chars in bytes, raw or JSON-escaped; WITHHELD_KEYS absent EE:47); values shorter than 10 chars are not text-searched |
| T-37-43 | Tampering | mitigate | closed | EE:240 (ids bound to manifest digests; flipped, reordered, dropped controls EE:250-267) |
| T-37-44 | Tampering | mitigate | closed | EE:292 (written bindings equal recomputed digests of committed files and ruling commits) |
| T-37-45 | Repudiation | mitigate | closed | EE:329 (mismatch fixture reaches FAIL on the expected three controls; clean has none) |
| T-37-46 | Spoofing | mitigate | closed | EE:153 (acquire, collect, evaluate spies EE:156-177; asserts 1/1/1 and 21 bundles EE:203-204) |
| T-37-47 | Tampering | accept | closed (accepted) | Rationale holds: residue behaviour covered in tests/test_demo1a_assessment_package_writer.py (residue grep hit); src/hayes_verify/demo1a_assessment_package_writer.py:327-411 |
| T-37-48 | Spoofing | mitigate | closed | L:370 (option set pinned, three extra argv forms exit 2, AST binding check L:162-194 with planted swap), leg L:578; L:397 (stamp), leg L:612 |
| T-37-49 | Elevation of Privilege | mitigate | closed | L:279 (no seam top in closure; planted direct and copy imports reported) |
| T-37-50 | Elevation of Privilege | mitigate | closed | L:297 (forbidden reach equals resolver's own; planted socket import reported), L:314 (entry names neither launcher nor resolver; two plants) |
| T-37-51 | Tampering | mitigate | closed | L:335 (marker, token, banned name, bare assert, profile path each planted); BND:1047 exemptions test in six-file run LED:649-654 |
| T-37-52 | Tampering | mitigate | closed | BND:1056, `len(outside) == 52` at BND:1124; `git diff --numstat f372319b5c~1 f372319b5c -- BND` re-run today `2 1`; LED:641-646; `== 35` assertion unedited |
| T-37-53 | Information Disclosure | mitigate | closed | L:417 (one stdout line, exact key set, no tmp or repo path), L:441 (stderr is exactly one `{"refusal": ...}` line, stdout empty) |
| T-37-54 | Denial of Service | mitigate | closed | L:441 ems case, leg L:494 (disarmed resolver exits 0, restored exits 2) |
| T-37-55 | Tampering | mitigate | closed* | LED:868-885: orchestrator run at `bf11aaf815`, `2 failed, 1117 passed in 5113.29s`, the two ruled ids; also RUN:32 and RUN:77. SUM-06:117 still reads "OPEN" (stale; superseded by commit a08fb072cd) |
| T-37-56 | Elevation of Privilege | accept | closed (accepted) | Rationale's cited checks exist: L:297 (no network import of its own), L:370 (no URL/token/target option) |
| T-37-57 | Tampering | accept | closed (accepted) | Rationale's golden pin exists: G:222; the bound-blob check of 37-10 (T-37-95) now also binds the authority bytes |
| T-37-83 | Tampering | mitigate | closed | L:524 (resolver spy count 0 on refused location; leg L:560-568), L:441 (evidence state equal L:445, L:486); tests/test_aa4_run_record_sink.py in pin set LED:839-846 |
| T-37-58 | Tampering | mitigate | closed | G:222 (fresh run equals golden bytes, one-byte-altered and appended controls), leg G:253 |
| T-37-59 | Repudiation | mitigate | closed | R:215, R:223, R:307 (four planted differences), R:318 (leg), R:331 (static sweep with planted name and three-parameter controls R:336-345) |
| T-37-60 | Tampering | mitigate | closed | R:245 (children run with PYTHONHASHSEED "0" and "12345", bytes equal) |
| T-37-61 | Spoofing | mitigate | closed | R:252 (sys.executable under VENV_ROOT; child `hayes_verify.__file__` under the repo src) |
| T-37-62 | Spoofing | mitigate | closed | G:342, G:266 (each golden valid under its own schema and invalid under the other) |
| T-37-63 | Elevation of Privilege | mitigate | closed | G:362 (driver under tests/, supplies only seam records); tests/test_demo3_seam_isolation.py in the 37-06 pin set LED:839-846 and shard 1 RUN:21 |
| T-37-64 | Tampering | mitigate | closed | G:307 (every binding recomputed; eight single-field alterations G:71-80, G:315-317) |
| T-37-65 | Information Disclosure | mitigate | closed* | G:323 (exact key sets; fixture texts >= 10 chars absent, raw and escaped; planted leak control G:336-339); short values not searched |
| T-37-66 | Repudiation | mitigate | closed | G:291 (21 empty citation lists; planted citation reduces count to 20; artifact differs) |
| T-37-67 | Tampering | mitigate | closed | G:222 (evidence state before/after G:223, G:245), R:236; LED:1205-1208 E0 1, G0 3, `EVIDENCE_UNCHANGED`; SUM-07:157-159; re-run today `EVIDENCE_UNCHANGED 28` |
| T-37-68 | Repudiation | mitigate | closed | LED:920 `DIFFERENCES 0`; SUM-07:159-160; re-run today `git diff --quiet bbeb31a9f6~1 bbeb31a9f6 -- src tests/demo3_run_fixtures docs/demo3/EXPECTED_COUNTS.json docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` exit 0 |
| T-37-69 | Tampering | accept | closed (accepted) | Rationale holds: .gitattributes pinned by tests/test_demo1a_phase27_governance.py:266-275 and tests/test_demo1a_reconciliation.py:871-875; `git config core.autocrlf` prints `false`; test G:276 exists |
| T-37-70 | Denial of Service | accept | closed (accepted) | R:42 `CHILD_TIMEOUT_SECONDS = 600`; shard over 3600 s threshold recorded RUN:83-88 |
| T-37-71 | Repudiation | mitigate | closed | CM:232 (planted stop and reached-applicability differences reported), CM:333 (every mark recomputed), leg CM:521 (mark_of stub gives 0 DIFFER, restored) |
| T-37-72 | Repudiation | mitigate | closed | CM:169 (matrix equals record; no file opened during derivation, spy proven live; AST: only `FIXTURE_EVALUABLE_REASON` read, no design-record reference) |
| T-37-73 | Repudiation | mitigate | closed | LED:1395-1423 halt check, "No halt"; re-run today `git diff --quiet fde2c19051~1 fde2c19051 -- src tests/demo3_run_fixtures docs/demo3/FIXTURE_RUN_PACKAGE.json docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json docs/demo3/EXPECTED_COUNTS.json docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` exit 0; CM:333 |
| T-37-74 | Tampering | mitigate | closed | CM:542 (digests CM:38-39 equal SUM-01:49-50 and sha256sum today) |
| T-37-75 | Tampering | mitigate | closed | CM:370, CM:383 (230 dict paths each refuse an undeclared key), CM:432 |
| T-37-76 | Repudiation | mitigate | closed | CM:486 (key, sentence, percent plants), leg CM:506, two-figure assertions CM:443-448 |
| T-37-77 | Repudiation | mitigate | closed | CM:451 (four pinned limitation codes, order, text; schema consts reject edits) |
| T-37-78 | Repudiation | mitigate | closed | CM:554 (failing set 009, 013, 042 reported; alteration moves it; counts stay 0 or 16) |
| T-37-79 | Tampering | mitigate | closed | CM:254 (eight-row table through `observed_reason`; spy counts 42 calls) |
| T-37-80 | Tampering | mitigate | closed | CM:585 (commands equal the driver's constants and the literal text) |
| T-37-81 | Repudiation | accept | closed (accepted) | Orchestrator table exists (37-ORCHESTRATOR-PREREGISTRATION.md); LED:1395-1423 records the comparison |
| T-37-82 | Repudiation | accept | closed (accepted) | Rationale's pin holds: CM:451 pins `REAL_REPLY_SHAPES_UNVERIFIED_079_013` |
| T-37-84 | Tampering | mitigate | closed | H:220 (four banned classes planted, each disarm leg True, False, True), H:263, `BANNED_TOKEN_OR_VALUE` leg H:268 |
| T-37-85 | Tampering | mitigate | closed | H:199 (26-file list equals discovery; extra and removed controls H:211-217), leg H:268; BND:1056 PASSED LED:1729 from command LED:1724 |
| T-37-86 | Tampering | mitigate | closed | H:243 (CRLF, no final newline, double newline, tab, over-width planted), leg H:268 |
| T-37-87 | Information Disclosure | mitigate | closed | LED:1721 `29 passed in 56.33s`, PASSED line LED:1727; test exists tests/test_aa4_suite_credential_sweep.py:351 |
| T-37-88 | Elevation of Privilege | mitigate | closed | LED:1722 `28 passed in 0.58s`, PASSED line LED:1728; test exists tests/test_aa4_suite_offline.py:559 |
| T-37-89 | Tampering | mitigate | closed | LED:1735 `EVIDENCE_UNCHANGED 28 c9bf0b72...`; tests/test_aa4_run_record_sink.py in LED:1723 set; re-run today (37-09 script) same line |
| T-37-90 | Repudiation | mitigate | closed* | Command leg: LED:1733-1734 `EXIT=0`; re-run today `git diff --quiet 0f6c249522~1 HEAD -- <the four files>` exit 0. Test leg H:315 does not diff anything (see Findings) |
| T-37-91 | Repudiation | accept | closed (accepted) | SUM-09:110-113 records the runs as not run; later performed RUN:19-32 |
| T-37-92 | Tampering | mitigate | closed | S:1062 (seven SHARE_VARIANTS S:933-941 incl. `127.0.0.1` and extended; plus shared-root and missing-protected plants), S:1099 (text comparison blinded), leg S:1117 |
| T-37-93 | Tampering | mitigate | closed* | S:1235 (PermissionError and zero identity refused; None restores) ; the walked-location zero-index clause is exercised only by unregistered S:1272 (see Findings) |
| T-37-94 | Tampering | mitigate | closed | L:685 (absent, present, share forms refused through `main`; resolver spy 0), legs L:730-739 on `entry.output_refusal` and `entry._output_outside_protected_trees` |
| T-37-95 | Spoofing | mitigate | closed | L:864 (repositories A, B, C refused, no package, entry not run, stdout empty), legs L:927 and L:966 (disarm writes, restore refuses) |
| T-37-96 | Tampering | mitigate | closed | L:1006 (constant equals committed basis; one 40-hex constant in the launcher); `grep -c 26197f68...` re-run today: launcher 1, test file 0; LED:1894 |
| T-37-97 | Information Disclosure | mitigate | closed | L:864 reads stderr through `_refusal_of` L:115-120 (one line, single key `refusal`) and asserts empty stdout L:902-906 |
| T-37-98 | Tampering | mitigate | closed | LED:1928-1941 (`FROZEN_UNCHANGED 9`, sha256 94826fc0... twice), LED:1943-1963 goldens tests PASSED in 282-test run |
| T-37-99 | Tampering | mitigate | closed | LED:1970-1977 numstat 0 removed; re-run today `git diff --numstat e2090f6d78 HEAD` over the four files: 56/0, 52/0, 402/0, 417/0 (417 = 381 plus the 36-line S:1272 addition); legs E:665, S:455 PASSED LED:1957-1959 |
| T-37-100 | Elevation of Privilege | mitigate | closed | Named tests exist E:173, S:809, L:297, L:314; GREEN LED:1846 and LED:1951; entry imports (src lines 20-35) hold no `os` or `subprocess` |
| T-37-101 | Tampering | mitigate | closed | BND:1056 (BND:1124 == 52); LED:1969 count of Phase 37 modules prints 2; H:199 also asserts two src modules |
| T-37-102 | Tampering | mitigate | closed | Before/after `real_evidence_state()` in S:1062 (S:1063, S:1096), L:685 (L:691, L:763), L:864 (L:870, L:907); P5 LED:1851, :1918, :1968; `_throwaway_git` asserts target under tmp_path, tests/test_demo1a_readonly_proof.py:289 |
| T-37-103 | Repudiation | mitigate | closed | LED:1786 `RED_VALID 7`, LED:1872 `RED_VALID 10`; scratch red_gate.py still present; re-run today: `RED_VALID 10`, exit 0 |
| T-37-104 | Tampering | mitigate | closed | LED:1848-1849, :1915-1916 single-node PASSED; test at tests/test_demo1b_consumption_record.py:1196; shard 2 has no such failure RUN:22, RUN:55 |
| T-37-105 | Spoofing | accept | closed (accepted) | Carried item 1, SUM-10:154-157; developer ruling pending (37-EXECUTION-RULINGS.md E4 leaves it open) |
| T-37-106 | Spoofing | accept | closed (accepted) | Carried items 2 and 3, SUM-10:158-162; T-37-110 test L:1030 backs the "harmless" claim |
| T-37-107 | Tampering | accept | closed (accepted) | Carried item 4, SUM-10:163-168; SHARE_FORM and SYMLINK_FORM printed as observed SUM-10:62-63 |
| T-37-108 | Denial of Service | accept | closed (accepted) | Carried item 4, SUM-10:163-168; E4 records the Windows-only carry |
| T-37-109 | Tampering | accept | closed (accepted) | Carried item 5, SUM-10:169-171; E4 keeps the W/I items with the developer |
| T-37-110 | Spoofing | mitigate | closed | L:1030 (repository D package equals committed golden byte for byte), half table `D (True, True)` L:957-963 |
| T-37-111 | Tampering | mitigate | closed | S:1152 (rebinding `_identity_walk_forms` to as-given form lets the junction-below plant write, S:1160-1172), junction-below and symlink forms in S:1099 (S:966, S:975) |
| T-37-112 | Tampering | mitigate | closed | S:1178 (rebinding `_resolved_location_is_not_local` disarms: refused:OUTPUT_ROOT_ABSENT S:1202; six direct readings S:1214-1218, S:1229; share legs S:1187-1208) |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

Totals: 115 rows; 98 mitigate (98 closed, of which 6 carry a caveat); 17 accept (17 closed with a
recorded rationale); 0 transfer; 0 open.

---

## Findings (caveats on closed rows)

None blocks. Each is a limit on how strong the closure is.

1. T-37-90, named test over-claims. `test_the_existing_layer_hygiene_module_is_untouched_by_phase_37`
   (H:315) only checks that the four existing sweep modules exist and are not in the Phase 37 file
   list. It would not fail if one were edited. The row is closed on its second leg, the committed
   `git diff --quiet` record (LED:1733-1734), which was re-run today and exits 0. That leg is a
   point-in-time check; no committed test detects a later edit to those four files.
2. T-37-55, stale record. SUM-06:117 still says the DEMO-0 pass is OPEN. The pass was run later by
   the orchestrator and is recorded at LED:868-885, RUN:32 and RUN:77. The permitted reading
   ("exactly the two ruled timeout ids") rests on the developer ruling "Record and continue
   (Recommended)", recorded verbatim at 35-GAP-RULINGS.md:87 and not re-ruled here.
3. T-37-29, literal acceptance text not met. The plan expected exactly one removed line in the
   tripwire diff; the commit removes two (the docstring's closing-quote line moved down). Disclosed
   at SUM-04:37-40; no assertion other than the ruled bump (R37-P1, verbatim at
   37-PLANNING-RULINGS.md:27) changed. T-37-52 met its literal "one removed, two added".
4. T-37-93 and CR37G-W2. The registered test (S:1235) cannot reach the zero-index refusal at a
   walked location in `_identity_reaches_protected`; the reviewer found that. The clause is now
   exercised by S:1272, which no register row names. LED:2002-2010 states no RED was observed for
   it (the permission layer denied the on-disk mutation). I re-ran S:1235, S:1272 and S:1117 today:
   3 passed. Whether S:1272 kills a mutant of that clause is unverified.
5. T-37-42 and T-37-65, leak searches are length-bounded. Fixture text shorter than 10 characters
   is not searched for in sealed bytes or goldens; the key-set assertions (EE:47, G:327-331) are the
   structural backstop.
6. T-37-52 and T-37-85, disclosed reach gap. A third src module named `demo1a_*` is seen by neither
   BND:1056 nor H:199. Disclosed in both rows; not a gap against the rows as written.

CLAUDE.md naming rule: no violation. Every mitigate row's Mitigation Plan cell names a test
function, a schema constraint with its negative control, or a command with its assertion, and every
named function exists. The only row whose named test does not enforce its claim is T-37-90
(Finding 1); that row also names a command, so it is not a naming violation.

---

## Accepted Risks Log

"Accepted By" is the plan author (agent) unless a developer ruling is cited. Where the register says
"for a developer ruling", the ruling has not been given and none is recorded here.

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-37-01 | T-37-06 | CR36-W1..W4 fixes were not independently re-traced beyond the passing tests (36-VERIFICATION.md:66); a residue found later is fix work under D37-07 and a P14 stop | plan 37-01 | 2026-10-09 |
| AR-37-02 | T-37-15 | Manifests hold only recorded Phase 35/36 fixture text, two ruled values and hex digests; covered by the existing credential sweep (tests/test_aa4_suite_credential_sweep.py:351), run by 37-09 | plan 37-02 | 2026-10-09 |
| AR-37-03 | T-37-23 | `sample_document` is a tests-side assembly; 37-04 and 37-05 compare the entry's documents with it (E:261) and a difference is a P14 stop | plan 37-03 | 2026-10-09 |
| AR-37-04 | T-37-34 | No test can show the orchestrator's figures were made independently; the table is required in the dispatch prompt and the orchestrator audits the ledger | plan 37-04 | 2026-10-09 |
| AR-37-05 | T-37-47 | Residue from a failed publish is the certified writer's, covered by its own tests; this module adds no write path and every Phase 37 test write is under `tmp_path`. Note `seal_document` (src:729) discards the writer's returned residue name | plan 37-05 | 2026-10-09 |
| AR-37-06 | T-37-56 | The launcher has no network-capable import of its own, no URL, token or target option, and wires only the fixture entry; what a person runs elsewhere is outside any test; CLAUDE.md § Scope stands | plan 37-06 | 2026-10-09 |
| AR-37-07 | T-37-57 | The resolver reads the git object at `CONFIRMED_EMS_PIN` and each result carries its blob citation; the sibling checkout's content is not this repository's to pin | plan 37-06 | 2026-10-09 |
| AR-37-08 | T-37-69 | Byte goldens assume a checkout that does not convert line endings; `.gitattributes` is pinned (cannot gain `-text`), `core.autocrlf=false` here; G:276 fails loudly on a converting checkout | plan 37-07 | 2026-10-09 |
| AR-37-09 | T-37-70 | Four replay children, 600 s timeout each, background only; seconds recorded for the open re-sharding decision (developer's) | plan 37-07 | 2026-10-09 |
| AR-37-10 | T-37-81 | No test can show the orchestrator's table was made independently; the orchestrator audits the committed record after the plan returns | plan 37-08 | 2026-10-09 |
| AR-37-11 | T-37-82 | Real reply shapes of controls 079 and 013 are not checkable without a live reply (CLAUDE.md § Scope); disclosed as `REAL_REPLY_SHAPES_UNVERIFIED_079_013`, pinned by CM:451, carried to Phase 38 | plan 37-08 | 2026-10-09 |
| AR-37-12 | T-37-91 | Three-shard run and final DEMO-0 pass take hours and belong to the orchestrator; this plan claims no result for them (they were run later, RUN:19-32) | plan 37-09 | 2026-10-09 |
| AR-37-13 | T-37-105 | The certified git reader honours replace refs for every caller other than the launcher; root cause is in a certified file this phase may not edit (D37-17). Developer ruling pending (carried item 1) | plan 37-10; ruling pending | 2026-10-09 |
| AR-37-14 | T-37-106 | A replaced pin whose tree holds the genuine bound blob is accepted; the package is then byte-identical to the golden (L:1030). Replace-ref flip between reads needs write access to the EMS checkout; SHA-1 collision on a chosen blob. Carried items 2 and 3 | plan 37-10; ruling pending | 2026-10-09 |
| AR-37-15 | T-37-107 | Share and symlink legs are recorded as observed or not; `subst`, mapped-drive and a volume mounted inside a protected tree under its own drive letter are reasoned, not measured. Carried item 4 | plan 37-10; ruling pending | 2026-10-09 |
| AR-37-16 | T-37-108 | Legitimate network output locations, or a repository on a mapped drive, are falsely refused (safe direction) under the misnamed code `OUTPUT_UNDER_PROTECTED_TREE`; developer instruction "fix W2 now, carry W1 as Windows-only" (37-EXECUTION-RULINGS.md E4) records the Windows-only requirement | plan 37-10; E4 for the Windows-only part | 2026-10-10 |
| AR-37-17 | T-37-109 | The eight Warnings and ten Info items of 37-REVIEW.md other than CR37-W8 remain as found, carried as disclosed debt; nothing claims to enforce them. E4 states they stay open with the developer | plan 37-10; ruling pending | 2026-10-09 |

No accepted-risk rationale claims an enforcing check that does not exist. The checks the rationales
cite (E:261, G:222, G:276, CM:451, L:297, L:370, L:1030, the credential sweep, the writer's residue
tests, the `.gitattributes` pins) were each found.

---

## Unregistered Flags

1. `threat_flag: network-loopback` (SUM-10:146-150), tests/test_demo3_fixture_run_seal.py and
   tests/test_demo3_fixture_run_launcher.py. No register row covers it. T-37-107 covers only
   whether the share and symlink legs are observed, not the loopback itself; T-37-102 covers
   writes outside `tmp_path`, not the share transport.
   What bounds it: the host is a literal `localhost` or `127.0.0.1` (S:898, S:906, S:939, S:1036;
   L:671); the legs address only paths under `tmp_path` or the share name `hv37q<pid>z<n>`, which
   does not exist; `tests/aa4_suite_netblock.py` and `tests/test_aa4_suite_offline.py` bound the
   Python socket and import channels but cannot see an OS-level SMB access to the loopback, so the
   executable bound is the literal host in those tests only. No test asserts that the host stays
   loopback. The share was reachable on this machine (SHARE_FORM observed, SUM-10:62), so the legs
   do run here. No credential or remote host is involved.
   Not blocking (asvs_level 1, block_on high): informational / WARNING `unregistered_flag`.
2. `threat_flags` in SUM-01..SUM-09: all "None" or mapped to existing ids (SUM-06 names T-37-48..54,
   T-37-83, T-37-55; SUM-07 names T-37-58..70; SUM-09 names T-37-84..91). No other unmapped flag.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-10-11 | 115 | 115 | 0 | gsd-security-auditor (Claude Sonnet 5.5), State B, "Verify all open threats" |

Re-run by the auditor, read-only: red_gate.py (`RED_VALID 10`); three tree_snapshot `compare` runs
(37-01, 37-09, 37-10 scripts; all `EVIDENCE_UNCHANGED 28`); sha256sum of the six bound records;
`git diff --quiet` for T-37-20, -32, -68, -73, -90; `git diff --numstat` for T-37-52 and -99;
`grep -c` for T-37-29 and -96; three seal-test nodes (3 passed in 2.25 s). Nothing was edited; the
porcelain count read 266 before this file was written.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-10-11 (auditor verdict; developer rulings on AR-37-13..17 remain
pending and are not authored here)

**Developer selections at this audit (2026-10-11, verbatim option labels).** Asked how to handle
the 98 open `mitigate` rows: "Verify all open threats (Recommended)". Asked how this file should
record T-37-105, T-37-106, T-37-107, T-37-108 and T-37-109: "Record as ruling pending". The second
selection is not an acceptance of those five risks; they remain plan-author accepts awaiting a
developer ruling.
