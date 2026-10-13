# Technology Stack -- v6.0 DEMO-4

**Project:** hayes-verify, milestone v6.0 (Generalized Assessment Run Service)
**Researched:** 2026-10-13
**Question:** Stack additions for a file-backed, persistent, idempotent run lifecycle and for six-shard tooling.
**Overall confidence:** HIGH on the repo facts (read from source). MEDIUM on Windows/NTFS edge behaviour: the Python 3.12 docs were fetched for `os.link`, `os.fsync`, `os.O_EXCL`; the `os.replace` page section was truncated in the fetch, so its Windows failure modes are from training knowledge and are labelled ASSUMPTION. No code and no test was run.

## Bottom line

**Add no dependency. `git diff --quiet -- pyproject.toml` can stay green for the whole milestone.** The prior holds, tested honestly below: the repo already contains, tested and reviewed, the exact primitive a single-use, never-overwrite, crash-safe record needs (`mkstemp` + `fsync` + `os.link`). The run store is a new module that reuses that idiom, not a new technology. Do not add a database, a locking library, a workflow engine, or a web framework.

Shard tooling needs a code change in `scripts/suite_shard_tools.py` (shard count is hardcoded to 3 and `assign` takes one junit), not a dependency.

## What exists in the repo (reuse, do not reinvent)

| Capability | Where | Fact |
|---|---|---|
| Exclusive, never-overwrite publish | `src/hayes_verify/demo1b_run.py:260-294` `write_consumption_record` | `tempfile.mkstemp` (O_CREAT\|O_EXCL) beside target, write, flush, `os.fsync`, `os.link(tmp, target)`; `FileExistsError` maps to `CONSUMPTION_RECORD_ALREADY_EXISTS`; no existence pre-check ("`os.link` is the enforcement", line 266); temp name always removed in `finally`. |
| Same idiom, confined and with residue reporting | `src/hayes_verify/demo1a_assessment_package_writer.py:327-374` `_atomic_write_bytes` | Binary mode "so Windows newline translation never touches the sealed bytes" (line 341-342); realpath re-confirmed inside root before create (T-1-style planted-link defence); returns leftover temp path as `temporary_residue`. |
| Overwrite-allowed atomic write | `demo0_report.py:1083-1094`, `demo1a_reconciliation.py:1794,2114` and six more | `.tmp` sibling + `os.replace` + unlink on failure. Fine for derived artifacts; WRONG for a record that must never change. |
| Record digest | `src/hayes_verify/aa4_run_record_sink.py:112-116` `record_sha256` | sha256 over `serialize_record(record)` UTF-8; reuse for the manifest digest. |
| Existing run-record and orchestration seams | `aa4_run_orchestration.py`, `aa4_run_record_sink.py`, `demo1b_run.py`, `demo3_fixture_run.py`, `demo1a_run_entrypoint.py` | The service wraps these; it does not replace them. |

## Recommended stack

### Core (unchanged)
| Technology | Version | Purpose | Why |
|---|---|---|---|
| Python | >=3.11 (venv 3.12) | Everything | Pinned in `pyproject.toml:10`. Invoke only as `./.venv/Scripts/python.exe` (T-1-28). |
| jsonschema | `>=4.23,<5` (`pyproject.toml:12`) | Draft 2020-12 schemas for run request, manifest, lifecycle event, terminal record | Existing contract mechanism. `additionalProperties: false` plus a negative control is the CLAUDE.md-approved structural mitigation. |
| PyYAML | `>=6.0,<7` | Unchanged | Not needed by the new store. |
| pytest / ruff | `>=8,<9` / `>=0.12,<1` | Tests, lint of touched files only | Unchanged. |

### Stdlib for the new run store (all verified present; behaviour notes below)
| Facility | Use in v6.0 | Windows 11 / NTFS behaviour | Sufficient? |
|---|---|---|---|
| `os.link` | Exclusive publish of every immutable record: manifest, consumption record, terminal record, each lifecycle event file | Docs: "Availability: Unix, Windows ... Changed in version 3.2: Added Windows support" (docs.python.org/3.12/library/os.html, fetched). NTFS supports hard links; fails with `FileExistsError` if dst exists. Requires src and dst on the same NTFS volume. Fails on FAT/exFAT and some network shares. | Yes, on local NTFS. It is already the repo's proven mechanism. Keep the run store under the repo/`evidence/` tree on the same volume as its temp files (`dir=` parent, as the existing code does). |
| `tempfile.mkstemp` (O_CREAT\|O_EXCL) | Temp file next to target | O_EXCL listed available on Unix and Windows (docs). Creates file with owner-only semantics on POSIX; on Windows ACLs inherit from parent (ASSUMPTION), which is fine for fixtures. | Yes. |
| `os.fsync` after `flush()` | Durability of record bytes before publish | Docs: on Windows calls MS `_commit()`; flush first. | Yes for file data. Directory fsync does not exist on Windows (cannot `os.open` a directory); a new directory entry's durability after power loss is not guaranteed by Python on Windows (ASSUMPTION). For fixture-only v6.0 this is acceptable; state it as a documented limit, not a claim. Crash-safety here means "no torn record, no overwritten record", not "survives power loss with entry visible". |
| `os.replace` | Only for mutable, derived or index files, if any. Prefer to have none. | On Windows maps to MoveFileEx with REPLACE_EXISTING; can raise `PermissionError` if the target is open by another process or transiently held by AV/indexer (ASSUMPTION from training; the docs section was not retrievable in the fetch). Not needed for immutable records. | Avoid for run state. If a mutable "current status" pointer is wanted, derive it by reading the append-only event files instead. |
| `os.open(..., O_CREAT\|O_EXCL\|O_WRONLY)` | Zero-byte lock/claim marker, e.g. `run-<id>.claim` | Atomic create-or-fail on NTFS. Leaves a stale file after a crash; there is no kernel cleanup. | Use only for a claim whose stale state is itself meaningful ("started, not finished"). Do not use as a mutex; a crashed holder never releases it. |
| `json` (`sort_keys=True`, `separators`, `ensure_ascii=True`, LF) | Canonical bytes for manifests and digests | Write bytes via `.encode("utf-8")` in binary mode; never text mode on Windows (newline translation to CRLF). Existing rule at `demo1a_assessment_package_writer.py:341`. | Yes. |
| `hashlib.sha256` | Manifest digest, run-id derivation, idempotency key | Platform-independent. | Yes. |
| `uuid` / `secrets` | Only if a random run id is wanted | Prefer a **derived** id, see below. | Yes. |
| `datetime`, injectable `clock: Callable[[], str]` | UTC timestamps | `demo1b_run.py:297-313` already takes an injected `clock`; keep that seam so tests are deterministic. | Yes. |
| `argparse` + `-m` entry | One CLI, JSON on stdout | Same as demo1a/demo3 entries. | Yes. |
| `msvcrt.locking` / `fcntl` | NOT recommended, see below. | Windows-only byte-range lock; cannot be used portably, advisory semantics differ, stale on crash is released by OS only on process death (this part is a plus). | Not needed; adds a platform fork the pure-module closure cannot cover. |
| `sqlite3` | NOT recommended, see below. | Works on Windows (WAL, journal files); unique constraints give single-use for free. | Sufficient technically; rejected on governance grounds. |

### Run-store design the stack implies (for the architecture researcher; confidence MEDIUM-HIGH, design judgement)
- **Append-only directory of immutable files, each published by `os.link`.** Layout sketch: `<store>/<run_id>/manifest.json`, `events/0001-<kind>.json`, `consumption.json`, `terminal.json`. "State" is computed by reading the directory. This makes single-use, "terminal record is sealed once" and "manifest is immutable" the same one mechanism, enforced atomically by the filesystem, and testable by a second publish raising `FileExistsError`.
- **Derive `run_id` / idempotency key from content:** `sha256(canonical(request) + target + SHA + authorization id)`. A duplicate request then lands on the same directory, and `os.link` or `mkdir(exist_ok=False)` refuses the second creation. No separate dedupe index to keep consistent.
- **Single-use authorization = the existing consumption-record pattern**, keyed per authorization id and written *before any request* (`consume_before_any_request`, `demo1b_run.py:297-313`). Generalize its path parameters; do not fork the logic.
- **Crash-safe resume = read the event files, find the last complete one, decide.** A torn write cannot occur because publish is link-after-fsync; an orphan `.consumption-*.tmp` / `.package-*.tmp` is residue to be reported, not trusted. A consumed-but-no-terminal run resumes only to *seal a failed terminal record*, never to re-acquire (consumption is permanent). That is a rule for the requirements, not a library feature.
- **Terminal records:** create on every refusal path with the same `os.link` publish; a crash between refusal and seal is itself resumable by the same read-the-directory logic.

## Where the stdlib is NOT sufficient (honest test of the prior)
1. **Multi-process mutual exclusion with automatic release on crash.** Neither O_EXCL files nor `os.link` give you a lock that frees when the holder dies. For this milestone it does not matter: the service is a single-process CLI, concurrent runs on the same id are refused by exclusive create, and a stale claim is a legitimate "interrupted" state resolved by the resume rule. If a later milestone (DEMO-6 console) needs concurrent runners, revisit then.
2. **Directory-entry durability on power loss on Windows.** No stdlib answer. Accept and document (fixture-only scope).
3. **Non-NTFS targets (FAT/exFAT, some SMB shares) lack hard links.** The store must be on local NTFS; add a fixture test that a link failure maps to a named write-failed refusal (the existing `_write_failed` pattern at `demo1b_run.py:275,283,292`). Do not silently fall back to `os.replace`, which would drop never-overwrite.
4. **AV/indexer transient sharing violations** (ASSUMPTION): `os.link`/`os.unlink` of just-written files can briefly raise `PermissionError` on Windows. The existing code maps any `OSError` to a refusal and removes temp names best-effort (`_remove_temporary`, `demo1b_run.py:~250-257`). No retry-with-sleep loop recommended: a retry in a single-use path risks double side effects; fail closed and let resume decide.

None of these justify a dependency; the first two are documented limits.

## Six-shard tooling (no dependency; code changes only)

Facts read from `scripts/suite_shard_tools.py` (336 lines) and the rulings (`RESHARD-RULINGS-2026-10-13.md`, RS2 six, RS3 close-run timings; not re-opened):

- `assign(seconds_by_file, shard_count=3)` (line 82-91) already takes a count; the hardcode is the **call site**: `_cmd_assign` calls `assign(seconds)` with the default (line 263). Add `--shards N` (default stays unchanged until the plan decides; six for this milestone) or change the default deliberately, as a named edit.
- `_manifest_dict` (line 242-250) names shards `shard-{i}` from the list, so it already emits six entries; `collected`/`seconds` stay `None` until measured.
- `assign` subcommand takes one `--junit` (line 315, `required=True`); the three close-run junit files must be read as several. Smallest change: `--junit` with `action="append"`, and merge `file_seconds_from_xml` results (sum per file; files should be disjoint across shards, so assert that and refuse on overlap). `file_seconds_from_xml` is at line 94.
- `compare` and `collect-check` already take `--shard` as `action="append"` (lines 325, 329): count-agnostic. The printed per-shard lines (line 264-265) already enumerate.
- Algorithm is deterministic longest-first / least-loaded with path tie-breaks, no hashing (header, lines 3-5): keep it. It is correct for N shards.
- The ~300 tests absent from the junit files (RS3) need an estimate rule. Recommend: files with no measured time get the median measured time of files, or a fixed small constant, **recorded in the manifest or table output as "estimated"**, so the later real measurement is comparable. Pick one rule and pin it by test; this is a requirements decision.
- Forced edits per the hand-off (RESHARD-RULINGS lines 98-121): `tests/test_suite_shard_partition.py` (`SHARD_NAMES`, `CEILING_SECONDS`, planted three-shard case), `tests/suite_shards.json`, `test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob`, the procedure docs. These are existing-assertion edits needing a stated decision; not stack matters, but the roadmap must name each.
- Do **not** add `pytest-xdist`, `pytest-split`, `pytest-shard`, or `pytest-randomly`: the project's manifest-is-the-contract model and the fixed `--basetemp=.pytest-temp` (`pyproject.toml:28`) collide with parallel workers (project memory: basetemp collisions across sessions), and `pyproject.toml` must stay untouched. Shards stay serial, as ruled.
- Hazard for the plan, not the stack: pytest's fixed basetemp means two shards must never run concurrently in one tree; six *serial* launches are the ruled form.

## What NOT to add (with reasons)

| Do not add | Reason |
|---|---|
| Any HTTP framework or server (FastAPI, Flask, `http.server`, aiohttp) | Ruled out by Q4 (library + `-m` CLI). A listener needs its own threat model and a `pyproject.toml` change. |
| `sqlite3` as the run store | Stdlib, so no dependency, but: (a) a binary DB file defeats the project's governance model where each fact is a reviewable, git-diffable, sha256-pinnable JSON file and every consumption is a visible file; (b) UPDATE semantics make "immutable manifest" a convention rather than a filesystem fact; (c) WAL/journal side files complicate the "one local non-promoted package" and the credential/residue sweeps that walk the tree; (d) a new threat surface (SQL, file locking on Windows AV) to model. Revisit only if concurrent runners arrive. |
| `msvcrt.locking`, `fcntl`, `portalocker`, `filelock`, `fasteners` | Not needed for a single-process CLI; a lock that is "released on crash" is exactly the property single-use authorization must NOT have (a crashed run must leave the consumption visible). `msvcrt` also forks the code by platform. |
| `watchdog`, `tenacity`/`backoff` retry libs | Retry loops in a single-use path risk duplicate side effects; resume is a read-the-record rule, not a timed retry. |
| `pydantic`, `attrs`, `marshmallow` | `jsonschema` + `NamedTuple`/`dataclass` is the settled idiom (v5.0 STACK). |
| Workflow engines (Temporal, Celery, Prefect, Airflow), `transitions`/state-machine libs | Disproportionate; the lifecycle is a handful of states derived from event files; a table of allowed transitions in a pure module, tested, is enough. |
| `pywin32` / `win32file` (transactional NTFS, `ReplaceFile`) | Platform-specific, deprecated TxF, and unnecessary given `os.link`. |
| `portalocker`-style or `atomicwrites` packages | `atomicwrites` (overwrite semantics, unmaintained) is the wrong primitive; the repo's own `os.link` publish is stricter. |
| `pytest-xdist`, `pytest-split`, `pytest-shard`, `pytest-timeout` | See shard section; no `pyproject.toml` change. |
| `os.replace` for immutable records | It overwrites. Use only for derived artifacts. |
| An existence pre-check as the enforcement (`if path.exists()` then write) | TOCTOU. The repo's own comment says `os.link` is the enforcement; a pre-check is permitted only as a fast path (`seal_package` docstring, `demo1a_assessment_package_writer.py:380-385`). |

## Governance constraints on the new code (from CLAUDE.md, restated where they bite the stack)
- Any mitigation row for these mechanisms must name an executable check. Suggested named tests: `test_second_publish_of_a_consumption_record_is_refused` (FileExistsError path), `test_terminal_record_cannot_be_sealed_twice`, `test_run_store_leaves_no_tmp_residue_on_refusal`, `test_run_store_imports_only_allowlisted_modules` (pattern: `test_launcher_import_closure_is_allowlisted` with `assert_pure`). Existence is not asserted here; names are proposals for the planner.
- Pure decision modules keep the `{__future__, typing}` closure. The filesystem code (`os`, `tempfile`, `json`, `hashlib`) belongs in an I/O adapter module, separate from a pure lifecycle/transition module, mirroring the `demo1a_assessment_package_writer` vs contracts split. Whether `aa4_run_orchestration.py` is already pure was not checked.
- Consumption-record sweep: project memory says a v4.1 sweep refuses `with ... as monkeypatch:` in test files, found only in the full suite. New store tests should use the `monkeypatch` fixture parameter.
- The in-repo store directory used by tests must be under `tmp_path` (`.pytest-temp`, gitignored) and the live "evidence/" tree must not be written in v6.0 (CLAUDE.md § Scope). Do not edit `.gitignore` (pinned population path per memory).

## Installation

```bash
# Nothing to install. Verify the invariant:
git diff --quiet -- pyproject.toml   # exits 0
```

## Confidence

| Area | Level | Basis |
|---|---|---|
| Repo facts, file:line citations | HIGH | Read from source. |
| `os.link`/`fsync`/`O_EXCL` Windows availability | HIGH | Fetched Python 3.12 docs. |
| `os.replace` Windows failure modes, AV sharing violations, no directory fsync on Windows | MEDIUM-LOW | Training knowledge; not confirmed in fetched docs. Flag for a fixture test where possible. |
| NTFS-only hard-link requirement | MEDIUM | Well known Windows behaviour; not re-verified in docs this session. |
| Rejecting sqlite3 / locks | MEDIUM-HIGH | Design judgement from the project's governance model, not a technical impossibility. |
| Shard tool change list | HIGH | Read from `scripts/suite_shard_tools.py`. |

## Sources
- Python 3.12 `os` docs, https://docs.python.org/3.12/library/os.html (fetched 2026-10-13; `os.link`, `os.fsync`, `os.O_EXCL`).
- `src/hayes_verify/demo1b_run.py`, `src/hayes_verify/demo1a_assessment_package_writer.py`, `src/hayes_verify/aa4_run_record_sink.py`, `scripts/suite_shard_tools.py`, `pyproject.toml`.
- `.planning/RESHARD-RULINGS-2026-10-13.md`, `.planning/v6.0-MILESTONE-START-RULINGS.md`, `CLAUDE.md`, `.planning/research/v5.0/STACK.md`.
