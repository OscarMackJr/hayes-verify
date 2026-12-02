---
phase: 68-fetch-command-offline-end-to-end
plan: 02
subsystem: fetch command (DFETCH-01, module half)
tags: [riskmvp-fetch, narrowed-transport, retained-set, tripwire, offline]
requires:
  - 68-01 (the Phase 68 seam in .planning/v6.6-DISPATCH-RULE.md, C68-S d8431ab4fe)
provides:
  - src/hayes_verify/riskmvp_fetch.py (the 68-03 interface, § Public names below)
  - tests/test_demo1a_profile_boundaries.py tripwire at 62 (R68-05)
affects:
  - 68-03 (named tests import the § Module design names)
tech-stack:
  added: []
  patterns: [byte-faithful port of stage 1, own narrowed GET-only transport, temp sibling plus rename]
key-files:
  created:
    - src/hayes_verify/riskmvp_fetch.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
decisions:
  - "Agent pick (not a ruling): `# noqa: UP017` on `_utc_now`, keeping the plan's exact `from datetime import datetime, timezone` import (Deviation 1)"
metrics:
  completed: 2026-12-01
  tasks: 5
  files: 2
---

# Phase 68 Plan 02: RiskMVP fetch command Summary

`src/hayes_verify/riskmvp_fetch.py` is a byte-faithful port of the test-only stage-1 driver. It has its own
GET-only transport narrowed to RiskMVP @ 42aa362c (R68-01) and the exactly-one workflow-blob rule (R68-04). It
reads the environment token once, in `main()` (D68-03, D68-09), writes through a temp sibling and one rename
(D68-10), and prints two output lines (D68-11). Over the recorded opener it reproduces the stage-1 set byte for
byte: 14 files, `retained_set_sha256` 97cf9d45...5180. That set seals through the run service with package
4c98135d...85ee. The module landed in one commit (C68-M) with the ruled tripwire bump 61 -> 62 (R68-05).

## Record

- Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md` (68 § Common; CHECK66 at close: `PLANS 40` / `PROBLEMS 0`).
- P0 = `c2ff829173032e6a317cd25e7fd4d03c9b30b9c7`
- PLANS_COMMIT = `6697f52546a14e325c611aaa42d02cbe7a622c83`
- PLAN_BASE = `8e78f2142bc0190b24768f3f69de28d243c580f2` (68-01 SUMMARY); PLAN file sha256
  `645eef70e3b88b87794b5ea516668525505c3c783fe82f380b95d897e680c309` (equal to the dispatch prompt's).
- C68-M = `75e438a280b14509a96258ea273648be023eadd7`
  `feat(68-02): add the RiskMVP fetch command and bump the module-scope tripwire 61 -> 62 (DFETCH-01; R68-01, R68-04, R68-05, R68-06)`
  ```text
  A	src/hayes_verify/riskmvp_fetch.py
  M	tests/test_demo1a_profile_boundaries.py
  ```
- Commit window `PLANS_COMMIT..HEAD`: `2` at start, `3` after C68-M, `4` after this SUMMARY's commit.
- Module at C68-M: 33146 bytes, 810 lines, sha256 `a6daf9fa0b6eb69a29957f4913fa5c174d9a94e7aeca37b31f7048402f76ca1c`.
- Tripwire file at C68-M: 64604 bytes, sha256 `6a7c12e7f9a8479330e66df56594be7a7f76f680a995649a9e4b87aefe0dfafa`.

## Ruling map

| Ruling / decision | Module part | Evidence |
|---|---|---|
| R68-01 new narrowed transport, no transport/verifier import | `_REQUEST_CHECKS` (4 transport pairs + `FETCH_COMMIT_REFUSED`/`_commit_is_pinned`), `RULED_URL_PATTERNS`, `github_get`, `make_fetch`, `_urllib_open`; `materialise` copied byte-equal from the verifier | Task 2: constants and `.pattern` strings equal the DEMO-1B transport's and the verifier's, `MATERIALISE_EQUAL True` (in-memory check), banned-import count 0; Task 3 `PROBE_SIX_GETS`; Task 4 gates (185 passed) and post (26 passed) incl. `test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport`, `test_stage_two_is_the_only_src_caller_of_the_demo3_build_on_the_retained_path` |
| R68-03 `--out` / `--fixture-dir`, absolute; fixture refused unless the expected corpus | `_parse_arguments`, `load_base_manifest` (`BASE_FIXTURE_CORPUS_SHA256`), `_output_problem` | Task 3 success case runs with `--fixture-dir` = the clean base directory; `PROBE_ACCEPTED` |
| R68-04 exactly one workflow blob, else refused before any blob GET | `workflow_blob_sha` -> `FETCH_WORKFLOW_BLOB_COUNT` | Task 3 `PROBE_REFUSAL workflow_zero FETCH_WORKFLOW_BLOB_COUNT 3 clean` (3 requests: no blob GET) |
| R68-05 tripwire 61 -> 62 in the module's commit | tests/test_demo1a_profile_boundaries.py | Task 4 `WROTE 64604 6a7c12e7...` / `TRIPWIRE_OK`; C68-M name-status; post run 26 passed (whole boundaries file) |
| R68-06 the `demo3_fixture_run` import | `import hayes_verify.demo3_fixture_run as fixture_run` (`load_fixture`, `fixture_corpus_sha256`, `MANIFEST_NAME`); no demo1a/demo1b code called directly | Task 2 BANS 0; Task 4 gates incl. `tests/test_demo3_seam_isolation.py`, `tests/test_demo3_debt_seam_and_schema.py` |
| D68-02 narrow only, never widen | `_REQUEST_CHECKS` = the transport's four checks then one narrowing check | no transport gap met; Task 3 six ruled GETs only |
| D68-03 one `os.environ` read, in `main()` | `main`: `token = os.environ.get(TOKEN_ENV_VAR_NAME)` | `grep -c 'os\.environ'` = 1; `ENVIRON_IN_MAIN 1 1` |
| D68-06 (a) off-allowlist refused before any request | `_require_admitted` before the token is read | named test comes in 68-03 |
| D68-06 (b) missing/empty token before any opener call | `main`: `if not token` -> `FETCH_TOKEN_ABSENT` | `PROBE_REFUSAL token_absent FETCH_TOKEN_ABSENT 0 clean` |
| D68-06 (c) 401/403/404/5xx/redirect refused, no partial set | `_require_read` -> `FETCH_READ_REFUSED`; `fetch_retained_set` `finally` removes the temp sibling | `PROBE_REFUSAL not_found FETCH_READ_REFUSED 2 clean` |
| D68-06 (d) blob bytes not matching their sha refused, nothing written | `read_blob` sha1 check -> `FETCH_READ_REFUSED` | `PROBE_REFUSAL blob_mismatch FETCH_READ_REFUSED 4 clean` |
| D68-09 new token variable | `TOKEN_ENV_VAR_NAME = "HAYES_FETCH_GITHUB_TOKEN"` | static |
| D68-10 refuse existing out; temp sibling + rename | `_output_problem`, `TEMP_SUFFIX`, `fetch_retained_set` | `PROBE_REFUSAL out_exists FETCH_OUTPUT_EXISTS 0 clean`; every refusal `clean` |
| D68-11 path and digest printed, never the token | `main` prints `retained_set_directory: <out>`, `retained_set_sha256: <hex>`; refusals `refusal: <CODE>` / `detail: <text>` | `PROBE_SET ...` (printed == computed), `PROBE_NO_TOKEN` |

## Public names as implemented (the 68-03 interface)

Constants: `API_HOST`, `API_BASE_URL`, `REPOSITORY_OWNER`, `REPOSITORY_NAME`, `ALLOWED_HTTP_METHODS`,
`API_VERSION`, `ACCEPT_MEDIA_TYPE`, `REQUEST_TIMEOUT_SECONDS`, `RECORDED_HEADER_NAMES`, `RULED_URL_PATTERNS`,
`COMMIT_SHA`, `TOKEN_ENV_VAR_NAME`, `RETAINED_RESPONSES_DIRNAME`, `INDEX_NAME`, `MATERIALISED_DIRNAME`,
`INDEX_RECORD_KIND`, `SET_DIGEST_RECORD_KIND`, `ORIGIN_RETAINED`, `ORIGIN_FIXTURE`, `RETAINED_SOURCE_PREFIX`,
`WORKFLOW_PATH_PATTERN`, `BINDINGS`, `BASE_FIXTURE_CORPUS_SHA256`, `TEMP_SUFFIX`, `EXIT_OK` (0), `EXIT_USAGE`
(2), `EXIT_REFUSED` (3), `FETCH_ARGUMENTS_REFUSED`, `FETCH_OUTPUT_EXISTS`, `FETCH_OUTPUT_REFUSED`,
`FETCH_FIXTURE_REFUSED`, `FETCH_TOKEN_ABSENT`, `FETCH_TOKEN_REFUSED`, `FETCH_REQUEST_REFUSED`,
`FETCH_READ_REFUSED`, `FETCH_WORKFLOW_BLOB_COUNT`, `FETCH_FAILED`, `FETCH_COMMIT_REFUSED`, `REFUSAL_CODES` =
`('TRANSPORT_METHOD_REFUSED', 'TRANSPORT_SCHEME_REFUSED', 'TRANSPORT_HOST_REFUSED', 'TRANSPORT_PATH_REFUSED',
'FETCH_COMMIT_REFUSED')`.

Types: `TransportResponse`, `RawReply`, `Read`, `Fetch`, `Opener`, `TransportRefusedError(code, *, detail="")`,
`TransportPreconditionError(ValueError)`, `FetchRefusedError(code, *, detail="")` (RuntimeError; `.code`,
`.detail`).

Functions: `_method_is_allowed`, `_scheme_is_https`, `_host_is_the_api_host`, `_path_is_ruled`,
`_commit_is_pinned`, `_REQUEST_CHECKS`, `_require_admitted`, `_require_full_sha`, `repository_url`,
`commit_url`, `tree_url`, `blob_url`, `_require_valid_token`, `_require_valid_instant`,
`_filter_recorded_headers`, `github_get`, `make_fetch`, `_NoRedirectHandler`, `_OPENER`,
`_reply_from_http_error`, `_urllib_open`, `classify_response`, `_decode_json_object`, `read_repository`,
`read_commit`, `read_tree`, `read_blob`, `workflow_blob_sha`, `provenance_bytes`, `build_index(base_manifest,
bodies)`, `materialise`, `set_digest`, `load_base_manifest`, `_output_problem`, `fetch_retained_set(fetch,
base_manifest, out)`, `_utc_now`, `_parse_arguments`, `main(argv=None)`. Private helpers outside § Module
design (Agent pick (not a ruling)): `_write_new` (exclusive create), `_require_read`, `_retain_into` (the
reads, index, manifest and digest under the temp sibling; `fetch_retained_set` calls it), `_refuse` (prints
the refusal lines). `fetch_retained_set` and `_retain_into` call `_output_problem`, `workflow_blob_sha`,
`build_index`, `materialise` and `set_digest` by their module-level names, so an in-memory rebinding reaches
them.

## Task 1: ground (`68-02-ground.txt`, exit `GROUND_EXIT=0`)

Start checks: ancestry `1`; commits after PLANS_COMMIT `2`; `SOURCE_AT_P0`; boundaries file 64289 B,
`c6650bc7...a4cf`, count line `== 61` once; transport `47b45c97...e6f0`; backup
`$SCRATCH/68-02-boundaries.before.bytes` sha256 `c6650bc7...a4cf`; porcelain 268; origin/main `ee9aa255...3ede`;
the 3 scripts at their pre-registered digests.

```text
GROUND import_root src
GROUND terminal_state SEALED
GROUND set 97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180
GROUND base_corpus 37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31
GROUND materialised cd3baac804730907ef6acc9455894090d94a837dba2613e5e50eb5a6a1578395
GROUND package 4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee
GROUND terminal a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0
GROUND terminal_manifest 5130103da65b0ed6f152b4c07560b9764cbabf5a132ebb60669b5fd1000cb1f1
GROUND manifest_bytes 5130103da65b0ed6f152b4c07560b9764cbabf5a132ebb60669b5fd1000cb1f1
GROUND ems_commit 1544dc19ba235d732c832d1651895550ed5a265d
GROUND profile 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c
GROUND package_live 1
GROUND terminal_live 1
GROUND set_files 14
GROUND_SAME
```

## Task 2: static (`68-02-static.txt`, final run)

```text
STATIC_CR 0
STATIC_OVER100 0
STATIC_OS_ENVIRON 1
ENVIRON_IN_MAIN 1 1
STATIC_BANS 0
STATIC_BANNED_IMPORTS 0
STATIC_RUFF:
All checks passed!
```

The first static pass found two problems, both fixed in the module before the probe: one line at 102 columns
(the `files = [...]` comprehension in `set_digest`, wrapped), and ruff UP017 on `_utc_now` (Deviation 1).
`PROTECTED_SAME` held. An in-memory check also printed `MATERIALISE_EQUAL True`: the `materialise` source
segment equals the verifier's. It printed `CONSTANTS_EQUAL` too: every transport and retained-format constant
equals its source module's, and `REFUSAL_CODES` is the transport's four codes plus `FETCH_COMMIT_REFUSED`.

## Task 3: probe (`68-02-probe.txt`, exit `PROBE_EXIT=0`; first run, no re-run)

```text
PROBE_IMPORT_ROOT_OK
PROBE_EXIT 0
PROBE_SET 97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180
PROBE_BYTES_EQUAL 14
PROBE_ACCEPTED
PROBE_SIX_GETS
PROBE_SEALED 4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0
PROBE_REFUSAL out_exists FETCH_OUTPUT_EXISTS 0 clean
PROBE_REFUSAL token_absent FETCH_TOKEN_ABSENT 0 clean
PROBE_REFUSAL not_found FETCH_READ_REFUSED 2 clean
PROBE_REFUSAL workflow_zero FETCH_WORKFLOW_BLOB_COUNT 3 clean
PROBE_REFUSAL blob_mismatch FETCH_READ_REFUSED 4 clean
PROBE_NO_TOKEN
PROBE_OK
```

It equals the pre-registered expected probe output exactly, in order. `68-02-probe.txt` sha256
`679869246f13b614797c57d11d0784ab28b7aee98501ca3cc9a7f4630918176d`. Task 3 verify: `os.environ` count `1`,
`../ems` count `0`, `PROTECTED_SAME`.

### `$SCRATCH/68-02-probe.py` (sha256 `c1fa5625f27eaff8abb7862503c0342cd7ebe83169bec41bfe14da4be6fd9315`)

Agent pick (not a ruling): the probe is not an EXACT block (the plan's reason: it imports the module this plan
writes). A `clean` line also requires the refusal's exit value to be `EXIT_REFUSED`, which is stricter than the
plan's wording.

```python
"""68-02 probe: the fetch module over the recorded opener (SC2 ground, R68-01, R68-04, D68-06,
D68-10, D68-11). Writes only under <scratch>/68-02-probe/, which must not exist.
Usage: ./.venv/Scripts/python.exe -B 68-02-probe.py
Installs the netblock before any project import and restores it in `finally`. Agent pick (not a
ruling): not an EXACT block; its expected output is pre-registered in 68-02-PLAN.md instead."""
import contextlib
import hashlib
import io
import json
import os
import sys
import traceback
from pathlib import Path

REPO = Path(r"C:\temp\standars\hayes-verify")
PROBE = Path(__file__).resolve().parent / "68-02-probe"
sys.path[:0] = [str(REPO / "src"), str(REPO / "tests"), str(REPO)]

import aa4_suite_netblock as netblock  # noqa: E402

ORIGINALS = netblock.install_network_block()

import demo1b_recorded_github as double  # noqa: E402
import run_service_retained_stage1 as stage1  # noqa: E402
import test_run_service_entry as entry_tests  # noqa: E402
from test_run_service_authorization import VALID_REQUEST  # noqa: E402
from test_run_service_retained_gates import SIX_RULED_URLS  # noqa: E402

import hayes_verify  # noqa: E402
import hayes_verify.demo3_fixture_run as fixture_run  # noqa: E402
import hayes_verify.run_service_retained as retained  # noqa: E402
import hayes_verify.run_service_store as store  # noqa: E402
from hayes_verify import riskmvp_fetch  # noqa: E402

EXPECTED = [
    "PROBE_IMPORT_ROOT_OK",
    "PROBE_EXIT 0",
    "PROBE_SET 97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180",
    "PROBE_BYTES_EQUAL 14",
    "PROBE_ACCEPTED",
    "PROBE_SIX_GETS",
    "PROBE_SEALED 4c98135dee71616582321a6def7e5aad3d03f5148229898e879b1f7e421a85ee"
    " a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0",
    "PROBE_REFUSAL out_exists FETCH_OUTPUT_EXISTS 0 clean",
    "PROBE_REFUSAL token_absent FETCH_TOKEN_ABSENT 0 clean",
    "PROBE_REFUSAL not_found FETCH_READ_REFUSED 2 clean",
    "PROBE_REFUSAL workflow_zero FETCH_WORKFLOW_BLOB_COUNT 3 clean",
    "PROBE_REFUSAL blob_mismatch FETCH_READ_REFUSED 4 clean",
    "PROBE_NO_TOKEN",
]

TOKEN = double.SYNTHETIC_CLASSIC_TOKEN
STATE = {"factory": None, "opener": None}
REAL_MAKE_FETCH = riskmvp_fetch.make_fetch
OUTPUTS: list[str] = []
LINES: list[str] = []


def emit(line: str) -> None:
    LINES.append(line)
    print(line, flush=True)


def wrapped_make_fetch(*, token_provider, clock, opener=None):
    assert opener is None, "main() chose an opener"
    recorded = STATE["factory"]()
    STATE["opener"] = recorded
    return REAL_MAKE_FETCH(token_provider=token_provider, clock=double.fixed_clock, opener=recorded)


def run_main(out: Path, factory) -> tuple[int, list[str], int]:
    STATE["factory"] = factory
    STATE["opener"] = None
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        code = riskmvp_fetch.main(["--out", str(out), "--fixture-dir", str(stage1.BASE_DIRECTORY)])
    text = captured.getvalue()
    OUTPUTS.append(text)
    count = 0 if STATE["opener"] is None else len(STATE["opener"].requests)
    return code, text.splitlines(), count


def files_of(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def refusal_case(name: str, factory, prepare=None) -> None:
    parent = PROBE / ("r_" + name)
    parent.mkdir()
    out = parent / "out"
    if prepare is not None:
        prepare(out)
    before = sorted(child.name for child in parent.iterdir())
    code, lines, count = run_main(out, factory)
    after = sorted(child.name for child in parent.iterdir())
    refusal = lines[0].removeprefix("refusal: ") if lines else "NO_OUTPUT"
    clean = "clean" if before == after and code == riskmvp_fetch.EXIT_REFUSED else "DIRTY"
    emit(f"PROBE_REFUSAL {name} {refusal} {count} {clean}")


def corpus_without_workflow() -> dict:
    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        body = entry["body"]
        if isinstance(body, dict) and isinstance(body.get("tree"), list):
            body["tree"] = [
                item for item in body["tree"] if not item["path"].startswith(".github/workflows/")
                or item["type"] != "blob"
            ]
    return corpus


def corpus_with_altered_blob() -> dict:
    corpus = double.deep_copy_corpus()
    for entry in corpus["responses"]:
        if entry["url"].endswith("/git/blobs/" + double.CI_BLOB_SHA):
            content = entry["body"]["content"]
            first = "B" if content[0] == "A" else "A"
            entry["body"]["content"] = first + content[1:]
    return corpus


def main() -> int:
    PROBE.mkdir()
    under_src = Path(hayes_verify.__file__).resolve().is_relative_to(REPO / "src")
    under_src = under_src and Path(riskmvp_fetch.__file__).resolve().is_relative_to(REPO / "src")
    emit("PROBE_IMPORT_ROOT_OK" if under_src else f"PROBE_IMPORT_ROOT {hayes_verify.__file__}")
    os.environ[riskmvp_fetch.TOKEN_ENV_VAR_NAME] = TOKEN
    riskmvp_fetch.make_fetch = wrapped_make_fetch
    base = fixture_run.load_fixture(stage1.BASE_DIRECTORY)

    (PROBE / "success").mkdir()
    out = PROBE / "success" / "out"
    code, lines, _count = run_main(out, double.RecordedOpener)
    emit(f"PROBE_EXIT {code}")
    printed = lines[1].removeprefix("retained_set_sha256: ") if len(lines) == 2 else None
    computed = retained.retained_set_sha256(out)
    shape_ok = len(lines) == 2 and lines[0] == f"retained_set_directory: {out}"
    emit(f"PROBE_SET {computed}" if shape_ok and printed == computed else f"PROBE_SET_BAD {lines}")
    built = stage1.build_retained_set(PROBE / "stage1" / "set")
    mine, theirs = files_of(out), files_of(built["root"])
    emit(f"PROBE_BYTES_EQUAL {len(mine)}" if mine == theirs else "PROBE_BYTES_DIFFER")
    retained.verify_retained_set(out, base)
    problem = retained.acceptance_problem(out, base, VALID_REQUEST)
    emit("PROBE_ACCEPTED" if problem is None else f"PROBE_NOT_ACCEPTED {problem}")
    requests = list(STATE["opener"].requests)
    six = [("GET", url, "Bearer " + TOKEN) for url in SIX_RULED_URLS]
    emit("PROBE_SIX_GETS" if requests == six else f"PROBE_REQUESTS {len(requests)}")

    (PROBE / "case").mkdir()
    store_root, repository_root = entry_tests._case(PROBE / "case")
    envelope = entry_tests._run(store_root, repository_root, retained_set_directory=out)
    roots = {"store_root": store_root, "repository_root": repository_root}
    package, terminal_bytes = store.read_sealed_files(run_id=envelope["run_id"], **roots)
    if envelope["terminal_state"] == "SEALED" and package is not None:
        emit(f"PROBE_SEALED {sha(package)} {sha(terminal_bytes)}")
    else:
        emit(f"PROBE_NOT_SEALED {json.dumps(envelope, sort_keys=True)}")

    refusal_case(
        "out_exists",
        double.RecordedOpener,
        lambda path: (path.mkdir(), (path / "keep.txt").write_bytes(b"keep\n")),
    )
    del os.environ[riskmvp_fetch.TOKEN_ENV_VAR_NAME]
    refusal_case("token_absent", double.RecordedOpener)
    os.environ[riskmvp_fetch.TOKEN_ENV_VAR_NAME] = TOKEN
    commit = riskmvp_fetch.commit_url(commit_sha=riskmvp_fetch.COMMIT_SHA)
    not_found = riskmvp_fetch.RawReply(status=404, headers=(), body=b"{}", error=None)
    refusal_case("not_found", lambda: double.RecordedOpener(overrides={commit: not_found}))
    refusal_case("workflow_zero", lambda: double.RecordedOpener(corpus_without_workflow()))
    refusal_case("blob_mismatch", lambda: double.RecordedOpener(corpus_with_altered_blob()))
    emit("PROBE_NO_TOKEN" if not any(TOKEN in text for text in OUTPUTS) else "PROBE_TOKEN_SEEN")

    if LINES == EXPECTED:
        print("PROBE_OK")
        return 0
    print("PROBE_DIFFERS", [i for i, (a, b) in enumerate(zip(LINES, EXPECTED)) if a != b])
    return 1


if __name__ == "__main__":
    try:
        try:
            status = main()
        except Exception:  # noqa: BLE001 -- the probe reports, never hides
            traceback.print_exc(file=sys.stdout)
            status = 1
        finally:
            os.environ.pop(riskmvp_fetch.TOKEN_ENV_VAR_NAME, None)
            riskmvp_fetch.make_fetch = REAL_MAKE_FETCH
    finally:
        netblock.restore_network_block(ORIGINALS)
    sys.exit(status)
```

## Task 4: tripwire, gates, lint, C68-M

- `$SCRATCH/68-02-tripwire.py` sha256 `c2ef34111e5e20a4bbeff6946f92662683607467201d469009af72b077eb9070`
  (extracted with the 68 § Common EXTRACT command).
- dry: `PAIR 1 OK`, `PAIR 2 OK`, `PAIR 3 OK`, `TRIPWIRE_OK`; file unchanged (`c6650bc7...a4cf`).
- write: `PAIR 1 OK`, `PAIR 2 OK`, `PAIR 3 OK`, `WROTE 64604 6a7c12e7f9a8479330e66df56594be7a7f76f680a995649a9e4b87aefe0dfafa`, `TRIPWIRE_OK`;
  `assert len(outside) == 62` count `1`; `"riskmvp_fetch.py",` count `1`; lines over 100 columns `0`.
- BANS (`68-02-bans.txt`): `0`.
- Gates, pre-commit (`68-02-gates.txt`; nine files): `PYTEST_EXIT=0`, FAILED/ERROR count `0`, `185 passed in 36.36s`.
- DEMO-0 pair (`68-02-demo0.txt`): `PYTEST_EXIT=0`, FAILED/ERROR count `0`, `71 passed in 31.06s`.
- Lint (`68-02-lint.txt`, the two edited files only, no `--fix`): `All checks passed!`.
- C68-M `75e438a280b14509a96258ea273648be023eadd7`: `A src/hayes_verify/riskmvp_fetch.py`,
  `M tests/test_demo1a_profile_boundaries.py`; commits after PLANS_COMMIT `3`.
- Post-commit (`68-02-post.txt`: the whole boundaries file + the 3 named nodes): `PYTEST_EXIT=0`, FAILED/ERROR
  count `0`, `26 passed in 4.55s`.

Every pytest ran in the background with `-p tests.aa4_suite_netblock`, after a process check printed `0`, one at
a time, with no `--basetemp`.

## Scripts and delta checks

- `68-02-ground.py` sha256 `2f54215b40b02376a35091fe4369ab4e8793ca6122b4dc652bc67791d37d311a`;
  `68-02-tripwire.py` `c2ef34111e5e20a4bbeff6946f92662683607467201d469009af72b077eb9070`; `68-02-probe.py`
  `c1fa5625f27eaff8abb7862503c0342cd7ebe83169bec41bfe14da4be6fd9315`. `../ems` count over every
  `$SCRATCH/68-02-*.py`: `0`.
- Porcelain: 268 before, 268 after, `PORC_SAME`. `REFS_SAME` (origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`).
  `SCRIPTS_SAME`: the 3 scripts at `e1e108e6...4ff4`, `073dcb9f...02e4`, `9702c88f...942a`. The snapshot file also
  holds the whole `scripts/` porcelain listing, a superset of the 3 lines.
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py` (its
  porcelain line is unchanged).
- `PROTECTED_SAME` since P0: pyproject.toml, .gitignore, the DEMO-1B transport, every `run_service_*.py`, both
  goldens. Also unchanged: the stage-1 driver, the recorded-opener helper and `tests/fixtures` (Tasks 2 and 3).
- CHECK66: `PLANS 40` / `PROBLEMS 0`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched. No gsd-sdk tracking helper was used.

## Agent picks (each: Agent pick (not a ruling))

- Agent pick (not a ruling): the token variable name `HAYES_FETCH_GITHUB_TOKEN` (D68-09 named only the need for a new name).
- Agent pick (not a ruling): every `FETCH_*` refusal-code name, including `FETCH_COMMIT_REFUSED`.
- Agent pick (not a ruling): the exit values `EXIT_OK = 0`, `EXIT_USAGE = 2`, `EXIT_REFUSED = 3`. `FETCH_FAILED` also exits `EXIT_REFUSED`.
- Agent pick (not a ruling): `TEMP_SUFFIX = ".partial"`.
- Agent pick (not a ruling): the output line format: `retained_set_directory: <out>` and `retained_set_sha256: <hex>`; `refusal: <CODE>` and `detail: <text>`.
- Agent pick (not a ruling): the wording of the Phase 68 tripwire docstring paragraph (the plan's `tw-1-new` text, applied verbatim).
- Agent pick (not a ruling): the probe is not an EXACT block.
- Agent pick (not a ruling): the details § Module design leaves open:
  - `_output_problem` tests `FETCH_OUTPUT_EXISTS` first, then `FETCH_OUTPUT_REFUSED`, in the plan's listed order.
  - The refusal detail strings are fixed phrases: "not an absolute directory", "manifest unreadable", "not the expected corpus", "<record> not <slot>", "temp sibling", "rename", "MalformedBody: blob is not UTF-8".
  - `FETCH_REQUEST_REFUSED`'s detail is `<code> <method> <url>`. `FETCH_TOKEN_REFUSED`'s detail is the precondition message, a fixed string that never holds the token.
  - `load_base_manifest` maps `OSError`, `ValueError`, `TypeError`, `KeyError` and `AttributeError` to `FETCH_FIXTURE_REFUSED`.
  - `_commit_is_pinned` tests `RULED_URL_PATTERNS[1].fullmatch(url)`, then the last path segment against `COMMIT_SHA`.
  - Cleanup is a `finally` that removes the temp sibling whenever it still exists, using `shutil.rmtree(..., ignore_errors=True)`. After a successful rename it no longer exists.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] ruff UP017 on the plan's `timezone.utc`**
- **Found during:** Task 2 static checks.
- **Issue:** § Module design fixes the import `from datetime import datetime, timezone` and the body
  `datetime.now(timezone.utc).strftime(...)`. Ruff's UP017 flags that body, and red lint is a STOP.
- **Fix:** `# noqa: UP017` on that one line. The plan's exact import list and `_utc_now` text are otherwise
  kept, so a 68-03 import-allowlist test written from § Module design still holds. The other way out was
  `from datetime import UTC`. It would have changed the plan's import list, so it was not taken.
  Agent pick (not a ruling).
- **Files modified:** src/hayes_verify/riskmvp_fetch.py (before C68-M). **Commit:** 75e438a280.

**2. [Rule 1 - Line length] one 102-column line in `set_digest`**
- Found by the Task 2 line check and wrapped before the probe. It is inside C68-M.

No STOP condition was met. Every pre-registered figure held, no transport gap arose, no forbidden import was
needed, no gate or lint was red and no golden or protected file moved. No hand-revert was used.

## Known Stubs

None.

## Threat Flags

None beyond the plan's register: the module's network surface (`_urllib_open`) and its environment read are
T-68-02-01/04/05/11.

## Self-Check: PASSED

- `src/hayes_verify/riskmvp_fetch.py` exists at C68-M `75e438a280`. The commit exists, with name-status exactly
  the two paths.
- The scratch outputs (`68-02-ground.txt`, `68-02-static.txt`, `68-02-probe.txt`, `68-02-gates.txt`,
  `68-02-demo0.txt`, `68-02-post.txt`, `68-02-lint.txt`) and their exit files are present.
