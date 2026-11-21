---
phase: 59
slug: verify-and-vendor-ems-verify-record-byte-copy-pin-record
status: validated
nyquist_compliant: true
wave_0_complete: true
created: 2026-11-20
---

# Phase 59 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
>
> Written from `59-RESEARCH.md` § Validation Architecture. It is adjusted for the planning rulings in
> `59-RULINGS-PLAN.md`, which postdate the research:
> - **R59-02:** the vendored copy and its sidecar live under `docs/ems_v2/`, not `tests/fixtures/ems_v2/`;
> - **R59-01:** `tests/suite_shards.json` may change only by appending rows for new `tests/test_ems_v2_*.py` files, and a
>   check enforces this.
>
> Where the research names `tests/fixtures/ems_v2/`, `docs/ems_v2/` applies instead.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2, plus stdlib `.py.txt` record checks |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` (testpaths `tests`; addopts owns the temp dir, never passed by hand) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` |
| **Full phase command** | Run A, then run B, one after the other, each in the background and unpiped. Run A is the ten EREG-01 files. Run B is the sweep watchlist: shard partition, demo2 fixture sweep, credential sweep, line-length regression, consumption record, acceptance gate record, suite lint, debt pins. |
| **Estimated runtime** | Run A about 1,030 s, run B about 60 s (research estimate; measured at the baseline) |

---

## Sampling Rate

- **After every task commit that touches `tests/test_ems_v2_*` or `tests/suite_shards.json`:** the quick run, plus
  `tests/test_suite_shard_partition.py`.
- **After every plan:** the quick run, plus `59-DISPATCH-CHECK.py.txt`.
- **Before `/gsd-verify-work`:** runs A and B compared node by node with the baseline, and the dispatch check with
  `--end HEAD`.
- **Max feedback latency:** about 60 s for the quick run.

---

## Per-Requirement Verification Map

| Req / SC | Behavior | Type | Automated Command | Exists |
|----------|----------|------|-------------------|--------|
| EGOV-01 / SC1 | the dispatch rule quotes Q9, Q11 and R59-01; every plan of Phases 59-61 has its `## Permitted paths (v6.4 dispatch rule)` section | script | `./.venv/Scripts/python.exe .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt`, with and without `--self-test` | ✅ green (`PLANS 8`, `PROBLEMS 0`; `SELF-TEST 99/99`) |
| SC1 baseline | the ten EREG-01 files plus the watchlist are measured per node and committed before the first `tests/` file | record + git | `git log --diff-filter=A --format=%H` shows the baseline record's first-add commit is older than the first add of any `tests/test_ems_v2_*.py` | ✅ green (baseline 795b89251c, an ancestor of b550b89523, the first `tests/test_ems_v2_*.py` add) |
| EVER-01 / SC2 | the paste bytes are verbatim (1264 B, sha256 `8c4f21a692de629abc1a85b9cd8a9a535e2e96bce407e100f904bd374c6e2bd5`); (a) PASS, AT_PIN, exactly one deferred `PUBLICATION_RECORD_BINDING`; (b) PASS at `87a46d147413bd99e931c71a1ab165eb0903f014`; (c) PASS on the feature branch; the pin sha is present; each rule has a load-bearing leg | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py` | ✅ green (quick run with the pin-copy file and shard partition: 117 passed) |
| EPIN-01 / SC3 | the copy equals the EMS blob at `1544dc19ba235d732c832d1651895550ed5a265d` (read from `../ems` through `demo1a_git_reader`); the sidecar blob id equals the git blob sha1 of the copy; the copy and pin record are first added after the verify record and its test; the pin record names the 2.0.3 pin as current, says the v1 chain resolves at `62a8955`, and never contains `87a46d1` | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_pin_copy.py` | ✅ green (same run, 117 passed) |
| R59-01 | `tests/suite_shards.json` at HEAD equals its bytes at `2237ab9d23` once the appended `tests/test_ems_v2_*.py` rows are removed | unit or script | inside `59-DISPATCH-CHECK.py.txt` (D-rule) or `tests/test_ems_v2_verify_record.py`, as the planner places it | ✅ green (leg D7 of `59-DISPATCH-CHECK.py.txt`, `PROBLEMS 0`) |
| SC4 | no M/D/R/T change since `2237ab9d23` under src, schemas, tests, scripts, docs and `.gitignore`, except the R59-01 manifest; additions only in Q9 paths | script | `59-DISPATCH-CHECK.py.txt --end HEAD` | ✅ green (`PROBLEMS 0` at e99e08733c) |
| SC5 / EREG-01 | no outcome change against the baseline | integration | runs A and B, compared node by node by a script; the result goes in a record | ✅ green (re-run at 91c719f9c7 under R59E-08: `RUNS A B`, `CHANGES 0`; `59-EREG-SC5-RESULT.md`, e99e08733c) |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `59-DISPATCH-CHECK.py.txt`: EGOV-01, SC4, R59-01 (59-01; gap-closed by 59-07 and 59-08, `SELF-TEST 99/99`)
- [x] `59-EREG-BASELINE-RUN.txt`: SC1 baseline, EREG-01 (59-02, 795b89251c)
- [x] `tests/test_ems_v2_verify_record.py`: EVER-01 (created after the verify record is committed; 59-03, b550b89523)
- [x] `tests/test_ems_v2_pin_copy.py`: EPIN-01 (created after the developer's copy; 59-05, dc362449fb)

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| `../ems` holds the pin | EPIN-01 | The guard denies agents any command naming `../ems` (D59-02) | The developer runs `! git -C ../ems fetch origin feature/ems-aa3-archive-applicability-authority` and `! git -C ../ems cat-file -t 1544dc19ba235d732c832d1651895550ed5a265d`; the second must print `commit`. The output is recorded verbatim. |
| Authority path and blob id; byte copy | EPIN-01 | Same reason (D59-03, R59-02) | The developer runs the probe `! cmd /c "echo CMD-RAN"`, then `! git -C ../ems ls-tree -r 1544dc19ba235d732c832d1651895550ed5a265d -- registry/`, then the `cmd` copy into `docs\ems_v2\`. The orchestrator checks the file exists and its blob sha1 equals the ls-tree id before any commit. |

These are `checkpoint:human-action` steps and are never auto-approved.

---

## Validation Sign-Off

- [x] All tasks have `<automated>` verify or Wave 0 dependencies
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references
- [x] No watch-mode flags
- [x] Feedback latency < 60s for the quick run (117 passed in 18.59 s)
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** validated 2026-11-21 by the orchestrator. Every row above is green by its named command, measured at e99e08733c, and SC5 by the R59E-08 re-run (`59-EREG-SC5-RESULT.md`). The two manual-only rows were performed by the developer at the 59-04 checkpoints (EV59-C 544f011779). This is not a developer ruling.
