"""Plan 64-03 (WOUT-01, D64-02, D64-03): the run-service output regenerator and its tests.

What this proves. Every candidate output of Phase 64 -- the run-service package golden at its
R64-01 path, `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, and 48 inline digest and length
constants in twelve run-service test modules, plus the R64-01 `PACKAGE_GOLDEN_PATH` re-point --
is produced by driving `hayes_verify.run_service_entry.run` (or its `main`) offline, in fixture
mode, through the test-side scenario builders of the module that asserts it (D64-02). No value is
read from a failing assertion, from an asserting helper or from a site constant (AST-checked).
Every edit is made by site identity (path, line, old line) over the bytes pinned at START_COMMIT
(E63), never by a global replace (D64-01, Pitfall 2). Two regenerations are byte-identical, and
every candidate path in the tree equals the E63 bytes plus exactly the edits of the ids the
committed `64-WOUT-RULINGS.md` admits, for any admitted subset (D64-03). A child process that
serves the helper modules from their E63 bytes, and again from their all-edits-applied bytes,
regenerates the same values (W-A).

What this does not prove. It rules on nothing: which outputs change is the developer's per-file
ruling (64-06), and `--apply` writes only paths whose id the committed record admits (D64-07). It
attributes no value beyond naming its producer (D64-06 belongs to 64-04 and 64-05), and it does
not run the carried red nodes.

Generation 2 (Phase 67, R67-06, D67-07). The Phase 64 expected tree is frozen from its committed
table: the E63 bytes plus each admitted Phase 64 id's recorded edit, each whole output the
committed blob whose sha256 the table records, never the fresh run. That tree is carried through
`ADMISSION_CHAIN`, then through the Phase 67 ids the committed `67-WOUT-RULINGS.md` admits, whose
edits `67-WOUT-EDITS.json` records against START_COMMIT_67 and a fresh regeneration must
reproduce. `--emit67` writes that table (the only path it writes in the repository) and
`--apply67` writes only admitted Phase 67 ids. `64-WOUT-EDITS.json` is read only.

Generation 2, producer half (67-09, R67-06 "No value is typed by hand"). Every derived literal of
67-PREREG.md § Derived literals that the re-pin moves (the run ids, the clean manifest sha, the
terminal unit test's sealed-record digest and the crash matrix's other terminal-record digests)
is a `DERIVED_67` site in OUTPUTS_67, identified by its value at START_COMMIT_67 plus its 1-based
position among equal lines. Each takes its new value from a `_p67_*` producer that rebuilds the
asserting test's scenario through that module's own builders; none reads a site constant
(AST-checked). The four modules that gain sites only here are candidate paths from START_COMMIT_67.

Generation 3, first half (Phase 69, P69-A1, DOUT-01). After C69-L every fresh regeneration carries
the terminal record's synthetic-controls label, so a fresh run no longer reproduces the Phase 67
edits. The Phase 67 step is therefore frozen from its committed record: `frozen_67_step` accepts
each admitted Phase 67 id's path only at the (length, sha256) its ruled question was shown
(`committed_ruled_67()`, CR67-01), and it never regenerates (AST-checked). A test that still
compares a Phase 67 table or plan with a regeneration takes it from `_pre_label_regeneration`: the
regeneration with the label disarmed in memory (the START_COMMIT_67 behaviour of
`TERMINAL_FIELDS`, `terminal_record_for` and `_scalars_ok`). No Phase 67 id, ruling or
ADMISSION_CHAIN row changes.

Generation 3, second half (Phase 69, P69-A1, DOUT-01). The label moves every terminal-record
digest and length site (69-PREREG.md § Moved sites). OUTPUTS_69 is those generation-1 and
generation-2 sites, re-keyed at START_COMMIT_69 by their line after Phase 67 (`rekey_sites` for
the generation-1 sites), plus TERMINAL_GOLDEN whole; each new value comes from the producer that
already regenerates it, never from a site constant (AST-checked). A test asserts the set against
the sha256-pinned record. `--emit69` writes `69-WOUT-EDITS.json` (the only path it writes in the
repository); the committed `69-WOUT-RULINGS.md` admits Phase 69 ids, each bound to the after-bytes
its packet question showed (CR67-01), and `--apply69` writes only those. The tree gate runs the
chain, the frozen Phase 67 step, then the Phase 69 step. With no Phase 69 record committed
nothing is admitted; a Stop, a malformed heading or a Keep old whose path the tree has changed
halts.

Generation 3, gap closure (69-14, R69-05, R69-06). `frozen_67_step` reads each admitted Phase 67
path at its START_COMMIT_69 bytes (the frozen Phase 67 tree), never the working tree; the tree is
still compared by the gate's output comparison, so after `--apply69` a moved path must hold its
Phase 69 after and every other Phase 67 path its ruled Phase 67 after. The three R69-03 HAND lines
of `tests/test_run_service_terminal.py` are the named overlay `HAND_OVERLAY_69`, carried by that
file's Phase 69 question and applied with its edits, so the question shows one complete after-file
and `--apply69` writes it. The tests that read the working tree as the Phase 67 after read the
START_COMMIT_69 bytes.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_ems_v2_output_regen.py
    ./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --out <dir>
    ./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --apply <ID>...
    ./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --emit67
    ./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --apply67 <ID>...
    ./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --emit69
    ./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --apply69 <ID>...
Both directories must lie outside the repository (`main` refuses either inside it, exit 2). Run
as a script, the tests directory is the script's own directory, first on `sys.path`, the way the
sibling modules expect.
"""

from __future__ import annotations

import ast
import contextlib
import copy
import functools
import hashlib
import io
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Final, NamedTuple

import pytest
import run_service_retained_stage1 as stage1
import test_run_service_command as command_tests
import test_run_service_crash_matrix as crash_tests
import test_run_service_identity as identity_tests
import test_run_service_resume as resume_tests
import test_run_service_retained_entry as retained_entry_tests
import test_run_service_retained_gaps_two as gaps_two_tests
import test_run_service_retained_recovery as recovery_tests
import test_run_service_store_sealed as store_sealed_tests
import test_run_service_terminal as terminal_tests
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import HAYES_COMMIT, _case, _records, _run

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_retained as retained
from hayes_verify import run_service_terminal as terminal

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
START_COMMIT: Final[str] = "11d7e413cdd885ed86df900cbd28d2a0c5b902cb"
PH64: Final[str] = (
    ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
)
RULINGS_RECORD: Final[str] = PH64 + "/64-WOUT-RULINGS.md"
EDITS_TABLE: Final[str] = PH64 + "/64-WOUT-EDITS.json"
# R67-06 (D67-07) generation 2: the Phase 67 start commit (the 67-08 plan base), its rulings
# record and its edits table. 64-WOUT-EDITS.json is read only.
START_COMMIT_67: Final[str] = "47de79251a061e1d98b2b797a1247b1843721f37"
PH67: Final[str] = ".planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs"
RULINGS_RECORD_67: Final[str] = PH67 + "/67-WOUT-RULINGS.md"
EDITS_TABLE_67: Final[str] = PH67 + "/67-WOUT-EDITS.json"
# X67-17 / X67-18: the ids whose CP3 question is asked again. Their sections in RULINGS_RECORD_67
# never admit; only the committed re-ask record RULINGS_REASK_67 rules them, and it must cite the
# sha256 of the committed packet addendum PACKET_REASK_67 on its one REASK_PACKET_LINE.
REASK_IDS_67: Final[frozenset[str]] = frozenset({"X13"})
RULINGS_REASK_67: Final[str] = PH67 + "/67-WOUT-RULINGS-X13R.md"
PACKET_REASK_67: Final[str] = PH67 + "/67-WOUT-PACKET-X13R.md"
REASK_PACKET_LINE: Final[str] = "**Packet addendum sha256:** "
# CR67-01 (X67-23): the packet whose per-section `- After:` line each ruled question was shown.
PACKET_67: Final[str] = PH67 + "/67-WOUT-PACKET.md"
AFTER_LINE_67: Final[str] = r"^- After: ([0-9]+) B, sha256 `([0-9a-f]{64})`\.$"
QUESTION_LINE_67: Final[str] = "**Question as asked (verbatim):** "
HEX64_67: Final[str] = r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])"
# P69-A1 (DOUT-01) generation 3: the Phase 69 start commit (the 69-05 plan base, the commit
# after 69-04's summary), its rulings record, edits table and per-file packet.
START_COMMIT_69: Final[str] = "94b96d5f9dd040d20ccb84222dcdba66f672aeaf"
PH69: Final[str] = (
    ".planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go"
)
RULINGS_RECORD_69: Final[str] = PH69 + "/69-WOUT-RULINGS.md"
EDITS_TABLE_69: Final[str] = PH69 + "/69-WOUT-EDITS.json"
PACKET_69: Final[str] = PH69 + "/69-WOUT-PACKET.md"
NEWGOLD: Final[str] = "docs/ems_v2/ems_v2_run_service_package_golden.json"
TERMINAL_GOLDEN: Final[str] = "docs/run_service/TERMINAL_RECORD_GOLDEN.json"
NETBLOCK_FLAG: Final[str] = "_hayes_verify_aa4_netblock_installed"

ENTRY: Final[str] = "tests/test_run_service_entry.py"
REPLAY: Final[str] = "tests/test_run_service_replay.py"
RESUME: Final[str] = "tests/test_run_service_resume.py"
GAPS: Final[str] = "tests/test_run_service_retained_gaps.py"
CRASH: Final[str] = "tests/test_run_service_crash_matrix.py"
SEAL: Final[str] = "tests/test_run_service_retained_seal.py"
COMMAND: Final[str] = "tests/test_run_service_command.py"
RECOVERY: Final[str] = "tests/test_run_service_retained_recovery.py"
RETAINED_ENTRY: Final[str] = "tests/test_run_service_retained_entry.py"
DUPLICATE: Final[str] = "tests/test_run_service_duplicate.py"
LEDGER: Final[str] = "tests/test_run_service_ledger.py"
GAPS_TWO: Final[str] = "tests/test_run_service_retained_gaps_two.py"
ENTRY_SOURCES: Final[str] = "tests/test_run_service_entry_sources.py"
# 67-09: the four modules whose only sites are generation-2 derived literals.
IDENTITY: Final[str] = "tests/test_run_service_identity.py"
SINGLE_USE: Final[str] = "tests/test_run_service_single_use.py"
STORE_SEALED: Final[str] = "tests/test_run_service_store_sealed.py"
TERMINAL_TESTS: Final[str] = "tests/test_run_service_terminal.py"
# D65.1-01 / R65-E1: later ruled admissions to candidate paths, one row per ruled commit, oldest
# first; each future ruled edit of a candidate path adds one row and cites its ruling. A row is
# (path, full commit hash, ruling id); its parent's bytes must be the bytes before it.
ADMISSION_CHAIN: Final[tuple[tuple[str, str, str], ...]] = (
    (CRASH, "edc3132a4cf3f72e786fcfb09cc9fa42fb83ed9e", "R65-01"),
    # R65.1-E4 (D65.1-02, R65.1-01): the ledger's whole-file handler-count pin, 4 -> 5.
    (LEDGER, "7b4c3b05abb24539656150b2b04368e49e11abd2", "R65.1-E4"),
    # R67-03 (SC3, D67-04): 67-07's hand edit of the entry-sources seam module (C67-T).
    (ENTRY_SOURCES, "2df4ee02fc04ecf97077fd3e32cb17fee1e8fe35", "R67-03"),
)
# R92-S2 / D92-02: ruled edits of a candidate path made after the Phase 69 step, one row per
# ruled commit. A row is (path, full commit hash, ruling id); the tree holding the row commit's
# bytes is read as the row's parent bytes, so it must equal the Phase 69 tree.
POST_69_CHAIN: Final[tuple[tuple[str, str, str], ...]] = (
    (CRASH, "7b85162a2df4adaf3763783783099498caa80c93", "R92-02"),
)
# CR651-W1: the rulings file in which each ADMISSION_CHAIN ruling id must be a `##`/`###`
# heading (read at HEAD); a new row adds its ruling here.
RULING_FILES: Final[dict[str, str]] = {
    "R65-01": (
        ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
        "/65-PLAN-RULINGS.md"
    ),
    "R65.1-E4": (
        ".planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-RULINGS-EXECUTE.md"
    ),
    "R67-03": PH67 + "/67-PLAN-RULINGS.md",
    "R92-02": (
        ".planning/phases/92-address-tech-debt-v8-0-carried-findings" "/92-RULINGS.md"
    ),
}

# The 22 question ids in the 64-01 § Common order, their kinds, closed label sets, admitting label.
QUESTION_KINDS: Final[dict[str, str]] = {
    **{f"W{k:02d}": "file" for k in range(1, 15)},
    "P01": "packet",
    **{f"N{k:02d}": "node" for k in range(1, 8)},
}
CLOSED_LABELS: Final[dict[str, tuple[str, ...]]] = {
    "file": ("Accept", "Keep old", "Stop"),
    "packet": ("Keep old", "Stop"),
    "node": ("Rewrite", "Keep red", "Stop"),
}
ADMITTING: Final[dict[str, str | None]] = {"file": "Accept", "packet": None, "node": "Rewrite"}
SELECTED: Final[str] = "**Option selected (verbatim):** "
NOT_RULED: Final[str] = "Not ruled."
RECOMMENDED: Final[str] = " (Recommended)"

# The old literals at START_COMMIT (64-RESEARCH.md § Per-file map).
_L991: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
_L948: Final[str] = "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3"
_L89C: Final[str] = "89c5f65245c95daa83e420639907a7a76251e2ce0bced042bda7b24a3fc449d6"
_L09F: Final[str] = "09f4517152e8dbb9df7148d5e07fc5ce821edc8ae33aefcdd2c9d7f8f8558bc5"
_LDF4: Final[str] = "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe"
_L106: Final[str] = "106ffe0c8923c26cde01388bc65d47f1a5d29cb2d2c176e708086a3482a18516"
_L41E: Final[str] = "41e0e0e0280e6ea6d9d035f7843fa3a79d0a1df656f53681b9d8902a85479ed0"
_L17F: Final[str] = "17f6aa3bfce6bc6dd5fb420acb3af33d8c27a3ebe37fad6436058372394b2829"
_LLEN: Final[str] = "9862"
_Q4: Final[str] = '    "'
_Q8: Final[str] = '        "'
_Q16: Final[str] = " " * 16 + '"'
_E: Final[str] = '"'
_EC: Final[str] = '",'
_TS: Final[str] = 'TERMINAL_SHA256: Final[str] = "'
_TL: Final[str] = "TERMINAL_LENGTH: Final[int] = "
_PS: Final[str] = 'PACKAGE_SHA256: Final[str] = "'
_BS: Final[str] = 'BASE_PACKAGE_SHA256: Final[str] = "'
_REPOINT_OLD: Final[str] = (
    'PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.json"'
)
REPOINT_NEW: Final[str] = (
    'PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"'
)
_DUP_TEST: Final[str] = "test_a_duplicate_of_a_sealed_run_returns_the_existing_record"
_CMD_TEST: Final[str] = "test_every_command_outcome_prints_one_json_envelope"
_REL_TEST: Final[str] = "test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing"
_LEDGER_TEST: Final[str] = "test_a_run_publishes_its_ledger_record_before_consumed"
_REPLAY_TEST: Final[str] = "test_the_sealed_replay_bound_file_check_is_load_bearing"


class Site(NamedTuple):
    """One constant site: the old line at START_COMMIT is `prefix + literal + suffix`."""

    qid: str
    path: str
    line: int
    constant: str
    prefix: str
    literal: str | None
    suffix: str
    producer: str | None
    key: str | None

    @property
    def old(self) -> str:
        return self.prefix + (self.literal or "") + self.suffix


_X = "extra_next_"
OUTPUTS: Final[tuple[Site, ...]] = (
    Site("W03", ENTRY, 56, "PACKAGE_GOLDEN_PATH", _REPOINT_OLD, None, "", None, None),
    Site("W03", ENTRY, 66, "TERMINAL_SHA256", _TS, _L991, _E, "clean_run", "terminal_sha256"),
    Site("W03", ENTRY, 67, "TERMINAL_LENGTH", _TL, _LLEN, "", "clean_run", "terminal_length"),
    Site(
        "W03",
        ENTRY,
        912,
        "A2_PACKAGE_SHA256",
        'A2_PACKAGE_SHA256: Final[str] = "',
        _L17F,
        _E,
        "entry_a2",
        "package_sha256",
    ),
    Site(
        "W03", ENTRY, 917, "DISARMED_PACKAGE_SHA256", _Q4, _L09F, _E, "entry_disarmed",
        "package_sha256",
    ),
    Site("W04", REPLAY, 61, "TERMINAL_LENGTH", _TL, _LLEN, "", "clean_run", "terminal_length"),
    Site("W04", REPLAY, 62, "TERMINAL_SHA256", _TS, _L991, _E, "clean_run", "terminal_sha256"),
    Site("W04", REPLAY, 64, "PACKAGE_SHA256", _PS, _L948, _E, "clean_run", "package_sha256"),
    Site(
        "W04", REPLAY, 523, _REPLAY_TEST, _Q8, _L09F, _E, "replay_disarmed", "package_sha256"
    ),
    Site("W05", RESUME, 82, "TERMINAL_SHA256", _TS, _L991, _E, "resume_finish", "terminal_sha256"),
    Site("W05", RESUME, 83, "PACKAGE_SHA256", _PS, _L948, _E, "resume_verify", "package_sha256"),
    Site(
        "W06", GAPS, 80, "RETAINED_PACKAGE_SHA256", _Q4, _L89C, _E, "retained_alias_disarmed",
        "package_sha256",
    ),
    Site("W07", CRASH, 456, "TERMINAL_SHA256", _TS, _L991, _E, "crash_row_20", "terminal_sha256"),
    Site(
        "W07", CRASH, 1567, "VERIFY_TERMINAL_SHA256", _Q4, _LDF4, _E, "verify_seal",
        "terminal_sha256",
    ),
    Site(
        "W07", CRASH, 1571, "VERIFY_RESEALED_SHA256", _Q4, _L106, _E, "verify_row_41",
        "terminal_sha256",
    ),
    Site(
        "W07", CRASH, 1574, "VERIFY_PACKAGE_SHA256", _Q4, _L948, _E, "verify_seal",
        "package_sha256",
    ),
    Site("W07", CRASH, 1967, "SEAL_ENVELOPES", _Q8, _L991, _EC, "seal_finish", "terminal_sha256"),
    Site("W07", CRASH, 1968, "SEAL_ENVELOPES", _Q8, _L948, _EC, "seal_finish", "package_sha256"),
    Site(
        "W07", CRASH, 3891, "EXTRA_SEAL_ENVELOPES", _Q8, _LDF4, _EC, "extra_resume_seal",
        "terminal_sha256",
    ),
    Site(
        "W07", CRASH, 3892, "EXTRA_SEAL_ENVELOPES", _Q8, _L948, _EC, "extra_resume_seal",
        "package_sha256",
    ),
    Site("W07", CRASH, 3959, "EXTRA_SEAL_NEXT", _Q8, _L106, _EC, _X + "83", "terminal_sha256"),
    Site("W07", CRASH, 3960, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "83", "package_sha256"),
    Site("W07", CRASH, 3986, "EXTRA_SEAL_NEXT", _Q8, _L106, _EC, _X + "87", "terminal_sha256"),
    Site("W07", CRASH, 3987, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "87", "package_sha256"),
    Site("W07", CRASH, 4040, "EXTRA_SEAL_NEXT", _Q8, _L106, _EC, _X + "96", "terminal_sha256"),
    Site("W07", CRASH, 4041, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "96", "package_sha256"),
    Site("W07", CRASH, 4046, "EXTRA_SEAL_NEXT", _Q8, _L106, _EC, _X + "97", "terminal_sha256"),
    Site("W07", CRASH, 4047, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "97", "package_sha256"),
    Site("W07", CRASH, 4052, "EXTRA_SEAL_NEXT", _Q8, _LDF4, _EC, _X + "98", "terminal_sha256"),
    Site("W07", CRASH, 4053, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "98", "package_sha256"),
    Site("W07", CRASH, 4058, "EXTRA_SEAL_NEXT", _Q8, _LDF4, _EC, _X + "99", "terminal_sha256"),
    Site("W07", CRASH, 4059, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "99", "package_sha256"),
    Site("W07", CRASH, 4064, "EXTRA_SEAL_NEXT", _Q8, _LDF4, _EC, _X + "100", "terminal_sha256"),
    Site("W07", CRASH, 4065, "EXTRA_SEAL_NEXT", _Q8, _L948, _EC, _X + "100", "package_sha256"),
    Site(
        "W08", SEAL, 54, "RETAINED_PACKAGE_SHA256", _Q4, _L89C, _E, "retained_outer_disarmed",
        "package_sha256",
    ),
    Site(
        "W08", SEAL, 56, "BASE_PACKAGE_SHA256", _BS, _L948, _E, "clean_document",
        "package_sha256",
    ),
    Site(
        "W08", SEAL, 58, "FIXTURE_ONLY_TERMINAL_SHA256", _Q4, _L991, _E, "clean_run",
        "terminal_sha256",
    ),
    Site("W09", COMMAND, 527, _CMD_TEST, _Q16, _L991, _E, "command_sealed", "terminal_sha256"),
    Site("W09", COMMAND, 530, _CMD_TEST, _Q16, _L948, _E, "command_sealed", "package_sha256"),
    Site(
        "W09", COMMAND, 761, "DISARMED_PACKAGE_SHA256", _Q4, _L09F, _E, "command_disarmed",
        "package_sha256",
    ),
    Site("W09", COMMAND, 1226, _REL_TEST, _Q8, _L991, _E, "command_relative", "terminal_sha256"),
    Site("W09", COMMAND, 1229, _REL_TEST, _Q8, _L948, _E, "command_relative", "package_sha256"),
    Site(
        "W10", RECOVERY, 55, "RETAINED_PACKAGE_SHA256", _Q4, _L89C, _E, "retained_resumed",
        "package_sha256",
    ),
    Site(
        "W11", RETAINED_ENTRY, 59, "RETAINED_PACKAGE_SHA256", _Q4, _L89C, _E, "retained_run",
        "package_sha256",
    ),
    Site(
        "W11", RETAINED_ENTRY, 61, "BASE_PACKAGE_SHA256", _BS, _L948, _E,
        "retained_stage_two_disarmed", "package_sha256",
    ),
    Site("W12", DUPLICATE, 179, _DUP_TEST, _Q8, _L991, _E, "duplicate_sealed", "terminal_sha256"),
    Site("W12", DUPLICATE, 184, _DUP_TEST, _Q8, _L948, _E, "duplicate_sealed", "package_sha256"),
    Site("W13", LEDGER, 496, _LEDGER_TEST, _Q8, _L991, _E, "clean_run", "terminal_sha256"),
    Site(
        "W14", GAPS_TWO, 63, "RETAINED_VARIANT_PACKAGE", _Q4, _L41E, _E,
        "retained_variant_disarmed", "package_sha256",
    ),
)
# The two whole-file outputs: id, path, producer, value key.
WHOLE_OUTPUTS: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("W01", NEWGOLD, "clean_run", "package"),
    ("W02", TERMINAL_GOLDEN, "clean_run", "terminal"),
)
_WHOLE_OWNER: Final[dict[str, str]] = {path: qid for qid, path, _p, _k in WHOLE_OUTPUTS}
# Same literal, different meaning (64-RESEARCH.md): never a generation-1 site. 67-09 admits one
# line of test_run_service_terminal.py, its SEALED_RECORD_SHA256 (a DERIVED_67 site).
SAME_LITERAL_EXCLUDED: Final[tuple[str, ...]] = (
    "tests/test_run_service_retained.py",
    "tests/test_run_service_terminal.py",
    "tests/test_demo3_run_request.py",
)
# W-A: the 13 run-service candidate test modules (W03..W14 and the N02..N05 seam module).
HELPER_SOURCE_MODULES: Final[tuple[str, ...]] = (
    "test_run_service_command",
    "test_run_service_crash_matrix",
    "test_run_service_duplicate",
    "test_run_service_entry",
    "test_run_service_entry_sources",
    "test_run_service_ledger",
    "test_run_service_replay",
    "test_run_service_resume",
    "test_run_service_retained_entry",
    "test_run_service_retained_gaps",
    "test_run_service_retained_gaps_two",
    "test_run_service_retained_recovery",
    "test_run_service_retained_seal",
)
EXTRA_NEXT_ROWS: Final[tuple[int, ...]] = (83, 87, 96, 97, 98, 99, 100)


class SiteMismatch(ValueError):
    """An edit whose `old` is not at its `line` in the bytes it is applied to, or overlapping."""


class NoOpEdit(ValueError):
    """An edits-table entry that changes nothing (W1: it would make two subsets equal)."""


class RecordError(ValueError):
    """A rulings record that does not parse in the 64-01 § Common form."""


class TableError(ValueError):
    """An edits table that does not parse in the 64-01 § Common form."""


class ApplyRefused(RuntimeError):
    """`--apply` refuses: not admitted, drift, or a tree that matches no single subset."""


class ProducerError(RuntimeError):
    """A producer whose scenario did not yield a value (D64-02: a STOP, never a guess)."""


# ---------------------------------------------------------------------------------------------
# Pinned start bytes and committed records (git plumbing, replace refs ignored)
# ---------------------------------------------------------------------------------------------


def _git(*arguments: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", f"--git-dir={REPO_ROOT / '.git'}", "--no-replace-objects", *arguments],
        capture_output=True,
        check=False,
    )


def _blob(rev: str, path: str) -> bytes | None:
    """The committed bytes of `path` at `rev` (`cat-file blob`: no textconv, no line-ending
    filter); None only when the path is absent at that rev. An unresolvable rev raises."""
    if _git("rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}").returncode != 0:
        raise ValueError(f"revision {rev!r} does not resolve to a commit")
    if _git("cat-file", "-e", f"{rev}:{path}").returncode != 0:
        return None
    done = _git("cat-file", "blob", f"{rev}:{path}")
    if done.returncode != 0:
        raise ValueError(f"cat-file blob {rev}:{path} failed: {done.stderr!r}")
    return done.stdout


@functools.cache
def start_bytes(path: str) -> bytes | None:
    """`path` at START_COMMIT: candidates are never computed from the working tree."""
    return _blob(START_COMMIT, path)


def _tree_bytes(path: str) -> bytes | None:
    target = REPO_ROOT / path
    return target.read_bytes() if target.is_file() else None


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------------------------------------
# The only edit primitive (Pitfall 2: by site identity, never a replace on file content)
# ---------------------------------------------------------------------------------------------


def apply_edits(raw: bytes | None, edits: list[dict]) -> bytes:
    """`raw` with each edit's lines `line`..`line + old.count("\\n")` replaced by its `new`, in
    descending line order. Raises SiteMismatch when an `old` is not at its line, when a range
    leaves the file, or when two ranges overlap."""
    if raw is None:
        raise SiteMismatch("no start bytes to edit")
    lines = raw.decode("utf-8").split("\n")
    spans: list[tuple[int, int, dict]] = []
    for edit in edits:
        first = edit["line"]
        last = first + edit["old"].count("\n")
        where = f"{edit.get('path', '?')}:{first}"
        if first < 1 or last > len(lines):
            raise SiteMismatch(f"{where} is outside the file")
        if "\n".join(lines[first - 1 : last]) != edit["old"]:
            raise SiteMismatch(f"{where} does not hold its old line")
        spans.append((first, last, edit))
    spans.sort(key=lambda span: span[0])
    for (_a0, a1, _ea), (b0, _b1, eb) in itertools.pairwise(spans):
        if b0 <= a1:
            raise SiteMismatch(f"{eb.get('path', '?')}:{b0} overlaps the edit before it")
    for first, last, edit in reversed(spans):
        lines[first - 1 : last] = edit["new"].split("\n")
    return "\n".join(lines).encode("utf-8")


# ---------------------------------------------------------------------------------------------
# Producers (D64-02): each rebuilds the asserting test's scenario and captures the envelope or
# file bytes. None calls an asserting helper or reads a site's owning constant.
# ---------------------------------------------------------------------------------------------


def _digests(envelope: dict, what: str) -> dict:
    """The SEALED envelope's two digests; anything else is a STOP (no value to take)."""
    terminal_sha256 = envelope.get("terminal_record_sha256")
    package_sha256 = envelope.get("package_sha256")
    hexes = all(
        type(value) is str and re.fullmatch(r"[0-9a-f]{64}", value) is not None
        for value in (terminal_sha256, package_sha256)
    )
    if envelope.get("terminal_state") != "SEALED" or not hexes:
        raise ProducerError(f"{what}: the scenario did not seal with both digests: {envelope!r}")
    return {"terminal_sha256": terminal_sha256, "package_sha256": package_sha256}


def _main_envelope(argv: list[str]) -> dict:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        entry.main(argv)
    lines = buffer.getvalue().split("\n")
    if len(lines) != 2 or lines[1] != "":
        raise ProducerError(f"main printed {buffer.getvalue()!r}")
    return json.loads(lines[0])


def _expect_crash(call: Callable[[], object]) -> None:
    try:
        call()
    except crash_tests.SimulatedCrash:
        return
    raise ProducerError("the crashing seam did not fire")


def _criteria(repository_root: Path) -> Path:
    return repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"


def _true(*_arguments: object, **_keywords: object) -> bool:
    return True


def _p_clean_run(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows."""
    store_root, repository_root = _case(work)
    envelope = _run(store_root, repository_root)
    found = _digests(envelope, "clean_run")
    run_directory = store_root / "runs" / envelope["run_id"]
    package = (run_directory / "package.json").read_bytes()
    terminal_bytes = (run_directory / "terminal.json").read_bytes()
    if found != {"terminal_sha256": _sha(terminal_bytes), "package_sha256": _sha(package)}:
        raise ProducerError("clean_run: the envelope digests are not the sealed files'")
    return {
        **found,
        "terminal_length": str(len(terminal_bytes)),
        "package": package,
        "terminal": terminal_bytes,
    }


def _p_clean_document(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_seal.py `_built(CLEAN_DIRECTORY, ...)`."""
    _store_root, repository_root = _case(work)
    document = fixture_run.build_document(
        fixture_directory=CLEAN_DIRECTORY,
        applicability_records=_records(),
        repository_root=repository_root,
    )
    return {"package_sha256": chain.sha256_hex(chain.record_bytes(document))}


def _p_duplicate_sealed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_duplicate.py: a duplicate of a sealed run."""
    store_root, repository_root = _case(work)
    _digests(_run(store_root, repository_root), "duplicate_sealed first run")
    duplicate = _run(store_root, repository_root)
    if duplicate.get("submission") != "RUN_EXISTS":
        raise ProducerError(f"duplicate_sealed: {duplicate!r}")
    return _digests(duplicate, "duplicate_sealed")


def _p_command_sealed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_command.py: the `sealed` outcome through `main`."""
    driven = command_tests._prepare_outcome("sealed", work)
    return _digests(_main_envelope(driven["argv"]), "command_sealed")


def _p_command_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_command.py: the bound-file leg, disarmed in memory."""
    case = command_tests._command_case(work)
    criteria = _criteria(case["repository_root"])
    criteria.write_bytes(criteria.read_bytes() + b"\n")
    patch.setattr(entry, "_bound_files_pinned", _true)
    patch.setattr(entry, "_document_bindings_pinned", _true)
    return _digests(_main_envelope(command_tests._argv(case)), "command_disarmed")


def _p_command_relative(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_command.py: all-relative argv with `_paths_absolute` disarmed."""
    relative = {
        "--request": "inputs/request.json",
        "--authorization": "inputs/authorization.json",
        "--fixture-dir": "fixture",
        "--store-root": "store",
        "--repository-root": "repo",
    }
    case = command_tests._command_case(work)
    root = case["store_root"].parent
    shutil.copytree(CLEAN_DIRECTORY, root / "fixture")
    patch.chdir(root)
    patch.setattr(entry, "_paths_absolute", _true)
    return _digests(_main_envelope(command_tests._argv(case, relative)), "command_relative")


def _p_entry_a2(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_entry.py: probe A2 with the bindings check disarmed."""
    original = fixture_run._read_bound_inputs

    def restoring(repository_root: object) -> dict:
        path = _criteria(Path(repository_root))
        pinned = path.read_bytes()
        record = json.loads(pinned)
        record["criteria"].pop(min(record["criteria"]))
        path.write_bytes(json.dumps(record, indent=2).encode("utf-8"))
        try:
            return original(repository_root)
        finally:
            path.write_bytes(pinned)

    store_root, repository_root = _case(work)
    patch.setattr(entry, "_document_bindings_pinned", _true)
    patch.setattr(fixture_run, "_read_bound_inputs", restoring)
    return _digests(_run(store_root, repository_root), "entry_a2")


def _p_entry_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_entry.py: the run bound-file leg, disarmed in memory."""
    store_root, repository_root = _case(work)
    criteria = _criteria(repository_root)
    criteria.write_bytes(criteria.read_bytes() + b"\n")
    patch.setattr(entry, "_bound_files_pinned", _true)
    patch.setattr(entry, "_document_bindings_pinned", _true)
    return _digests(_run(store_root, repository_root), "entry_disarmed")


def _p_replay_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_replay.py: the PF run, sealed with the recheck disarmed."""
    store_root, repository_root = _case(work)
    criteria = _criteria(repository_root)
    original_build = fixture_run.build_document

    def changing(**arguments: object) -> dict:
        criteria.write_bytes(criteria.read_bytes() + b"\n")
        return original_build(**arguments)

    patch.setattr(entry, "_bound_files_unchanged", _true)
    patch.setattr(entry, "_document_bindings_pinned", _true)
    patch.setattr(fixture_run, "build_document", changing)
    return _digests(_run(store_root, repository_root), "replay_disarmed")


def _resume_residue(
    store_root: Path, repository_root: Path, package: bytes, *, sealed: bool
) -> tuple[str, bytes | None]:
    """The resume module's residue (events through EVALUATING, this run's ledger record, the
    package), rebuilt with the store's own functions over the regenerated package golden."""
    roots = {"store_root": store_root, "repository_root": repository_root}
    clean_digest = fixture_run.fixture_corpus_sha256(fixture_run.load_fixture(CLEAN_DIRECTORY))
    manifest = chain.manifest_for(
        copy.deepcopy(VALID_REQUEST),
        copy.deepcopy(VALID_AUTHORIZATION),
        hayes_code_commit=HAYES_COMMIT,
        fixture_corpus_sha256=clean_digest,
    )
    run_id = store._write_manifest(manifest, **roots)
    for state in resume_tests.THROUGH["EVALUATING"]:
        store.append_event(run_id=run_id, entered_state=state, entered_at_utc=NOW, **roots)
    manifest_bytes, _events = store.read_run(run_id=run_id, **roots)
    manifest_sha256 = _sha(manifest_bytes)
    authorization_id = resume_tests.AUTHORIZATION_ID
    record = chain.consumption_record_for(
        authorization_id=authorization_id,
        run_id=run_id,
        manifest_sha256=manifest_sha256,
        consumed_at_utc=NOW,
    )
    store.publish_consumption(
        chain.record_bytes(record), authorization_id=authorization_id, **roots
    )
    store.publish_package(package, run_id=run_id, **roots)
    if not sealed:
        return run_id, None
    sealed_record = terminal.terminal_record_for(
        manifest=manifest,
        manifest_sha256=manifest_sha256,
        terminal_state="SEALED",
        stopped_at=None,
        reason_code=None,
        cause_code=None,
        package=json.loads(package),
        sealed_at_utc=NOW,
    )
    data = chain.record_bytes(sealed_record)
    store.publish_terminal_record(data, run_id=run_id, **roots)
    return run_id, data


def _p_resume_finish(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_resume.py: a terminal record without its final event is finished."""
    store_root, repository_root = _case(work)
    package = values["clean_run"]["package"]
    _run_id, data = _resume_residue(store_root, repository_root, package, sealed=True)
    found = _digests(resume_tests._next(store_root, repository_root), "resume_finish")
    if data is None or _sha(data) != found["terminal_sha256"]:
        raise ProducerError("resume_finish: the residue's terminal is not the envelope's")
    return found


def _p_resume_verify(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_resume.py: a durable package is verified by rebuilding and sealed."""
    store_root, repository_root = _case(work)
    package = values["clean_run"]["package"]
    _resume_residue(store_root, repository_root, package, sealed=False)
    return _digests(resume_tests._next(store_root, repository_root), "resume_verify")


def _crash_then(work: Path, patch: pytest.MonkeyPatch, index: int, side: str, now: str) -> dict:
    roots = crash_tests._crashed_case(index, side, work, patch)
    return _run(
        roots["store_root"],
        roots["repository_root"],
        consumed_ids=store.read_consumed_ids(**roots),
        now=now,
    )


def _p_crash_row_20(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_crash_matrix.py: row 20 (terminal.json after), next invocation."""
    [row] = [row for row in crash_tests.ROWS if row[0] == 20]
    index = crash_tests._crash_index(row)
    envelope = _crash_then(work, patch, index, row[2], crash_tests.NEXT_NOW)
    return _digests(envelope, "crash_row_20")


def _p_verify_seal(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_crash_matrix.py: the VERIFY seal from row 18's residue."""
    index, side = crash_tests.VERIFY_START
    return _digests(_crash_then(work, patch, index, side, crash_tests.NEXT_NOW), "verify_seal")


def _p_verify_row_41(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_crash_matrix.py: VERIFY row 41, third invocation at THIRD_NOW."""
    [row] = [row for row in crash_tests.VERIFY_ROWS if row[0] == 41]
    index = crash_tests._verify_key(row)[0]
    roots = crash_tests._crashed_case(*crash_tests.VERIFY_START, work, patch)
    patch.setattr(store, "_publish_exclusive", crash_tests.crashing_seam(index, row[3], []))
    try:
        _expect_crash(
            lambda: _run(
                roots["store_root"],
                roots["repository_root"],
                consumed_ids=store.read_consumed_ids(**roots),
                now=crash_tests.NEXT_NOW,
            )
        )
    finally:
        patch.setattr(store, "_publish_exclusive", crash_tests.REAL_PUBLISH)
    envelope = _run(
        roots["store_root"],
        roots["repository_root"],
        consumed_ids=store.read_consumed_ids(**roots),
        now=crash_tests.THIRD_NOW,
    )
    return _digests(envelope, "verify_row_41")


def _seal_once(table: dict, path: str, work: Path, patch: pytest.MonkeyPatch) -> dict:
    roots, overrides = crash_tests._seal_case(table, path, work, patch)
    return crash_tests._run_sealing(
        table, path, roots, overrides, crash_tests.REAL_PUBLISH, patch
    )


def _p_seal_finish(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_crash_matrix.py: the `finish` path's sealing invocation."""
    envelope = _seal_once(crash_tests.SEAL_TABLE, "finish", work, patch)
    return _digests(envelope, "seal_finish")


def _p_extra_resume_seal(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_crash_matrix.py: the `resume` path's sealing invocation."""
    envelope = _seal_once(crash_tests.EXTRA_SEAL_TABLE, "resume", work, patch)
    return _digests(envelope, "extra_resume_seal")


def _extra_next(number: int) -> Callable[[Path, pytest.MonkeyPatch, dict], dict]:
    def produce(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
        """test_run_service_crash_matrix.py: one extra-seal row's next invocation."""
        table = crash_tests.EXTRA_SEAL_TABLE
        [row] = [row for row in crash_tests.EXTRA_SEAL_ROWS if row[0] == number]
        path, side = row[1], row[3]
        index = crash_tests._seal_key(table, row)[1]
        prefix = table["prefix"][path]
        roots, overrides = crash_tests._seal_case(table, path, work, patch)
        seam = crash_tests.crashing_seam(prefix + index, side, [])
        _expect_crash(
            lambda: crash_tests._run_sealing(table, path, roots, overrides, seam, patch)
        )
        arguments = crash_tests._seal_arguments(table, path, roots, overrides, sealing=False)
        envelope = _run(roots["store_root"], roots["repository_root"], **arguments)
        return _digests(envelope, f"extra_next_{number}")

    return produce


def _retained_set(work: Path, name: str = "set") -> Path:
    return stage1.build_retained_set(work / name)["root"]


def _p_retained_outer_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_seal.py: the outer-record check, disarmed in memory."""
    root = _retained_set(work)
    store_root, repository_root = _case(work)
    derived = fixture_run.build_document(
        fixture_directory=root / "materialised",
        applicability_records=_records(),
        repository_root=repository_root,
    )
    patch.setattr(entry, "_acquire_document", lambda **_arguments: derived)
    patch.setattr(entry, "_retained_package_problem", lambda *_a, **_k: None)
    return _digests(_run(store_root, repository_root), "retained_outer_disarmed")


def _p_retained_run(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_entry.py: an accepted retained run seals."""
    root = _retained_set(work)
    store_root, repository_root = _case(work)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    return _digests(envelope, "retained_run")


def _p_retained_stage_two_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_entry.py: the stage-two swap disarmed; the document built."""
    root = _retained_set(work, "disarmed")
    built: list = []

    def without_stage_two(arguments: dict) -> dict:
        kept = dict(arguments)
        kept.pop("retained_set_directory", None)
        kept.pop("retained_set_sha256", None)
        return kept

    patch.setattr(entry, "_stage_two_arguments", without_stage_two)
    retained_entry_tests._wrapped_acquisition(
        patch,
        before=retained_entry_tests._append_byte_to_materialised(root),
        returned=built,
    )
    store_root, repository_root = _case(work)
    _run(store_root, repository_root, retained_set_directory=root)
    if len(built) != 1:
        raise ProducerError(f"retained_stage_two_disarmed: {len(built)} documents built")
    return {"package_sha256": chain.sha256_hex(chain.record_bytes(built[0]))}


def _p_retained_alias_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_gaps.py: the retained alias refusal, disarmed in memory."""
    root = _retained_set(work)
    patch.setattr(retained, "carries_retained_alias", lambda _manifest: False)
    store_root, repository_root = _case(work)
    envelope = _run(store_root, repository_root, fixture_directory=root / "materialised")
    return _digests(envelope, "retained_alias_disarmed")


def _p_retained_resumed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_recovery.py: an unconsumed retained run resumed over its set."""
    root = _retained_set(work)
    store_root, repository_root = recovery_tests._unconsumed(work, root)
    envelope = resume_tests._next(store_root, repository_root, retained_set_directory=root)
    return _digests(envelope, "retained_resumed")


def _p_retained_variant_disarmed(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_retained_gaps_two.py: `_source_names_retained` disarmed in memory."""
    root = _retained_set(work)
    directory = gaps_two_tests._variant_directory(work, root, "Retained")
    patch.setattr(
        retained,
        "_source_names_retained",
        lambda source: type(source) is str and source.startswith("fixture:retained/"),
    )
    store_root, repository_root = _case(work)
    envelope = _run(store_root, repository_root, fixture_directory=directory)
    return _digests(envelope, "retained_variant_disarmed")


# ---------------------------------------------------------------------------------------------
# Generation 2 producers (67-09, R67-06, D64-02): one `_p67_<family>_<n>` per distinct derived
# value. Each rebuilds the scenario of every asserting site of its value through that module's
# own builders and returns each scenario's value under that site's key; none reads a site
# constant. `_g2_*` are their scenario helpers.
# ---------------------------------------------------------------------------------------------

# The second fixture request's authorization id: the input of
# test_run_service_identity.py::test_fixture_run_ids_do_not_move_under_the_target_rule.
_SECOND_AUTHORIZATION_ID: Final[str] = "RSA-PHASE44-TEST-02"


def _run_id_of(value: object, what: str) -> str:
    if type(value) is not str or re.fullmatch(r"SVC-[0-9a-f]{64}", value) is None:
        raise ProducerError(f"{what}: the scenario yielded no run id: {value!r}")
    return value


def _digest_of(value: object, what: str) -> str:
    if type(value) is not str or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise ProducerError(f"{what}: the scenario yielded no digest: {value!r}")
    return value


def _p67_run_id_1(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """The baseline run id (crash matrix, identity, ledger, replay, resume, single_use): the clean
    run's envelope, which must equal `run_id_for` of the valid request (the identity tests)."""
    store_root, repository_root = _case(work)
    run_id = _run_id_of(_run(store_root, repository_root).get("run_id"), "run_id_1")
    if request_contract.run_id_for(copy.deepcopy(VALID_REQUEST)) != run_id:
        raise ProducerError("run_id_1: the clean run's id is not run_id_for's")
    return {"run_id": run_id}


def _p67_run_id_2(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_identity.py::test_fixture_run_ids_do_not_move_under_the_target_rule: the
    second fixture request (the module's `_changed` of run_authorization_id), driven through run
    with an authorization of that id; its id must equal `run_id_for` of that request."""
    second = identity_tests._changed(("run_authorization_id",), _SECOND_AUTHORIZATION_ID)
    authorization = copy.deepcopy(VALID_AUTHORIZATION)
    authorization["authorization_id"] = _SECOND_AUTHORIZATION_ID
    store_root, repository_root = _case(work)
    envelope = _run(
        store_root, repository_root, request=copy.deepcopy(second), authorization=authorization
    )
    run_id = _run_id_of(envelope.get("run_id"), "run_id_2")
    if request_contract.run_id_for(copy.deepcopy(second)) != run_id:
        raise ProducerError("run_id_2: the second run's id is not run_id_for's")
    return {"run_id": run_id}


def _p67_manifest_sha_1(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """The clean manifest sha (identity, ledger, replay, store_sealed) and, X67-11, its length
    (store_sealed): the clean run's `manifest.json`, which must be the canonical bytes of
    store_sealed's own `_manifest`. X67-17: also the digest of the clean run's consumption record
    (ledger), which must name that run's id and manifest digest."""
    store_root, repository_root = _case(work)
    run_id = _run_id_of(_run(store_root, repository_root).get("run_id"), "manifest_sha_1")
    data = (store_root / "runs" / run_id / "manifest.json").read_bytes()
    if chain.record_bytes(store_sealed_tests._manifest()) != data:
        raise ProducerError("manifest_sha_1: the run's manifest is not store_sealed's _manifest")
    consumed = store_root / "consumed" / f"{VALID_AUTHORIZATION['authorization_id']}.json"
    record = json.loads(consumed.read_bytes().decode("utf-8"))
    if (record.get("run_id"), record.get("manifest_sha256")) != (run_id, _sha(data)):
        raise ProducerError("manifest_sha_1: the consumption record is not the clean run's")
    return {
        "manifest_sha256": _sha(data),
        "manifest_length": str(len(data)),
        "consumed_sha256": _sha(consumed.read_bytes()),
    }


def _p67_sealed_record_1(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    """test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21: the
    module's own `_sealed` record over its own manifest builder (a unit record, not a run's)."""
    return {"terminal_sha256": chain.sha256_hex(chain.record_bytes(terminal_tests._sealed()))}


def _g2_row(rows: tuple, number: int) -> tuple:
    [row] = [row for row in rows if row[0] == number]
    return row


def _g2_resealing_row(rows: tuple, path: str) -> tuple:
    """The path's `terminal.json` before row, whose next invocation seals afresh."""
    [row] = [row for row in rows if (row[1], row[2], row[3]) == (path, "terminal.json", "before")]
    return row


def _g2_seal(table: dict, path: str) -> Callable[[Path, pytest.MonkeyPatch], dict]:
    """crash matrix: the path's sealing invocation over its start, with the real publish."""

    def scenario(work: Path, patch: pytest.MonkeyPatch) -> dict:
        return _seal_once(table, path, work, patch)

    return scenario


def _g2_seal_next(table: dict, row: tuple) -> Callable[[Path, pytest.MonkeyPatch], dict]:
    """crash matrix `drive_seal_row` without its observers: the row's path's sealing invocation
    crashed at the row's boundary, then the next invocation at the path's second instant."""

    def scenario(work: Path, patch: pytest.MonkeyPatch) -> dict:
        path, side = row[1], row[3]
        index = crash_tests._seal_key(table, row)[1]
        roots, overrides = crash_tests._seal_case(table, path, work, patch)
        seam = crash_tests.crashing_seam(table["prefix"][path] + index, side, [])
        _expect_crash(
            lambda: crash_tests._run_sealing(table, path, roots, overrides, seam, patch)
        )
        arguments = crash_tests._seal_arguments(table, path, roots, overrides, sealing=False)
        return _run(roots["store_root"], roots["repository_root"], **arguments)

    return scenario


def _g2_crosstalk(work: Path, patch: pytest.MonkeyPatch) -> dict:
    """crash matrix HR44-01 crosstalk input: the clean run crashed after publish 4, then run with
    its authorization already consumed at CROSSTALK_NOW."""
    roots = crash_tests._crashed_case(4, "after", work, patch)
    return _run(
        roots["store_root"],
        roots["repository_root"],
        consumed_ids=frozenset({crash_tests.AUTHORIZATION_ID}),
        now=crash_tests.CROSSTALK_NOW,
    )


def _g2_scenario(key: str) -> Callable[[Path, pytest.MonkeyPatch], dict]:
    """The crash-matrix scenario a site key names: `crosstalk`, `<table>:<path>` (the sealing
    invocation), `<table>_next:<row>` (that row's next invocation) or `<table>_next:<path>` (the
    path's `terminal.json` before row's next invocation)."""
    if key == "crosstalk":
        return _g2_crosstalk
    kind, _colon, name = key.partition(":")
    table, rows = {
        "seal": (crash_tests.SEAL_TABLE, crash_tests.SEAL_ROWS),
        "fresh": (crash_tests.FRESH_FAILED_TABLE, crash_tests.FRESH_FAILED_ROWS),
        "extra": (crash_tests.EXTRA_SEAL_TABLE, crash_tests.EXTRA_SEAL_ROWS),
    }[kind.removesuffix("_next")]
    if not kind.endswith("_next"):
        return _g2_seal(table, name)
    row = _g2_row(rows, int(name)) if name.isdigit() else _g2_resealing_row(rows, name)
    return _g2_seal_next(table, row)


def _g2_digests(work: Path, patch: pytest.MonkeyPatch, keys: tuple[str, ...]) -> dict:
    """Each keyed scenario's envelope terminal record sha256, each scenario in its own directory
    with its rebindings undone after it."""
    found = {}
    for number, key in enumerate(keys):
        directory = work / f"scenario-{number}"
        directory.mkdir()
        try:
            envelope = _g2_scenario(key)(directory, patch)
        finally:
            patch.undo()
        found[key] = _digest_of(envelope.get("terminal_record_sha256"), key)
    return found


def _p67_crash_digest_1(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    keys = ("seal:input", "extra:finish_blocked", "extra_next:101", "extra_next:102")
    return _g2_digests(work, patch, keys)


def _p67_crash_digest_2(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("seal:resume_auth",))


def _p67_crash_digest_3(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("seal:spent", "seal_next:race", "crosstalk"))


def _p67_crash_digest_4(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("seal:race",))


def _p67_crash_digest_5(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("seal_next:input",))


def _p67_crash_digest_6(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("seal_next:resume_auth",))


def _p67_crash_digest_7(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("seal_next:spent",))


def _p67_crash_digest_8(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("fresh:assembly_changed", "fresh:bound_changed"))


def _p67_crash_digest_9(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("fresh:assembly_refused",))


def _p67_crash_digest_10(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("fresh:package_refused",))


def _p67_crash_digest_11(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    keys = ("fresh:raised", "extra:finish_failed", "extra_next:103", "extra_next:104")
    return _g2_digests(work, patch, keys)


def _p67_crash_digest_12(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    keys = (
        "fresh_next:assembly_changed",
        "fresh_next:bound_changed",
        "fresh_next:package_refused",
        "fresh_next:raised",
        "extra:verify_failed",
        "extra_next:84",
        "extra_next:85",
    )
    return _g2_digests(work, patch, keys)


def _p67_crash_digest_13(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("fresh_next:assembly_refused",))


def _p67_crash_digest_14(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    keys = ("extra_next:88", "extra_next:89", "extra_next:90", "extra_next:91")
    return _g2_digests(work, patch, keys)


def _p67_crash_digest_15(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("extra_next:92", "extra_next:93"))


def _p67_crash_digest_16(work: Path, patch: pytest.MonkeyPatch, values: dict) -> dict:
    return _g2_digests(work, patch, ("extra_next:94", "extra_next:95"))


PRODUCERS_67: Final[dict[str, Callable[[Path, pytest.MonkeyPatch, dict], dict]]] = {
    "p67_run_id_1": _p67_run_id_1,
    "p67_run_id_2": _p67_run_id_2,
    "p67_manifest_sha_1": _p67_manifest_sha_1,
    "p67_sealed_record_1": _p67_sealed_record_1,
    **{
        f"p67_crash_digest_{number}": produce
        for number, produce in enumerate(
            (
                _p67_crash_digest_1,
                _p67_crash_digest_2,
                _p67_crash_digest_3,
                _p67_crash_digest_4,
                _p67_crash_digest_5,
                _p67_crash_digest_6,
                _p67_crash_digest_7,
                _p67_crash_digest_8,
                _p67_crash_digest_9,
                _p67_crash_digest_10,
                _p67_crash_digest_11,
                _p67_crash_digest_12,
                _p67_crash_digest_13,
                _p67_crash_digest_14,
                _p67_crash_digest_15,
                _p67_crash_digest_16,
            ),
            1,
        )
    },
}


PRODUCERS: Final[dict[str, Callable[[Path, pytest.MonkeyPatch, dict], dict]]] = {
    "clean_run": _p_clean_run,
    "clean_document": _p_clean_document,
    "duplicate_sealed": _p_duplicate_sealed,
    "command_sealed": _p_command_sealed,
    "command_disarmed": _p_command_disarmed,
    "command_relative": _p_command_relative,
    "entry_a2": _p_entry_a2,
    "entry_disarmed": _p_entry_disarmed,
    "replay_disarmed": _p_replay_disarmed,
    "resume_finish": _p_resume_finish,
    "resume_verify": _p_resume_verify,
    "crash_row_20": _p_crash_row_20,
    "verify_seal": _p_verify_seal,
    "verify_row_41": _p_verify_row_41,
    "seal_finish": _p_seal_finish,
    "extra_resume_seal": _p_extra_resume_seal,
    **{f"extra_next_{number}": _extra_next(number) for number in EXTRA_NEXT_ROWS},
    "retained_outer_disarmed": _p_retained_outer_disarmed,
    "retained_run": _p_retained_run,
    "retained_stage_two_disarmed": _p_retained_stage_two_disarmed,
    "retained_alias_disarmed": _p_retained_alias_disarmed,
    "retained_resumed": _p_retained_resumed,
    "retained_variant_disarmed": _p_retained_variant_disarmed,
    **PRODUCERS_67,
}


# ---------------------------------------------------------------------------------------------
# Regeneration, the expected tree, comparison
# ---------------------------------------------------------------------------------------------


def _cause(site: Site) -> str:
    if site.producer is None:
        return "R64-01 re-point"
    return "evaluators run" if site.key == "terminal_length" else "digest chain"


def _site_value(values: dict, site: Site) -> str:
    value = values[site.producer][site.key]
    pattern = r"[0-9]+" if site.key == "terminal_length" else r"[0-9a-f]{64}"
    if type(value) is not str or re.fullmatch(pattern, value) is None:
        raise ProducerError(f"{site.path}:{site.line}: no value from {site.producer}: {value!r}")
    return value


def module_paths() -> list[str]:
    return sorted({site.path for site in OUTPUTS})


def regenerate(work: Path, patch: pytest.MonkeyPatch, *, derived: bool = True) -> dict:
    """Run every producer once (each in its own directory, its rebindings undone after it) and
    return the candidate bytes of every output, the per-site list, the whole-file facts and the
    DERIVED_67 sites' values. With `derived=False` (the W-A child, a generation-1 check) the 67-09
    producers do not run and no derived site is regenerated."""
    values: dict[str, dict] = {}
    for name, produce in PRODUCERS.items():
        if not derived and name in PRODUCERS_67:
            continue
        directory = work / name
        directory.mkdir(parents=True)
        try:
            values[name] = produce(directory, patch, values)
        finally:
            patch.undo()
    sites = []
    for site in OUTPUTS:
        if site.producer is None:
            new = REPOINT_NEW
        else:
            new = site.prefix + _site_value(values, site) + site.suffix
        sites.append(
            {
                "id": site.qid,
                "path": site.path,
                "line": site.line,
                "constant": site.constant,
                "literal": site.literal,
                "old": site.old,
                "new": new,
                "cause": _cause(site),
                "producer": site.producer,
            }
        )
    files: dict[str, bytes | None] = {}
    whole: dict[str, dict] = {}
    for qid, path, producer, key in WHOLE_OUTPUTS:
        data = values[producer][key]
        start = start_bytes(path)
        files[path] = data
        whole[path] = {
            "id": qid,
            "old_sha256": None if start is None else _sha(start),
            "old_length": None if start is None else len(start),
            "new_sha256": _sha(data),
            "new_length": len(data),
        }
    for path in module_paths():
        files[path] = apply_edits(start_bytes(path), [s for s in sites if s["path"] == path])
    derived_values = [
        {**site, "new": site["prefix"] + _derived_value(values, site) + site["suffix"]}
        for site in (derived_sites_67() if derived else ())
    ]
    return {"files": files, "sites": sites, "whole": whole, "derived": derived_values}


def _derived_value(values: dict, site: dict) -> str:
    """67-09: a DERIVED_67 site's value from its producer's scenario key (a STOP otherwise)."""
    value = values[site["producer"]].get(site["key"])
    patterns = {"run_id": r"SVC-[0-9a-f]{64}", "manifest_length": r"[0-9]+"}
    pattern = patterns.get(site["key"], r"[0-9a-f]{64}")
    if type(value) is not str or re.fullmatch(pattern, value) is None:
        raise ProducerError(f"{site['path']}:{site['line']}: no value from {site['producer']}")
    return value


def _describe(data: bytes | None) -> str:
    return "absent" if data is None else f"{len(data)} B sha256 {_sha(data)[:16]}"


def output_problems(actual: dict, expected: dict) -> list[str]:
    """One problem per path whose bytes differ between the two forms (None = absent)."""
    problems = []
    for path in sorted(set(actual) | set(expected)):
        if path not in actual or path not in expected:
            problems.append(f"{path}: not in both forms")
        elif actual[path] != expected[path]:
            problems.append(f"{path}: {_describe(actual[path])} is not {_describe(expected[path])}")
    return problems


def _site_facts(sites: list[dict]) -> list[tuple]:
    keys = ("id", "path", "line", "constant", "literal", "old", "new", "cause")
    return [tuple(site[key] for key in keys) for site in sites]


def regeneration_problems(first: dict, second: dict) -> list[str]:
    problems = output_problems(first["files"], second["files"])
    if _site_facts(first["sites"]) != _site_facts(second["sites"]):
        problems.append("the per-site values differ")
    if first["whole"] != second["whole"]:
        problems.append("the whole-file facts differ")
    if first["derived"] != second["derived"]:
        problems.append("the derived-literal values differ")
    return problems


def _edits_by_id(fresh: dict, table: dict) -> dict[str, list[dict]]:
    """W constant edits from a fresh regeneration, except that every id the committed table holds
    takes its recorded edits (R67-06: the Phase 64 tree is frozen from its committed table); N
    logic edits from the committed table."""
    edits: dict[str, list[dict]] = {}
    for site in fresh["sites"]:
        edits.setdefault(site["id"], []).append(site)
    for qid, entry_ in table.items():
        if entry_["kind"] in ("file", "node"):
            edits[qid] = list(entry_["edits"])
    return edits


@functools.cache
def _path_commits(path: str) -> tuple[str, ...]:
    """The commits that touch `path`, newest first, up to START_COMMIT_67."""
    done = _git("rev-list", START_COMMIT_67, "--", path)
    if done.returncode != 0:
        raise ValueError(f"rev-list {START_COMMIT_67} -- {path} failed: {done.stderr!r}")
    return tuple(done.stdout.decode("ascii").split())


@functools.cache
def frozen_whole(path: str, new_sha256: str, new_length: int) -> bytes:
    """R67-06: the committed blob of `path` whose sha256 and length the table records, searched
    from START_COMMIT_67 back; SiteMismatch when no commit holds it."""
    for commit in _path_commits(path):
        data = _blob(commit, path)
        if data is not None and (_sha(data), len(data)) == (new_sha256, new_length):
            return data
    raise SiteMismatch(f"{path}: no committed blob has the recorded sha256 {new_sha256[:16]}")


def _path_bytes(
    path: str, ids: set, edits: dict, fresh: dict, wholes: dict | None = None
) -> bytes | None:
    if path in GEN2_CANDIDATES:
        # 67-09: a candidate only from START_COMMIT_67 on, with no Phase 64 or chain edit.
        return start_bytes_67(path)
    owner = _WHOLE_OWNER.get(path)
    if owner is not None:
        if owner not in ids:
            return start_bytes(path)
        whole = (wholes or {}).get(owner)
        if whole is not None:
            return frozen_whole(path, whole["new_sha256"], whole["new_length"])
        return fresh["files"][path]
    chosen = [edit for qid in sorted(ids) for edit in edits.get(qid, []) if edit["path"] == path]
    return apply_edits(start_bytes(path), chosen)


def candidate_paths(table: dict) -> list[str]:
    paths = set(_WHOLE_OWNER) | set(module_paths()) | {ENTRY_SOURCES} | set(GEN2_CANDIDATES)
    for entry_ in table.values():
        paths |= {edit["path"] for edit in entry_["edits"]}
    return sorted(paths)


def expected_tree(admitted: set, fresh: dict, table: dict) -> dict[str, bytes | None]:
    """Every candidate path: the E63 bytes plus exactly the admitted ids' edits (None: absent).
    An id the table holds takes its recorded edits and recorded whole bytes (R67-06: frozen);
    only an id it does not hold takes the fresh regeneration's."""
    edits = _edits_by_id(fresh, table)
    wholes = {qid: entry_["whole"] for qid, entry_ in table.items()}
    return {
        path: _path_bytes(path, admitted, edits, fresh, wholes) for path in candidate_paths(table)
    }


def _is_ruling_heading(ruling: str) -> bool:
    """CR651-W1: `ruling` is in RULING_FILES and a `##` or `###` heading of that file at HEAD."""
    named = RULING_FILES.get(ruling)
    data = None if named is None else _blob("HEAD", named)
    if data is None:
        return False
    heading = rf"^#{{2,3}} {re.escape(ruling)}\b"
    return re.search(heading, data.decode("utf-8"), re.MULTILINE) is not None


# IN67-01, CR651-W2 (R71-11, R71-12): the two shapes a disarmed-chain problem takes after its
# path, instead of absolute sizes and hash prefixes.
CHAIN_PROBLEM_SHAPES: Final[tuple[str, ...]] = (
    r"before X\d\d it is not its START_COMMIT_67 bytes",
    r"\d+ B sha256 [0-9a-f]{16} is not \d+ B sha256 [0-9a-f]{16}",
    # CR71-WR-07 (R72-01): the two row-binding problems of row_binding_problems.
    r"row (R[0-9]+(?:\.[0-9]+)?-E?[0-9]+) commit subject does not name \1",
    r"row R[0-9]+(?:\.[0-9]+)?-E?[0-9]+ commit does not change \S+",
)


def chain_shape_problems(problems: list[str], rows: tuple) -> list[str]:
    """IN67-01, CR651-W2 (R71-11, R71-12): one named problem per violation of the structure of
    the problem list a disarmed chain gives: every problem starts with a chain path and ": ",
    then takes one of CHAIN_PROBLEM_SHAPES; every chain path is named by at least one problem."""
    paths = list(dict.fromkeys(row[0] for row in rows))
    named: set[str] = set()
    found: list[str] = []
    for problem in problems:
        path = next((p for p in paths if problem.startswith(f"{p}: ")), None)
        if path is None:
            found.append(f"{problem!r} names no chain path")
            continue
        named.add(path)
        rest = problem[len(path) + 2 :]
        if not any(re.fullmatch(shape, rest) for shape in CHAIN_PROBLEM_SHAPES):
            found.append(f"{problem!r} takes none of the chain problem shapes")
    found.extend(f"{path}: no problem names this chain path" for path in paths if path not in named)
    return found


def row_binding_problems(path: str, commit: str, ruling: str) -> list[str]:
    """CR71-WR-07 (R72-01): one problem per clause binding a row to its ruling that fails: the
    row's commit subject must name the ruling id (word-bounded, so a prefix of another id is
    not a match), and the commit must change the row's path."""
    subject = _git("log", "-1", "--format=%s", commit).stdout.decode("utf-8")
    listed = _git("diff-tree", "--no-commit-id", "--name-only", "-r", commit)
    changed = listed.stdout.decode("utf-8").splitlines()
    named = r"(?<![\w.-])" + re.escape(ruling) + r"(?![\w.-])"
    problems: list[str] = []
    if re.search(named, subject) is None:
        problems.append(f"{path}: row {ruling} commit subject does not name {ruling}")
    if path not in changed:
        problems.append(f"{path}: row {ruling} commit does not change {path}")
    return problems


def admission_chain(
    expected: dict, rows: tuple, *, binding: object = row_binding_problems
) -> tuple[dict, list[str]]:
    """D65.1-01: `expected` with each ruled row's bytes carried in, oldest row first, and one
    problem per row that has no full commit hash or ruling id, whose commit is not an ancestor of
    HEAD or whose ruling id is not a heading of its RULING_FILES file (CR651-W1), names a path
    that is not a candidate, is not bound to its ruling (`binding`: its commit subject names the
    ruling id and its commit changes the path, CR71-WR-07, R72-01), or whose parent bytes are not
    the bytes before it (the previous row's, else the expected tree's). A path without a row
    keeps its expected bytes."""
    chained = dict(expected)
    previous: dict[str, bytes | None] = {}
    problems: list[str] = []
    ancestors = set(_git("rev-list", "HEAD").stdout.decode().split())
    for path, commit, ruling in rows:
        hashed = re.fullmatch(r"[0-9a-f]{40}", commit) is not None
        if not hashed or re.fullmatch(r"R[0-9]+(?:\.[0-9]+)?-E?[0-9]+", ruling) is None:
            problems.append(f"{path}: row {ruling} has no full commit hash or no ruling id")
            continue
        if commit not in ancestors:
            problems.append(f"{path}: row {ruling} commit is not an ancestor of HEAD")
            continue
        if not _is_ruling_heading(ruling):
            named = RULING_FILES.get(ruling, "any file of RULING_FILES")
            problems.append(f"{path}: row {ruling} is not a heading of {named}")
            continue
        if path not in expected:
            problems.append(f"{path}: row {ruling} names a path that is not a candidate")
            continue
        bound = binding(path, commit, ruling)
        if bound:
            problems.extend(bound)
            continue
        have = previous[path] if path in previous else expected[path]
        parent = _blob(f"{commit}~1", path)
        if parent != have:
            problems.append(
                f"{path}: row {ruling} parent {_describe(parent)} is not {_describe(have)}"
            )
        chained[path] = previous[path] = _blob(commit, path)
    return chained, problems


def post_69_tree(tree: dict, rows: tuple) -> tuple[dict, list[str]]:
    """R92-S2 (D92-02): a new `tree` in which each valid ruled row whose path holds the row
    commit's bytes is read as the row commit's parent bytes, and one problem per row that has no
    full commit hash or ruling id, whose commit is not an ancestor of HEAD, whose ruling id is not
    a heading of its RULING_FILES file, names a path not in `tree`, or is not bound to its ruling
    (`row_binding_problems`), with `admission_chain`'s problem texts. A path whose bytes are not
    the row commit's keeps them, so the output comparison names it. `tree` is not mutated."""
    read = dict(tree)
    problems: list[str] = []
    ancestors = set(_git("rev-list", "HEAD").stdout.decode().split())
    for path, commit, ruling in rows:
        hashed = re.fullmatch(r"[0-9a-f]{40}", commit) is not None
        if not hashed or re.fullmatch(r"R[0-9]+(?:\.[0-9]+)?-E?[0-9]+", ruling) is None:
            problems.append(f"{path}: row {ruling} has no full commit hash or no ruling id")
            continue
        if commit not in ancestors:
            problems.append(f"{path}: row {ruling} commit is not an ancestor of HEAD")
            continue
        if not _is_ruling_heading(ruling):
            named = RULING_FILES.get(ruling, "any file of RULING_FILES")
            problems.append(f"{path}: row {ruling} is not a heading of {named}")
            continue
        if path not in tree:
            problems.append(f"{path}: row {ruling} names a path that is not a candidate")
            continue
        bound = row_binding_problems(path, commit, ruling)
        if bound:
            problems.extend(bound)
            continue
        if tree[path] == _blob(commit, path):
            read[path] = _blob(f"{commit}~1", path)
    return read, problems


def admitted_tree_problems(fresh: dict, rows: tuple) -> list[str]:
    """D65.1-01: the chain's row problems, the Phase 67 step's problems (R67-06), then every
    candidate path whose tree bytes are not the frozen Phase 64 tree carried through the ruled
    `rows` and then through the admitted Phase 67 ids. P69-A1: the Phase 67 step is
    `frozen_67_step`, frozen from its committed record; it reads no regeneration. Generation 3
    (DOUT-01): then the Phase 69 step over the committed Phase 69 record and table, and a halting
    committed Phase 69 record fails the gate as a halting Phase 67 record does. R69-05: the frozen
    Phase 67 step reads START_COMMIT_69 bytes, so the tree is compared only here, by the final
    output comparison: a Phase 67 path no admitted Phase 69 id moves must hold its START_COMMIT_69
    bytes (its ruled Phase 67 after), and a moved path its Phase 69 after. R92-S2: the tree is
    read through `post_69_tree(tree, POST_69_CHAIN)` first, so a ruled post-Phase-69 edit is read
    as its parent bytes and any other drift is still named."""
    admitted, table = committed_admission()
    expected = expected_tree(admitted, fresh, table)
    chained, problems = admission_chain(expected, rows)
    final, step = frozen_67_step(chained)
    problems = problems + step
    final, step = phase_69_step(final, fresh, *committed_69())
    problems = problems + step
    # WR67-01: a halting committed Phase 67 record fails the tree gate.
    halts = [f"the committed Phase 67 record halts (D67-03): {h}" for h in committed_halts_67()]
    halts += [f"the committed Phase 69 record halts: {h}" for h in committed_halts_69()]
    problems = problems + halts
    tree, step = post_69_tree({path: _tree_bytes(path) for path in final}, POST_69_CHAIN)
    return problems + step + output_problems(tree, final)


# ---------------------------------------------------------------------------------------------
# Record readers (64-01 § Common forms)
# ---------------------------------------------------------------------------------------------


SECTION_HEADING: Final[str] = r"^## (\S+) -- "


def _malformed_headings(lines: list[str], heading: str = SECTION_HEADING) -> list[str]:
    """Every `## ` line that is not a section heading `## <ID> -- ` (CR64-01)."""
    return [x for x in lines if x.startswith("## ") and re.match(heading, x) is None]


def _halt_reasons(text: str, heading: str, halting: tuple[str, ...]) -> list[str]:
    reasons = []
    for line in (x.rstrip("\r") for x in text.split("\n")):
        if line.startswith("## ") and re.match(heading, line) is None:
            reasons.append(f"malformed section heading {line!r}")
        elif line == SELECTED + NOT_RULED:
            reasons.append(NOT_RULED)
        elif line.startswith(SELECTED):
            rest = line[len(SELECTED) :]
            quoted = len(rest) >= 2 and rest[0] == '"' and rest[-1] == '"'
            label = rest[1:-1].removesuffix(RECOMMENDED) if quoted else None
            if label in halting:
                reasons.append(label)
    return reasons


def halt_reasons(text: str) -> list[str]:
    """WR64-03 / D64-05: one reason per line of the record that halts the phase -- a malformed
    section heading, a selected `Not ruled.`, or a selected `Stop` (` (Recommended)` stripped)."""
    return _halt_reasons(text, SECTION_HEADING, ("Stop",))


def admitted_ids(text: str) -> set[str]:
    """The ids whose one selected label, ` (Recommended)` stripped, is their kind's admitting
    label (`Accept` for W, `Rewrite` for N). An unknown id or label, a duplicated section, a
    section without exactly one selected line or a `## ` line that is not a section heading
    `## <ID> -- ` (CR64-01) raises RecordError; `Not ruled.` admits nothing."""
    return _admitted_ids(text, SECTION_HEADING, QUESTION_KINDS, "Phase 64", None)


def _admitted_ids(
    text: str, heading: str, kinds: dict[str, str], phase: str, paths: dict[str, str] | None
) -> set[str]:
    lines = [line.rstrip("\r") for line in text.split("\n")]
    malformed = _malformed_headings(lines, heading)
    if malformed:
        raise RecordError(f"malformed section heading {malformed[0]!r} (CR64-01)")
    labels: dict[str, str | None] = {}
    for index, line in enumerate(lines):
        match = re.match(heading, line)
        if match is None:
            continue
        qid = match.group(1)
        if qid not in kinds:
            raise RecordError(f"section id {qid!r} is not a {phase} question id")
        if paths is not None and match.group(2) != paths[qid]:
            raise RecordError(f"{qid}: the heading names {match.group(2)!r}, not {paths[qid]!r}")
        if qid in labels:
            raise RecordError(f"{qid} has a second section")
        body = list(itertools.takewhile(lambda x: not x.startswith("## "), lines[index + 1 :]))
        selected = [x for x in body if x.startswith(SELECTED)]
        if len(selected) != 1:
            raise RecordError(f"{qid}: {len(selected)} selected lines")
        rest = selected[0][len(SELECTED) :]
        if rest == NOT_RULED:
            labels[qid] = None
            continue
        if len(rest) < 2 or rest[0] != '"' or rest[-1] != '"':
            raise RecordError(f"{qid}: the selected label is not quoted")
        label = rest[1:-1]
        label = label.removesuffix(RECOMMENDED)
        kind = kinds[qid]
        if label not in CLOSED_LABELS[kind]:
            raise RecordError(f"{qid}: {label!r} is not in the {kind} label set")
        labels[qid] = label
    return {
        qid
        for qid, label in labels.items()
        if label is not None and label == ADMITTING[kinds[qid]]
    }


def edits_table(raw: bytes) -> dict:
    """{id: {"kind", "edits", "whole"}} from 64-WOUT-EDITS.json; NoOpEdit for an edit with
    `new == old` or a whole entry with `new_sha256 == old_sha256`."""
    try:
        document = json.loads(raw.decode("utf-8"))
        questions = document["questions"]
    except (ValueError, KeyError, TypeError) as exc:
        raise TableError(f"the edits table does not parse: {exc!r}") from exc
    if document.get("version") != 1 or document.get("start_commit") != START_COMMIT:
        raise TableError("the edits table is not version 1 at START_COMMIT")
    table: dict = {}
    for question in questions:
        qid = question.get("id")
        if qid not in QUESTION_KINDS or qid in table:
            raise TableError(f"question id {qid!r} unknown or repeated")
        edits = list(question.get("edits") or [])
        for edit in edits:
            if edit["new"] == edit["old"]:
                raise NoOpEdit(f"{qid}: {edit['path']}:{edit['line']} has new == old")
        whole = question.get("whole")
        if whole is not None and whole["new_sha256"] == whole["old_sha256"]:
            raise NoOpEdit(f"{qid}: whole entry {whole['path']} has new_sha256 == old_sha256")
        table[qid] = {"kind": QUESTION_KINDS[qid], "edits": edits, "whole": whole}
    return table


def committed_admission() -> tuple[set[str], dict]:
    """(admitted ids, edits table) read at HEAD; both empty while the table is absent."""
    raw = _blob("HEAD", EDITS_TABLE)
    if raw is None:
        return set(), {}
    table = edits_table(raw)
    record = _blob("HEAD", RULINGS_RECORD)
    return (set() if record is None else admitted_ids(record.decode("utf-8"))), table


def committed_halts() -> list[str]:
    """`halt_reasons` of the rulings record at HEAD; [] while the record is absent."""
    record = _blob("HEAD", RULINGS_RECORD)
    return [] if record is None else halt_reasons(record.decode("utf-8"))


# ---------------------------------------------------------------------------------------------
# --apply (D64-07)
# ---------------------------------------------------------------------------------------------


def _id_paths(entry_: dict) -> set[str]:
    paths = {edit["path"] for edit in entry_["edits"]}
    if entry_["whole"] is not None:
        paths.add(entry_["whole"]["path"])
    return paths


def table_drift(table: dict, fresh: dict) -> list[str]:
    """Every file question whose recorded constant edits or whole sha differ from a fresh
    regeneration."""
    drift = []
    for qid, entry_ in sorted(table.items()):
        if entry_["kind"] != "file":
            continue
        recorded = sorted((e["path"], e["line"], e["old"], e["new"]) for e in entry_["edits"])
        fresh_edits = sorted(
            (s["path"], s["line"], s["old"], s["new"]) for s in fresh["sites"] if s["id"] == qid
        )
        if recorded != fresh_edits:
            drift.append(f"{qid}: the recorded edits differ from a fresh regeneration")
        whole = entry_["whole"]
        if whole is not None:
            data = fresh["files"].get(whole["path"])
            recorded_whole = (whole["new_sha256"], whole["new_length"])
            if data is None or (_sha(data), len(data)) != recorded_whole:
                drift.append(f"{qid}: {whole['path']} differs from a fresh regeneration")
    return drift


def matching_subsets(path: str, tree: bytes | None, others: set, edits: dict, fresh: dict) -> list:
    """Every subset T of `others` whose edits, applied to the E63 bytes, give `tree`."""
    found = []
    ordered = sorted(others)
    for size in range(len(ordered) + 1):
        for subset in itertools.combinations(ordered, size):
            try:
                if _path_bytes(path, set(subset), edits, fresh) == tree:
                    found.append(frozenset(subset))
            except SiteMismatch:
                continue
    return found


def apply_plan(
    ids: list[str], admitted: set, table: dict, fresh: dict, tree: dict, *, halts: list[str]
) -> dict:
    """{path: bytes} to write for `ids`; ApplyRefused for a halting committed record (`halts`,
    WR64-03), anything not admitted, drift, or a touched path whose tree bytes match no single
    subset of the other admitted ids' edits."""
    if halts:
        raise ApplyRefused("the committed record halts (D64-05): " + "; ".join(halts))
    for qid in ids:
        if qid not in admitted:
            raise ApplyRefused(f"{qid} is not admitted by the committed record")
        if qid not in table or not _id_paths(table[qid]):
            raise ApplyRefused(f"{qid} has no entry in the committed edits table")
    drift = table_drift(table, fresh)
    if drift:
        raise ApplyRefused("drift (a STOP): " + "; ".join(drift))
    edits = {qid: list(entry_["edits"]) for qid, entry_ in table.items()}
    planned = {}
    for path in sorted(set().union(*(_id_paths(table[qid]) for qid in ids))):
        others = {q for q in admitted if q in table and path in _id_paths(table[q])} - set(ids)
        matches = matching_subsets(path, tree.get(path), others, edits, fresh)
        if len(matches) != 1:
            raise ApplyRefused(f"{path}: the tree matches {len(matches)} subsets of {others}")
        planned[path] = _path_bytes(path, set(matches[0]) | set(ids), edits, fresh)
    return planned


# ---------------------------------------------------------------------------------------------
# Generation 2 (R67-06, D67-07): Phase 67 sites, the edits table, the record, --apply67
# ---------------------------------------------------------------------------------------------

class Derived67(NamedTuple):
    """67-09: a derived-literal site, the `position`-th line of `path` at START_COMMIT_67 equal to
    `prefix + literal + suffix`; its new line holds the value its producer returns under `key`."""

    path: str
    constant: str
    prefix: str
    literal: str
    suffix: str
    position: int
    producer: str
    key: str

    @property
    def old(self) -> str:
        return self.prefix + self.literal + self.suffix

    @property
    def family(self) -> str:
        return self.producer.removeprefix("p67_").rsplit("_", 1)[0]


# 67-PREREG.md § Derived literals, the values at START_COMMIT_67 (old values only; every new
# value comes from a producer). `_L991` is also test_run_service_terminal.py's old record digest.
_DFCE: Final[str] = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
_DC46: Final[str] = "SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb"
_D33D: Final[str] = "33d553febbae39c149530c9580597dcd61dc4e0ee24a86d2e8a81711efe1de57"
_D30A: Final[str] = "30a51e6d8aed18ab66ce138bc035d94976fbb382eb15e714ca34488723dffe5d"
_DA0A: Final[str] = "a0a8c3eb5e712e5c83781f2bffcd8d58de1e3cbe238e726af8ae72b52beae806"
_DF25: Final[str] = "f25407756bbe87b8d863927bfa51582b80ea180b02a87c4690ecdd4150b7ac26"
_DDF2: Final[str] = "df220a9b2612c93f453b67a667886f5f7aa13e736e577b42ded97c79aa854d9b"
_D58E: Final[str] = "58e289fa9478f84a2463457a8a5d2f6c5aef91ba711f6265d02cc21947f06b97"
_D364: Final[str] = "3648a05a30c75e34b92812bf2f75b3c847abd86440831b81ba6ba6fd17991633"
_D127: Final[str] = "127afc8e989436a321b221656ab4c06fb86d3a96238a357d55c8591715da2973"
_D564: Final[str] = "564eac20e4eb66cef66cf9415d283971b45cc0cba7780abe310f0ff4d2096d2c"
_D7D1: Final[str] = "7d19b6e82a2a92190aaed61d238e99aa6e73f1494098081b6133a47a895c4540"
_D415: Final[str] = "415c3394bc5e4bb547e0b50cff2c77c611df325488a6a0120443a7827dd3c475"
_DCD9: Final[str] = "cd9b44b868696c6b14021aaba3f3d87e3efbba58237229b44d3b0e0de9e505df"
_D8C1: Final[str] = "8c190d5676455b3c74bee704fdf24585257b4f11cefef9d6cf22c39eb55b9e12"
_D1F6: Final[str] = "1f660d6a705c0b3ed69b4fba38b5e5b2270057fae7be01d216688d9e990c40d2"
_DFD5: Final[str] = "fd5ab53881487f30589d426c7e8affdfd1a0b371dcae608f0f605d30dcb79b1d"
_DBD4: Final[str] = "bd423dc1aa760acd00fdd3f0bb9da5b80fc603b1c91a9493b6e1795214c2d26e"
_D383: Final[str] = "383bf22fed659d90899b01622657af22f0402900c40eaf18688ee8333e109567"
_BR: Final[str] = 'BASELINE_RUN_ID: Final[str] = "'
_RI: Final[str] = 'RUN_ID: Final[str] = "'
_MS: Final[str] = 'MANIFEST_SHA256: Final[str] = "'
_BOUND_TEST: Final[str] = "test_each_bound_field_changes_the_identity_end_to_end"
_RULE_TEST: Final[str] = "test_fixture_run_ids_do_not_move_under_the_target_rule"
_R1: Final[str] = "p67_run_id_1"
_M1: Final[str] = "p67_manifest_sha_1"
_CML: Final[str] = "CLEAN_MANIFEST_LENGTH: Final[int] = "
_CSD: Final[str] = '    assert _sha256(data) == "'
_C: Final[str] = "p67_crash_digest_"
_SN: Final[str] = "SEAL_RESEALED_SHA256"
_FF: Final[str] = "FRESH_FAILED_ENVELOPES"
_FN: Final[str] = "FRESH_FAILED_RESEALED_SHA256"
_XE: Final[str] = "EXTRA_SEAL_ENVELOPES"
_XN: Final[str] = "EXTRA_SEAL_NEXT"
# One site per moving line of 67-PREREG.md § Derived literals (`67-09-sites.py` checks the list):
# run ids, the clean manifest sha, the terminal unit record and the crash matrix's other
# terminal-record digests, plus X67-11's CLEAN_MANIFEST_LENGTH (a pre-registration miss, RESEARCH
# § 5.4). The crash-matrix key names the asserting scenario (`_g2_scenario`).
DERIVED_67: Final[tuple[Derived67, ...]] = (
    Derived67(CRASH, "BASELINE_RUN_ID", _BR, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(CRASH, "SEAL_ENVELOPES", _Q8, _D30A, _EC, 1, _C + "1", "seal:input"),
    Derived67(CRASH, "SEAL_ENVELOPES", _Q8, _DA0A, _EC, 1, _C + "2", "seal:resume_auth"),
    Derived67(CRASH, "SEAL_ENVELOPES", _Q8, _DF25, _EC, 1, _C + "3", "seal:spent"),
    Derived67(CRASH, "SEAL_ENVELOPES", _Q8, _DDF2, _EC, 1, _C + "4", "seal:race"),
    Derived67(CRASH, _SN, '    "input": "', _D58E, _EC, 1, _C + "5", "seal_next:input"),
    Derived67(
        CRASH, _SN, '    "resume_auth": "', _D364, _EC, 1, _C + "6", "seal_next:resume_auth"
    ),
    Derived67(CRASH, _SN, '    "spent": "', _D127, _EC, 1, _C + "7", "seal_next:spent"),
    Derived67(CRASH, _SN, '    "race": "', _DF25, _EC, 1, _C + "3", "seal_next:race"),
    Derived67(CRASH, _FF, _Q8, _D564, _EC, 1, _C + "8", "fresh:assembly_changed"),
    Derived67(CRASH, _FF, _Q8, _D7D1, _EC, 1, _C + "9", "fresh:assembly_refused"),
    Derived67(CRASH, _FF, _Q8, _D564, _EC, 2, _C + "8", "fresh:bound_changed"),
    Derived67(CRASH, _FF, _Q8, _D415, _EC, 1, _C + "10", "fresh:package_refused"),
    Derived67(CRASH, _FF, _Q8, _DCD9, _EC, 1, _C + "11", "fresh:raised"),
    Derived67(
        CRASH, _FN, '    "assembly_changed": "', _D8C1, _EC, 1, _C + "12",
        "fresh_next:assembly_changed",
    ),
    Derived67(
        CRASH, _FN, '    "assembly_refused": "', _D1F6, _EC, 1, _C + "13",
        "fresh_next:assembly_refused",
    ),
    Derived67(
        CRASH, _FN, '    "bound_changed": "', _D8C1, _EC, 1, _C + "12",
        "fresh_next:bound_changed",
    ),
    Derived67(
        CRASH, _FN, '    "package_refused": "', _D8C1, _EC, 1, _C + "12",
        "fresh_next:package_refused",
    ),
    Derived67(CRASH, _FN, '    "raised": "', _D8C1, _EC, 1, _C + "12", "fresh_next:raised"),
    Derived67(CRASH, "CROSSTALK_TERMINAL_SHA256", _Q4, _DF25, _E, 1, _C + "3", "crosstalk"),
    Derived67(CRASH, _XE, _Q8, _D8C1, _EC, 1, _C + "12", "extra:verify_failed"),
    Derived67(CRASH, _XE, _Q8, _D30A, _EC, 2, _C + "1", "extra:finish_blocked"),
    Derived67(CRASH, _XE, _Q8, _DCD9, _EC, 2, _C + "11", "extra:finish_failed"),
    Derived67(CRASH, _XN, _Q8, _D8C1, _EC, 2, _C + "12", "extra_next:84"),
    Derived67(CRASH, _XN, _Q8, _D8C1, _EC, 3, _C + "12", "extra_next:85"),
    Derived67(CRASH, _XN, _Q8, _DFD5, _EC, 1, _C + "14", "extra_next:88"),
    Derived67(CRASH, _XN, _Q8, _DFD5, _EC, 2, _C + "14", "extra_next:89"),
    Derived67(CRASH, _XN, _Q8, _DFD5, _EC, 3, _C + "14", "extra_next:90"),
    Derived67(CRASH, _XN, _Q8, _DFD5, _EC, 4, _C + "14", "extra_next:91"),
    Derived67(CRASH, _XN, _Q8, _DBD4, _EC, 1, _C + "15", "extra_next:92"),
    Derived67(CRASH, _XN, _Q8, _DBD4, _EC, 2, _C + "15", "extra_next:93"),
    Derived67(CRASH, _XN, _Q8, _D383, _EC, 1, _C + "16", "extra_next:94"),
    Derived67(CRASH, _XN, _Q8, _D383, _EC, 2, _C + "16", "extra_next:95"),
    Derived67(CRASH, _XN, _Q8, _D30A, _EC, 3, _C + "1", "extra_next:101"),
    Derived67(CRASH, _XN, _Q8, _D30A, _EC, 4, _C + "1", "extra_next:102"),
    Derived67(CRASH, _XN, _Q8, _DCD9, _EC, 3, _C + "11", "extra_next:103"),
    Derived67(CRASH, _XN, _Q8, _DCD9, _EC, 4, _C + "11", "extra_next:104"),
    Derived67(IDENTITY, "BASELINE_RUN_ID", _BR, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(IDENTITY, "MANIFEST_SHA256", _MS, _D33D, _E, 1, _M1, "manifest_sha256"),
    Derived67(IDENTITY, _BOUND_TEST, '    assert baseline == "', _DFCE, _E, 1, _R1, "run_id"),
    Derived67(IDENTITY, _RULE_TEST, _Q8, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(IDENTITY, _RULE_TEST, _Q8, _DC46, _E, 1, "p67_run_id_2", "run_id"),
    Derived67(LEDGER, "RUN_ID", _RI, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(LEDGER, "MANIFEST_SHA256", _MS, _D33D, _E, 1, _M1, "manifest_sha256"),
    Derived67(REPLAY, "MANIFEST_SHA256", _MS, _D33D, _E, 1, _M1, "manifest_sha256"),
    Derived67(REPLAY, "RUN_ID", _RI, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(RESUME, "RUN_ID", _RI, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(SINGLE_USE, "BASELINE_RUN_ID", _BR, _DFCE, _E, 1, _R1, "run_id"),
    Derived67(STORE_SEALED, "CLEAN_MANIFEST_SHA256", _Q4, _D33D, _E, 1, _M1, "manifest_sha256"),
    # X67-11: the clean manifest's length beside its digest (67-PREREG.md does not list it).
    Derived67(STORE_SEALED, "CLEAN_MANIFEST_LENGTH", _CML, "1513", "", 1, _M1, "manifest_length"),
    # X67-17: the ledger's consumed-record digest (67-PREREG.md does not list it).
    Derived67(
        LEDGER, _LEDGER_TEST, _CSD,
        "f84d5f476793257f39ba7a1f2dc75999136916d881f902a37f324cf345dc55c0",
        _E, 1, _M1, "consumed_sha256",
    ),
    Derived67(
        TERMINAL_TESTS, "SEALED_RECORD_SHA256", _Q4, _L991, _E, 1, "p67_sealed_record_1",
        "terminal_sha256",
    ),
)
# 67-09: the candidate paths that hold only DERIVED_67 sites (candidates from START_COMMIT_67).
GEN2_CANDIDATES: Final[tuple[str, ...]] = tuple(
    sorted({site.path for site in DERIVED_67} - {site.path for site in OUTPUTS})
)

# X<nn> is the Phase 67 id of the file Phase 64 asked about as W<nn> (D67-07: one ruling per
# changed file); X15..X18 are the GEN2_CANDIDATES in DERIVED_67 order. A file with no changed
# site gets no question in the emitted table.
PATHS_67: Final[tuple[str, ...]] = tuple(
    dict.fromkeys(
        [path for _q, path, _p, _k in WHOLE_OUTPUTS]
        + [s.path for s in OUTPUTS]
        + [s.path for s in DERIVED_67]
    )
)
QUESTION_KINDS_67: Final[dict[str, str]] = {
    f"X{k:02d}": "file" for k in range(1, len(PATHS_67) + 1)
}
PATH_OF_67: Final[dict[str, str]] = dict(zip(QUESTION_KINDS_67, PATHS_67, strict=True))
ID_OF_67: Final[dict[str, str]] = {path: qid for qid, path in PATH_OF_67.items()}
SECTION_HEADING_67: Final[str] = r"^## (X[0-9]{2}) -- (\S+)$"
HALTING_67: Final[tuple[str, ...]] = ("Stop", "Keep old")


class Site67(NamedTuple):
    """A generation-2 site. `origin` is the generation-1 site (E63 path and line, producer, key);
    its old line is that site's Phase 64-ruled line, found by value at START_COMMIT_67 plus its
    1-based position among the sites of its path holding an equal line. A 67-09 site has no
    origin; `derived` names its START_COMMIT_67 value, position and producer."""

    qid: str
    origin: Site | None
    derived: Derived67 | None = None


# R67-06: the 49 Phase 64 sites re-keyed by value identity at START_COMMIT_67, then the 52
# DERIVED_67 sites (67-09); W02 is the whole output X02 and W01 (X01) a whole output expected
# unchanged (R67-08).
OUTPUTS_67: Final[tuple[Site67, ...]] = tuple(
    Site67(ID_OF_67[s.path], s) for s in OUTPUTS
) + tuple(Site67(ID_OF_67[d.path], None, d) for d in DERIVED_67)
WHOLE_OUTPUTS_67: Final[tuple[tuple[str, str], ...]] = tuple(
    (ID_OF_67[path], path) for _q, path, _p, _k in WHOLE_OUTPUTS
)


@functools.cache
def start_bytes_67(path: str) -> bytes | None:
    """`path` at START_COMMIT_67, where every Phase 67 edit's line and old line are taken."""
    return _blob(START_COMMIT_67, path)


def rekey_sites(table: dict, base: Callable[[str], bytes | None]) -> list[dict]:
    """Each OUTPUTS_67 site in `base`: `old` is its Phase 64-ruled line (the committed table's
    `new` at its E63 path and line) and `line` the `position`-th line of `base` equal to it, where
    `position` ranks the site by E63 line among the sites of its path with that old line.
    SiteMismatch when a site has no ruled line, or the lines of `base` equal to a ruled line are
    not exactly as many as the sites holding it."""
    ruled = {
        (edit["path"], edit["line"]): edit["new"]
        for entry_ in table.values()
        if entry_["kind"] == "file"
        for edit in entry_["edits"]
    }
    groups: dict[tuple[str, str], list[Site67]] = {}
    for site in (s for s in OUTPUTS_67 if s.origin is not None):
        key = (site.origin.path, site.origin.line)
        if key not in ruled:
            raise SiteMismatch(f"{key[0]}:{key[1]} has no Phase 64-ruled line")
        groups.setdefault((site.origin.path, ruled[key]), []).append(site)
    found = []
    for (path, old), members in groups.items():
        raw = base(path)
        if raw is None:
            raise SiteMismatch(f"{path}: no bytes at the generation-2 base")
        at = [n for n, line in enumerate(raw.decode("utf-8").split("\n"), 1) if line == old]
        if len(at) != len(members):
            raise SiteMismatch(
                f"{path}: {len(at)} lines equal a ruled line of {len(members)} sites"
            )
        ordered = sorted(members, key=lambda member: member.origin.line)
        for position, (site, line) in enumerate(zip(ordered, at, strict=True), 1):
            found.append(
                {
                    "id": site.qid,
                    "path": path,
                    "line": line,
                    "old": old,
                    "position": position,
                    "origin": (site.origin.path, site.origin.line),
                }
            )
    return sorted(found, key=lambda site: (site["id"], site["line"]))


def resolve_derived(base: Callable[[str], bytes | None]) -> list[dict]:
    """67-09: each DERIVED_67 site of OUTPUTS_67 in `base`: `line` is the `position`-th line of
    `base` equal to its old line. SiteMismatch unless the lines equal to each old line are
    exactly as many as its sites and the sites' positions are 1..n."""
    groups: dict[tuple[str, str], list[Site67]] = {}
    for site in (s for s in OUTPUTS_67 if s.derived is not None):
        groups.setdefault((site.derived.path, site.derived.old), []).append(site)
    found = []
    for (path, old), members in groups.items():
        raw = base(path)
        if raw is None:
            raise SiteMismatch(f"{path}: no bytes at the generation-2 base")
        at = [n for n, line in enumerate(raw.decode("utf-8").split("\n"), 1) if line == old]
        positions = sorted(site.derived.position for site in members)
        if len(at) != len(members) or positions != list(range(1, len(members) + 1)):
            raise SiteMismatch(
                f"{path}: {len(at)} lines equal a derived line of {len(members)} sites"
                f" at positions {positions}"
            )
        for site in members:
            derived = site.derived
            found.append(
                {
                    "constant": derived.constant,
                    "family": derived.family,
                    "id": site.qid,
                    "key": derived.key,
                    "line": at[derived.position - 1],
                    "old": old,
                    "origin": None,
                    "path": path,
                    "position": derived.position,
                    "prefix": derived.prefix,
                    "producer": derived.producer,
                    "suffix": derived.suffix,
                }
            )
    return sorted(found, key=lambda site: (site["id"], site["line"]))


@functools.cache
def derived_sites_67() -> tuple[dict, ...]:
    """67-09: the DERIVED_67 sites at START_COMMIT_67."""
    return tuple(resolve_derived(start_bytes_67))


@functools.cache
def sites_67() -> tuple[dict, ...]:
    """The OUTPUTS_67 sites at START_COMMIT_67: the generation-1 sites from the committed Phase 64
    table (read only) and the DERIVED_67 sites, by id then line."""
    _admitted, table = committed_admission()
    found = rekey_sites(table, start_bytes_67) + list(derived_sites_67())
    return tuple(sorted(found, key=lambda site: (site["id"], site["line"])))


def phase_67_table(fresh: dict, sites: tuple | None = None, base: Callable | None = None) -> dict:
    """The EDITS_TABLE_67 document of a fresh generation-2 regeneration against START_COMMIT_67:
    one `file` question per OUTPUTS_67 path whose sites or whole bytes change, none otherwise."""
    sites = sites_67() if sites is None else sites
    base = start_bytes_67 if base is None else base
    new_at = {(site["path"], site["line"]): site["new"] for site in fresh["sites"]}
    derived_at = {(site["path"], site["line"]): site["new"] for site in fresh["derived"]}
    questions = {}
    for qid, path in PATH_OF_67.items():
        edits: list[dict] = []
        whole = None
        if path in _WHOLE_OWNER:
            old, new = base(path), fresh["files"][path]
            if old != new:
                whole = {
                    "new_length": len(new),
                    "new_sha256": _sha(new),
                    "old_length": None if old is None else len(old),
                    "old_sha256": None if old is None else _sha(old),
                }
        for site in (s for s in sites if s["path"] == path):
            if site["origin"] is None:
                new = derived_at[(site["path"], site["line"])]
            else:
                new = new_at[tuple(site["origin"])]
            if new != site["old"]:
                edits.append({"line": site["line"], "new": new, "old": site["old"]})
        if edits or whole is not None:
            questions[qid] = {"edits": edits, "kind": "file", "path": path, "whole": whole}
    return {"questions": questions, "start_commit": START_COMMIT_67, "version": 1}


def emit_67_bytes(fresh: dict) -> bytes:
    """The bytes `--emit67` writes: the table document, sorted keys, indent 2, one final LF."""
    return (json.dumps(phase_67_table(fresh), indent=2, sort_keys=True) + "\n").encode("utf-8")


def edits_table_67(raw: bytes) -> dict:
    """{X id: {"path", "edits", "whole"}} from EDITS_TABLE_67 bytes (each edit given its path);
    TableError unless version 1 at START_COMMIT_67 with every question a `file` question of its
    own id's path; NoOpEdit for an edit or whole entry that changes nothing."""
    try:
        document = json.loads(raw.decode("utf-8"))
        questions = dict(document["questions"])
    except (ValueError, KeyError, TypeError) as exc:
        raise TableError(f"the Phase 67 edits table does not parse: {exc!r}") from exc
    if document.get("version") != 1 or document.get("start_commit") != START_COMMIT_67:
        raise TableError("the Phase 67 edits table is not version 1 at START_COMMIT_67")
    table: dict = {}
    for qid, question in questions.items():
        path = PATH_OF_67.get(qid)
        if path is None or question.get("path") != path or question.get("kind") != "file":
            raise TableError(f"question {qid!r} is not the Phase 67 file question of its path")
        edits = [{**edit, "path": path} for edit in question.get("edits") or []]
        for edit in edits:
            if edit["new"] == edit["old"]:
                raise NoOpEdit(f"{qid}: {path}:{edit['line']} has new == old")
        whole = question.get("whole")
        if whole is not None and whole["new_sha256"] == whole["old_sha256"]:
            raise NoOpEdit(f"{qid}: whole entry {path} has new_sha256 == old_sha256")
        table[qid] = {"edits": edits, "path": path, "whole": whole}
    return table


def halt_reasons_67(text: str) -> list[str]:
    """D67-03 / R67-07: one reason per line of the Phase 67 record that halts the phase -- a
    heading not of the form `## X<nn> -- <path>`, a selected `Not ruled.`, a selected `Stop` or a
    selected `Keep old` (` (Recommended)` stripped)."""
    return _halt_reasons(text, SECTION_HEADING_67, HALTING_67)


def admitted_ids_67(text: str) -> set[str]:
    """The Phase 67 ids whose one selected label is `Accept` (` (Recommended)` stripped); the
    generation-1 parser over the Phase 67 id set, which also refuses a heading whose path is not
    its id's path."""
    return _admitted_ids(text, SECTION_HEADING_67, QUESTION_KINDS_67, "Phase 67", PATH_OF_67)


def committed_67() -> tuple[str | None, bytes | None]:
    """(Phase 67 rulings record text, edits table bytes) at HEAD; None for an absent one."""
    record = _blob("HEAD", RULINGS_RECORD_67)
    return (None if record is None else record.decode("utf-8")), _blob("HEAD", EDITS_TABLE_67)


def committed_reask_67() -> tuple[str | None, bytes | None]:
    """X67-18: (re-ask record text, packet addendum bytes) at HEAD; None for an absent one."""
    reask = _blob("HEAD", RULINGS_REASK_67)
    return (None if reask is None else reask.decode("utf-8")), _blob("HEAD", PACKET_REASK_67)


def committed_halts_67() -> list[str]:
    """WR67-01: the halt reasons of the committed Phase 67 record with its committed re-ask
    record; [] while the record is absent; a RecordError is itself one `Phase 67: ` reason."""
    record, _raw = committed_67()
    if record is None:
        return []
    try:
        return reasked_67(record, *committed_reask_67())[1]
    except RecordError as exc:
        return [f"Phase 67: {exc}"]


def _without_sections_67(text: str, ids: frozenset[str]) -> str:
    """`text` without the `## X<nn> -- <path>` sections of `ids` (heading up to the next `## `)."""
    kept, dropping = [], False
    for line in text.split("\n"):
        if line.startswith("## "):
            match = re.match(SECTION_HEADING_67, line.rstrip("\r"))
            dropping = match is not None and match.group(1) in ids
        if not dropping:
            kept.append(line)
    return "\n".join(kept)


def reasked_67(
    record: str, reask: str | None, packet: bytes | None
) -> tuple[set[str], list[str]]:
    """X67-18: (admitted ids, halt reasons) of the Phase 67 record with the REASK_IDS_67 sections
    replaced by the re-ask record. The record's own sections of those ids never admit and never
    halt; while the re-ask record is absent, or names no such id, that id is not admitted.
    RecordError unless the re-ask record has exactly one REASK_PACKET_LINE citing the sha256 of
    the committed addendum `packet`, and only sections of REASK_IDS_67, each at most once."""
    ids = REASK_IDS_67
    base = _without_sections_67(record, ids)
    admitted, halts = admitted_ids_67(base), halt_reasons_67(base)
    if reask is None:
        return admitted, halts
    cited = [
        line.rstrip("\r")[len(REASK_PACKET_LINE) :]
        for line in reask.split("\n")
        if line.startswith(REASK_PACKET_LINE)
    ]
    if len(cited) != 1:
        raise RecordError(f"the re-ask record has {len(cited)} packet addendum lines, not 1")
    if packet is None or cited[0] != f"`{_sha(packet)}`":
        raise RecordError("the re-ask record does not cite the committed packet addendum")
    kinds = {qid: QUESTION_KINDS_67[qid] for qid in sorted(ids)}
    admitted |= _admitted_ids(reask, SECTION_HEADING_67, kinds, "Phase 67 re-ask", PATH_OF_67)
    return admitted, halts + halt_reasons_67(reask)


def presence_67_problems(record: str | None, raw: bytes | None) -> list[str]:
    """R67-06: the record and the edits table are both committed or both absent."""
    if (record is None) != (raw is None):
        pair = (RULINGS_RECORD_67, EDITS_TABLE_67)
        present, absent = pair if raw is None else pair[::-1]
        return [f"{present} is committed but {absent} is not (both or neither)"]
    return []


def question_bytes_67(question: dict, before: bytes | None, fresh: dict) -> bytes:
    """One Phase 67 question applied: the fresh whole bytes, or its edits over `before`."""
    if question["whole"] is not None:
        return fresh["files"][question["path"]]
    return apply_edits(before, question["edits"])


def table_drift_67(table: dict, fresh: dict) -> list[str]:
    """Every question of `table` that is not the emit of `fresh`, and every question of the emit
    that `table` lacks."""
    emitted = edits_table_67(emit_67_bytes(fresh))
    drift = [
        f"{qid}: the recorded edits differ from a fresh regeneration"
        for qid in sorted(table)
        if table[qid] != emitted.get(qid)
    ]
    drift += [f"{qid}: a fresh regeneration changes it, the table has no question" for qid in
              sorted(set(emitted) - set(table))]
    return drift


def _section_lines_67(text: str) -> dict[str, tuple[str, list[str]]]:
    """CR67-01: {id: (heading path, body lines up to the next `## `)} for each
    SECTION_HEADING_67 heading of `text` (trailing CR stripped); RecordError on a repeated id."""
    lines = [line.rstrip("\r") for line in text.split("\n")]
    sections: dict[str, tuple[str, list[str]]] = {}
    for index, line in enumerate(lines):
        match = re.match(SECTION_HEADING_67, line)
        if match is None:
            continue
        qid = match.group(1)
        if qid in sections:
            raise RecordError(f"{qid}: 2 sections")
        body = list(itertools.takewhile(lambda x: not x.startswith("## "), lines[index + 1 :]))
        sections[qid] = (match.group(2), body)
    return sections


def _citation_problem_67(text: str, packet: bytes, what: str) -> str | None:
    """CR67-01: None when the lines of `text` before its first `## ` line cite exactly one
    64-hex value and it is the sha256 of `packet`; else the problem."""
    preamble = itertools.takewhile(lambda x: not x.startswith("## "), text.split("\n"))
    cited = [value for line in preamble for value in re.findall(HEX64_67, line)]
    if len(cited) != 1:
        return f"the {what} preamble cites {len(cited)} sha256 values, not 1"
    if cited[0] != _sha(packet):
        return f"the {what} does not cite the sha256 of its packet"
    return None


def _question_shows_67(line: str, length: int, sha: str) -> bool:
    """CR67-01: whether a ruled question line shows the after-bytes `length` and `sha`."""
    return f"-> {length} B sha256 {sha[:8]};" in line


def packet_after_67(packet: bytes, ids: set | frozenset) -> dict[str, tuple[int, str]]:
    """CR67-01: {id: (after length, after sha256)} from the one `- After:` line of each id's
    `## X<nn> -- <path>` section of `packet`; RecordError for a missing section, a section naming
    another path, a section without exactly one after line, or a malformed after line."""
    sections = _section_lines_67(packet.decode("utf-8"))
    found = {}
    for qid in sorted(ids):
        if qid not in sections:
            raise RecordError(f"{qid}: the packet has no section for {PATH_OF_67.get(qid)}")
        path, body = sections[qid]
        if path != PATH_OF_67.get(qid):
            raise RecordError(f"{qid}: the packet section names {path!r}")
        after = [line for line in body if line.startswith("- After:")]
        if len(after) != 1:
            raise RecordError(f"{qid}: {len(after)} after lines in the packet section")
        match = re.match(AFTER_LINE_67, after[0])
        if match is None:
            raise RecordError(f"{qid}: the packet's after line is malformed")
        found[qid] = (int(match.group(1)), match.group(2))
    return found


def ruled_after_67(
    record: str, packet: bytes | None, reask: str | None, reask_packet: bytes | None
) -> dict[str, tuple[int, str]]:
    """CR67-01 (X67-23): {id: (length, sha256)} of the after-bytes each ruled question was shown.
    Every section of `record` but REASK_IDS_67 is read from `packet`, every section of `reask`
    from `reask_packet`; each record cites its packet's sha256 once before its first `## ` line,
    and the one question line of the section that rules an id shows its value. RecordError
    otherwise (fail-closed)."""
    if packet is None:
        raise RecordError("the Phase 67 packet is not committed")
    problem = _citation_problem_67(record, packet, "rulings record")
    if problem is not None:
        raise RecordError(problem)
    rulers = {
        qid: body
        for qid, (_path, body) in _section_lines_67(record).items()
        if qid not in REASK_IDS_67
    }
    ruled = packet_after_67(packet, set(rulers))
    if reask is not None:
        if reask_packet is None:
            raise RecordError("the re-ask packet is not committed")
        problem = _citation_problem_67(reask, reask_packet, "re-ask record")
        if problem is not None:
            raise RecordError(problem)
        reask_rulers = {qid: body for qid, (_path, body) in _section_lines_67(reask).items()}
        ruled.update(packet_after_67(reask_packet, set(reask_rulers)))
        rulers.update(reask_rulers)
    for qid in sorted(ruled):
        questions = [line for line in rulers[qid] if line.startswith(QUESTION_LINE_67)]
        if len(questions) != 1:
            raise RecordError(f"{qid}: {len(questions)} question lines in the record section")
        if not _question_shows_67(questions[0], *ruled[qid]):
            raise RecordError(f"{qid}: the ruled question does not show the packet's after-bytes")
    return ruled


def committed_ruled_67() -> dict[str, tuple[int, str]]:
    """CR67-01: ruled_after_67 over the committed record, re-ask record and both packets at HEAD;
    RecordError while the record is absent."""
    record, _raw = committed_67()
    if record is None:
        raise RecordError("the Phase 67 rulings record is not committed")
    reask, reask_packet = committed_reask_67()
    return ruled_after_67(record, _blob("HEAD", PACKET_67), reask, reask_packet)


def ruled_after_problem_67(qid: str, after: bytes, ruled: dict) -> str | None:
    """CR67-01: None when `after` is the (length, sha256) the ruling of `qid` was shown."""
    if qid not in ruled:
        return f"{qid}: no ruled question shows its after-bytes"
    length, sha = ruled[qid]
    if (len(after), _sha(after)) != (length, sha):
        return (
            f"{qid}: the after-bytes {_describe(after)} are not the {length} B sha256"
            f" {sha[:16]} its ruling was shown"
        )
    return None


def _start_problem_67(path: str, qid: str, pre: dict) -> str | None:
    """WR67-02: phase_67_step's START_COMMIT_67 problem for `path` before `qid`, or None."""
    if pre.get(path) != start_bytes_67(path):
        return f"{path}: before {qid} it is not its START_COMMIT_67 bytes"
    return None


def phase_67_step(
    pre: dict,
    fresh: dict,
    record: str | None,
    raw: bytes | None,
    *,
    reask: tuple[str | None, bytes | None] = (None, None),
    ruled: dict | None = None,
) -> tuple[dict, list[str]]:
    """R67-06: `pre` (the frozen Phase 64 tree carried through the chain) with the admitted
    Phase 67 ids applied, and one problem per way the step is unfounded: exactly one of the record
    and the table committed, a record or table that does not parse, an admitted id the table does
    not hold or whose recorded question is not the emit of `fresh` (drift), or a touched path whose
    `pre` bytes are not its START_COMMIT_67 bytes. Both absent: `pre` unchanged, no problem.
    X67-19: `reask` is the (re-ask record, packet addendum) pair ruling REASK_IDS_67; callers that
    pass the committed record pass committed_reask_67(), a synthetic record keeps (None, None).
    CR67-01 (X67-23): an id whose after-bytes are not the `ruled` (default committed_ruled_67())
    bytes its ruled question was shown is a problem and its path keeps its `pre` bytes."""
    problems = presence_67_problems(record, raw)
    if problems or record is None or raw is None:
        return dict(pre), problems
    try:
        admitted, _halts = reasked_67(record, *reask)  # X67-18, X67-19
        table = edits_table_67(raw)
        emitted = edits_table_67(emit_67_bytes(fresh))
        ruled = committed_ruled_67() if ruled is None else ruled  # CR67-01
    except (RecordError, TableError, NoOpEdit, SiteMismatch) as exc:
        return dict(pre), [f"Phase 67: {exc}"]
    expected = dict(pre)
    for qid in sorted(admitted):
        if qid not in table:
            problems.append(f"{qid}: admitted, but the Phase 67 edits table has no question")
        elif table[qid] != emitted.get(qid):
            problems.append(f"{qid}: the recorded edits differ from a fresh regeneration")
        elif pre.get(table[qid]["path"]) != start_bytes_67(table[qid]["path"]):
            path = table[qid]["path"]
            problems.append(f"{path}: before {qid} it is not its START_COMMIT_67 bytes")
        else:
            path = table[qid]["path"]
            try:
                after = question_bytes_67(table[qid], pre[path], fresh)
            except SiteMismatch as exc:
                problems.append(f"{qid}: {exc}")
            else:
                problem = ruled_after_problem_67(qid, after, ruled)  # CR67-01
                if problem is None:
                    expected[path] = after
                else:
                    problems.append(problem)
    return expected, problems


def frozen_67_step(pre: dict, *, ruled: dict | None = None) -> tuple[dict, list[str]]:
    """Generation 3 (Phase 69, P69-A1, DOUT-01): phase_67_step frozen from committed data only.
    `pre` with each admitted Phase 67 id's path at its START_COMMIT_69 bytes (the frozen Phase 67
    tree, R69-05; never the working tree), accepted only when their (length, sha256) are the
    after-bytes its ruled question was shown (`ruled`, default committed_ruled_67(); CR67-01). The
    admission readers are phase_67_step's (committed_67() and the re-ask record); its presence,
    parse, table and START_COMMIT_67 problems are kept. A mismatch is one problem naming the path,
    the id and both digests, and the path keeps its `pre` bytes; a path of a non-admitted id keeps
    its `pre` (chained) bytes. It never regenerates. The tree is compared by
    admitted_tree_problems' output comparison (R69-05)."""
    record, raw = committed_67()
    problems = presence_67_problems(record, raw)
    if problems or record is None or raw is None:
        return dict(pre), problems
    try:
        admitted, _halts = reasked_67(record, *committed_reask_67())  # X67-18, X67-19
        table = edits_table_67(raw)
        ruled = committed_ruled_67() if ruled is None else ruled  # CR67-01
    except (RecordError, TableError, NoOpEdit) as exc:
        return dict(pre), [f"Phase 67: {exc}"]
    final = dict(pre)
    for qid in sorted(admitted):
        if qid not in table:
            problems.append(f"{qid}: admitted, but the Phase 67 edits table has no question")
            continue
        path = table[qid]["path"]
        start = _start_problem_67(path, qid, pre)  # WR67-02
        if start is not None:
            problems.append(start)
            continue
        data = start_bytes_69(path)  # R69-05: the frozen Phase 67 tree
        if qid not in ruled:
            problems.append(f"{path}: {qid} has no ruled after-bytes")
        elif data is None or (len(data), _sha(data)) != tuple(ruled[qid]):
            length, sha = ruled[qid]
            problems.append(
                f"{path}: {qid} START_COMMIT_69 bytes {_describe(data)} are not its ruled after"
                f" {length} B sha256 {sha[:16]}"
            )
        else:
            final[path] = data
    return final, problems


def apply_plan_67(
    ids: list[str],
    admitted: set,
    table: dict,
    fresh: dict,
    tree: dict,
    pre: dict,
    *,
    halts: list,
    ruled: dict | None = None,
) -> dict:
    """{path: bytes} to write for the Phase 67 `ids`; ApplyRefused for a halting committed record
    (`halts`, D67-03), an id not admitted or without a question, drift of any question from a
    fresh regeneration, or a touched path whose tree bytes are neither its `pre` bytes nor its
    bytes with the question applied. WR67-02: a path whose `pre` bytes are not its
    START_COMMIT_67 bytes; CR67-01 (X67-23): ruled after-bytes that cannot be read, or an id
    whose after-bytes are not the `ruled` (default committed_ruled_67()) bytes it was shown."""
    if halts:
        raise ApplyRefused("the committed Phase 67 record halts (D67-03): " + "; ".join(halts))
    for qid in ids:
        if qid not in admitted:
            raise ApplyRefused(f"{qid} is not admitted by the committed Phase 67 record")
        if qid not in table:
            raise ApplyRefused(f"{qid} has no entry in the committed Phase 67 edits table")
    drift = table_drift_67(table, fresh)
    if drift:
        raise ApplyRefused("drift (a STOP): " + "; ".join(drift))
    if ruled is None:
        try:
            ruled = committed_ruled_67()  # CR67-01
        except RecordError as exc:
            raise ApplyRefused(f"the ruled after-bytes cannot be read: {exc}") from exc
    planned = {}
    for qid in ids:
        path = table[qid]["path"]
        before = pre[path]
        start = _start_problem_67(path, qid, pre)  # WR67-02
        if start is not None:
            raise ApplyRefused(start)
        after = question_bytes_67(table[qid], before, fresh)
        problem = ruled_after_problem_67(qid, after, ruled)  # CR67-01
        if problem is not None:
            raise ApplyRefused(problem)
        if tree.get(path) not in (before, after):
            raise ApplyRefused(f"{path}: the tree holds neither its bytes before {qid} nor after")
        planned[path] = after
    return planned


# ---------------------------------------------------------------------------------------------
# Generation 3, second half (Phase 69, P69-A1, DOUT-01): Phase 69 sites, the edits table, the
# record, --emit69 and --apply69
# ---------------------------------------------------------------------------------------------

# 69-PREREG.md § Moved sites: the label moves every generation-1 terminal-record digest or length
# site and every generation-2 terminal-record digest site (the crash matrix's derived digests and
# the terminal unit record), and no other site; the record test checks both directions.
MOVED_KEYS_69: Final[frozenset[str]] = frozenset({"terminal_sha256", "terminal_length"})


def _path_67(site: Site67) -> str:
    """The path of a generation-1 or generation-2 site."""
    return site.origin.path if site.origin is not None else site.derived.path


def _constant_67(site: Site67) -> str:
    """The owning constant (or asserting test) of a generation-1 or generation-2 site."""
    return site.origin.constant if site.origin is not None else site.derived.constant


def _moves_69(site: Site67) -> bool:
    """Whether a site of OUTPUTS_67 is a Phase 69 site: a terminal-record digest or length."""
    if site.origin is not None:
        return site.origin.key in MOVED_KEYS_69
    derived = site.derived
    return derived.key in MOVED_KEYS_69 or derived.producer.startswith(_C)


OUTPUTS_69: Final[tuple[Site67, ...]] = tuple(site for site in OUTPUTS_67 if _moves_69(site))
# Y<nn> numbers the moved files in PATHS_67 order (TERMINAL_GOLDEN, the one whole output, first).
PATHS_69: Final[tuple[str, ...]] = tuple(
    path
    for path in PATHS_67
    if path == TERMINAL_GOLDEN or path in {_path_67(site) for site in OUTPUTS_69}
)
QUESTION_KINDS_69: Final[dict[str, str]] = {
    f"Y{k:02d}": "file" for k in range(1, len(PATHS_69) + 1)
}
PATH_OF_69: Final[dict[str, str]] = dict(zip(QUESTION_KINDS_69, PATHS_69, strict=True))
ID_OF_69: Final[dict[str, str]] = {path: qid for qid, path in PATH_OF_69.items()}
SECTION_HEADING_69: Final[str] = r"^## (Y[0-9]{2}) -- (\S+)$"
# A selected Stop always halts; a selected Keep old halts only when the tree has changed its path
# (halt_reasons_69), because a kept file must still hold its START_COMMIT_69 bytes.
HALTING_69: Final[tuple[str, ...]] = ("Stop",)
KEEP_OLD_69: Final[str] = "Keep old"
# R69-03 admits the three HAND lines of tests/test_run_service_terminal.py (69-PREREG.md § Moved
# sites); R69-05 routes them: they are this named overlay, carried by that file's Phase 69
# question and written by `--apply69` with its edits (R69-05 supersedes R69-03's "no harness site
# is added"). Generated from the HAND lines by 69-14's overlay script, never retyped.
HAND_OVERLAY_69: Final[dict[str, tuple[dict, ...]]] = {
    TERMINAL_TESTS: (
        {
            "line": 86,
            "new": "SEALED_RECORD_LENGTH: Final[int] = 10137",
            "old": "SEALED_RECORD_LENGTH: Final[int] = 9862",
            "rulings": "R69-03, R69-05",
        },
        {
            "line": 427,
            "new": "    assert len(mutations) == 48",
            "old": "    assert len(mutations) == 47",
            "rulings": "R69-03, R69-05",
        },
        {
            "line": 428,
            "new": "    assert len({label for label, _record in mutations}) == 48",
            "old": "    assert len({label for label, _record in mutations}) == 47",
            "rulings": "R69-03, R69-05",
        },
    ),
}


@functools.cache
def start_bytes_69(path: str) -> bytes | None:
    """`path` at START_COMMIT_69, where every Phase 69 edit's line and old line are taken."""
    return _blob(START_COMMIT_69, path)


def _ruled_lines_67() -> dict[tuple[str, int], str]:
    """{(path, START_COMMIT_67 line): new line} of each edit of an admitted Phase 67 id (the
    committed record with its re-ask record, and the committed table); {} while either is
    absent."""
    record, raw = committed_67()
    # IN67-05: kept on purpose; it serves helper callers with absent records.
    if record is None or raw is None:
        return {}
    admitted = reasked_67(record, *committed_reask_67())[0]
    table = edits_table_67(raw)
    return {
        (edit["path"], edit["line"]): edit["new"]
        for qid in sorted(admitted)
        if qid in table
        for edit in table[qid]["edits"]
    }


def _site_fields_69(
    site: dict, kind: str, base_line: int, line_67: int, facts: Site | None
) -> dict:
    """The fields a re-keyed site carries besides its START_COMMIT_69 line and old line: those of
    its generation-1 Site `facts`, else those of its derived site."""
    return {
        "base_line": base_line,
        "constant": facts.constant if facts is not None else site["constant"],
        "id": ID_OF_69.get(site["path"]),
        "key": facts.key if facts is not None else site["key"],
        "kind": kind,
        "line_67": line_67,
        "origin": site["origin"],
        "path": site["path"],
        "producer": facts.producer if facts is not None else site["producer"],
    }


@functools.cache
def rekeyed_sites_69() -> tuple[dict, ...]:
    """Every OUTPUTS_67 site at START_COMMIT_69. Its old line is its line after Phase 67: the
    admitted Phase 67 edit's new line at its START_COMMIT_67 line, else its START_COMMIT_67 line.
    A generation-1 site is found by the existing `rekey_sites`, handed a table that names that
    line at the site's E63 path and line; a derived site by its old line and its rank, by
    START_COMMIT_67 line, among the derived sites of its path holding that line. `phase_69`
    marks the OUTPUTS_69 sites. SiteMismatch as in rekey_sites."""
    ruled = _ruled_lines_67()
    sites = sites_67()
    after_67 = {(s["path"], s["line"]): ruled.get((s["path"], s["line"]), s["old"]) for s in sites}
    of_origin = {tuple(s["origin"]): s for s in sites if s["origin"] is not None}
    edits = [
        {"path": key[0], "line": key[1], "new": after_67[(site["path"], site["line"])]}
        for key, site in of_origin.items()
    ]
    gen1 = {(s.path, s.line): s for s in OUTPUTS}
    chosen = {(s.origin.path, s.origin.line) for s in OUTPUTS_69 if s.origin is not None}
    chosen_derived = {
        (s.derived.path, s.derived.old, s.derived.position)
        for s in OUTPUTS_69
        if s.derived is not None
    }
    found = []
    for site in rekey_sites({"P67": {"kind": "file", "edits": edits}}, start_bytes_69):
        key = tuple(site["origin"])
        fields = _site_fields_69(site, "gen1", key[1], of_origin[key]["line"], gen1[key])
        moves = key in chosen
        found.append({**fields, "line": site["line"], "old": site["old"], "phase_69": moves})
    groups: dict[tuple[str, str], list[dict]] = {}
    for site in (s for s in sites if s["origin"] is None):
        groups.setdefault((site["path"], after_67[(site["path"], site["line"])]), []).append(site)
    for (path, old), members in groups.items():
        raw = start_bytes_69(path)
        if raw is None:
            raise SiteMismatch(f"{path}: no bytes at START_COMMIT_69")
        at = [n for n, line in enumerate(raw.decode("utf-8").split("\n"), 1) if line == old]
        if len(at) != len(members):
            raise SiteMismatch(
                f"{path}: {len(at)} lines equal a derived line of {len(members)} sites"
            )
        ordered = sorted(members, key=lambda member: member["line"])
        for site, line in zip(ordered, at, strict=True):
            fields = _site_fields_69(site, "derived", site["line"], site["line"], None)
            moves = (path, site["old"], site["position"]) in chosen_derived
            found.append({**fields, "line": line, "old": old, "phase_69": moves})
    return tuple(sorted(found, key=lambda site: (site["path"], site["line"])))


@functools.cache
def sites_69() -> tuple[dict, ...]:
    """The OUTPUTS_69 sites at START_COMMIT_69, by id then line."""
    found = [site for site in rekeyed_sites_69() if site["phase_69"]]
    return tuple(sorted(found, key=lambda site: (site["id"], site["line"])))


def _new_69(fresh: dict, site: dict) -> str:
    """A re-keyed site's line from the fresh regeneration: a generation-1 site's from its producer
    (by E63 path and line), a derived site's from its 67-09 producer (by START_COMMIT_67 line)."""
    if site["origin"] is None:
        at = {(s["path"], s["line"]): s["new"] for s in fresh["derived"]}
        return at[(site["path"], site["line_67"])]
    return {(s["path"], s["line"]): s["new"] for s in fresh["sites"]}[tuple(site["origin"])]


def phase_69_table(fresh: dict, sites: tuple | None = None, base: Callable | None = None) -> dict:
    """The EDITS_TABLE_69 document of a fresh regeneration against START_COMMIT_69: one `file`
    question per PATHS_69 path whose sites or whole bytes change, none otherwise. R69-05: a
    question whose path is in HAND_OVERLAY_69 also carries `overlay`, its entries; no other
    question carries the key."""
    sites = sites_69() if sites is None else sites
    base = start_bytes_69 if base is None else base
    new_at = {(site["path"], site["line"]): site["new"] for site in fresh["sites"]}
    derived_at = {(site["path"], site["line"]): site["new"] for site in fresh["derived"]}
    questions = {}
    for qid, path in PATH_OF_69.items():
        edits: list[dict] = []
        whole = None
        if path in _WHOLE_OWNER:
            old, new = base(path), fresh["files"][path]
            if old != new:
                whole = {
                    "new_length": len(new),
                    "new_sha256": _sha(new),
                    "old_length": None if old is None else len(old),
                    "old_sha256": None if old is None else _sha(old),
                }
        for site in (s for s in sites if s["path"] == path):
            if site["origin"] is None:
                new = derived_at[(site["path"], site["line_67"])]
            else:
                new = new_at[tuple(site["origin"])]
            if new != site["old"]:
                edits.append({"line": site["line"], "new": new, "old": site["old"]})
        overlay = [dict(entry_) for entry_ in HAND_OVERLAY_69.get(path, ())]  # R69-05
        if edits or whole is not None or overlay:
            question = {"edits": edits, "kind": "file", "path": path, "whole": whole}
            if overlay:
                question["overlay"] = overlay
            questions[qid] = question
    return {"questions": questions, "start_commit": START_COMMIT_69, "version": 1}


def emit_69_bytes(fresh: dict) -> bytes:
    """The bytes `--emit69` writes: the table document, sorted keys, indent 2, one final LF."""
    return (json.dumps(phase_69_table(fresh), indent=2, sort_keys=True) + "\n").encode("utf-8")


def _entry_69(qid: str, kind: str, entry_: object, keys: tuple[str, ...]) -> dict:
    """CR69-IN-06: `entry_` when it is a dict holding every key of `keys`, else TableError naming
    the question (never a KeyError or TypeError from the read that follows)."""
    if not isinstance(entry_, dict) or any(key not in entry_ for key in keys):
        raise TableError(f"question {qid!r} has a malformed {kind} entry")
    return entry_


def edits_table_69(raw: bytes) -> dict:
    """{Y id: {"path", "edits", "overlay", "whole"}} from EDITS_TABLE_69 bytes (each edit and
    overlay entry given its path; `overlay` [] when absent, R69-05); TableError unless version 1
    at START_COMMIT_69 with every question a `file` question of its own id's path, or for an
    overlay on a whole question; NoOpEdit for an edit, overlay entry or whole entry that changes
    nothing; TableError for a malformed one (CR69-IN-06), and for a question that is not an
    object or an edits/overlay that is not a list (CR71-IN-04, R72-02)."""
    try:
        document = json.loads(raw.decode("utf-8"))
        questions = dict(document["questions"])
    except (ValueError, KeyError, TypeError) as exc:
        raise TableError(f"the Phase 69 edits table does not parse: {exc!r}") from exc
    if document.get("version") != 1 or document.get("start_commit") != START_COMMIT_69:
        raise TableError("the Phase 69 edits table is not version 1 at START_COMMIT_69")
    table: dict = {}
    for qid, question in questions.items():
        if type(question) is not dict:
            raise TableError(f"question {qid!r} is not an object")
        path = PATH_OF_69.get(qid)
        if path is None or question.get("path") != path or question.get("kind") != "file":
            raise TableError(f"question {qid!r} is not the Phase 69 file question of its path")
        containers: dict[str, list] = {}
        for name in ("edits", "overlay"):
            value = question.get(name)
            value = [] if value is None else value
            if type(value) is not list:
                raise TableError(f"question {qid!r} {name} is not a list")
            containers[name] = value
        edits = [
            {**_entry_69(qid, "edit", edit, ("line", "old", "new")), "path": path}
            for edit in containers["edits"]
        ]
        for edit in edits:
            if edit["new"] == edit["old"]:
                raise NoOpEdit(f"{qid}: {path}:{edit['line']} has new == old")
        whole = question.get("whole")
        if whole is not None:
            _entry_69(qid, "whole", whole, ("old_sha256", "new_sha256"))
        if whole is not None and whole["new_sha256"] == whole["old_sha256"]:
            raise NoOpEdit(f"{qid}: whole entry {path} has new_sha256 == old_sha256")
        overlay = [
            {**_entry_69(qid, "overlay", entry_, ("line", "old", "new")), "path": path}
            for entry_ in containers["overlay"]
        ]
        if overlay and whole is not None:
            raise TableError(f"question {qid!r} carries an overlay on a whole entry")
        for entry_ in overlay:
            if entry_["new"] == entry_["old"]:
                raise NoOpEdit(f"{qid}: overlay {path}:{entry_['line']} has new == old")
        table[qid] = {"edits": edits, "overlay": overlay, "path": path, "whole": whole}
    return table


def _section_lines_69(text: str) -> dict[str, tuple[str, list[str]]]:
    """{id: (heading path, body lines up to the next `## `)} for each SECTION_HEADING_69 heading
    of `text` (trailing CR stripped); RecordError on a repeated id."""
    lines = [line.rstrip("\r") for line in text.split("\n")]
    sections: dict[str, tuple[str, list[str]]] = {}
    for index, line in enumerate(lines):
        match = re.match(SECTION_HEADING_69, line)
        if match is None:
            continue
        qid = match.group(1)
        if qid in sections:
            raise RecordError(f"{qid}: 2 sections")
        body = list(itertools.takewhile(lambda x: not x.startswith("## "), lines[index + 1 :]))
        sections[qid] = (match.group(2), body)
    return sections


def _kept_old_69(text: str) -> list[str]:
    """The ids of `text` whose selected label is `Keep old` (` (Recommended)` stripped)."""
    kept = []
    for qid, (_path, body) in _section_lines_69(text).items():
        for line in (x for x in body if x.startswith(SELECTED)):
            rest = line[len(SELECTED) :]
            quoted = len(rest) >= 2 and rest[0] == '"' and rest[-1] == '"'
            if quoted and rest[1:-1].removesuffix(RECOMMENDED) == KEEP_OLD_69:
                kept.append(qid)
    return kept


def halt_reasons_69(text: str, tree: Callable[[str], bytes | None] | None = None) -> list[str]:
    """DOUT-01: one reason per line of the Phase 69 record that halts the phase -- a heading not
    of the form `## Y<nn> -- <path>`, a selected `Not ruled.` or a selected `Stop` (` (Recommended)`
    stripped) -- then one per `Keep old` id whose path in `tree` (default the working tree) is not
    its START_COMMIT_69 bytes. A repeated section is itself one reason."""
    read = _tree_bytes if tree is None else tree
    reasons = _halt_reasons(text, SECTION_HEADING_69, HALTING_69)
    try:
        kept = _kept_old_69(text)
    except RecordError as exc:
        return [*reasons, f"Phase 69: {exc}"]
    for qid in kept:
        path = PATH_OF_69.get(qid)
        if path is not None and read(path) != start_bytes_69(path):
            reasons.append(f"Keep old: {qid} {path} is not its START_COMMIT_69 bytes in the tree")
    return reasons


def admitted_ids_69(text: str) -> set[str]:
    """The Phase 69 ids whose one selected label is `Accept` (` (Recommended)` stripped); the
    generation-1 parser over the Phase 69 id set, which also refuses a heading whose path is not
    its id's path."""
    return _admitted_ids(text, SECTION_HEADING_69, QUESTION_KINDS_69, "Phase 69", PATH_OF_69)


def committed_69() -> tuple[str | None, bytes | None]:
    """(Phase 69 rulings record text, edits table bytes) at HEAD; None for an absent one."""
    record = _blob("HEAD", RULINGS_RECORD_69)
    return (None if record is None else record.decode("utf-8")), _blob("HEAD", EDITS_TABLE_69)


def committed_halts_69() -> list[str]:
    """The halt reasons of the committed Phase 69 record over the working tree; [] while the
    record is absent."""
    record, _raw = committed_69()
    return [] if record is None else halt_reasons_69(record)


def presence_69_problems(record: str | None, raw: bytes | None) -> list[str]:
    """A committed record needs its committed table. The table alone (69-06 commits it, with the
    packet, before any ruling) admits nothing and is no problem."""
    if record is not None and raw is None:
        return [f"{RULINGS_RECORD_69} is committed but {EDITS_TABLE_69} is not"]
    return []


def question_bytes_69(question: dict, before: bytes | None, fresh: dict) -> bytes:
    """One Phase 69 question applied: the fresh whole bytes, or its edits together with its
    overlay (R69-05) over `before`, in one apply_edits call."""
    if question["whole"] is not None:
        return fresh["files"][question["path"]]
    return apply_edits(before, question["edits"] + question["overlay"])


def table_drift_69(table: dict, fresh: dict) -> list[str]:
    """Every question of `table` that is not the emit of `fresh`, and every question of the emit
    that `table` lacks."""
    emitted = edits_table_69(emit_69_bytes(fresh))
    drift = [
        f"{qid}: the recorded edits differ from a fresh regeneration"
        for qid in sorted(table)
        if table[qid] != emitted.get(qid)
    ]
    drift += [
        f"{qid}: a fresh regeneration changes it, the table has no question"
        for qid in sorted(set(emitted) - set(table))
    ]
    return drift


def _question_shows_69(line: str, length: int, sha: str) -> bool:
    """CR67-01 shape: whether a ruled Phase 69 question line shows the after-bytes."""
    return _question_shows_67(line, length, sha)


def packet_after_69(packet: bytes, ids: set | frozenset) -> dict[str, tuple[int, str]]:
    """CR67-01 shape: {id: (after length, after sha256)} from the one `- After:` line of each id's
    `## Y<nn> -- <path>` section of `packet`; RecordError for a missing section, a section naming
    another path, a section without exactly one after line, or a malformed after line."""
    sections = _section_lines_69(packet.decode("utf-8"))
    found = {}
    for qid in sorted(ids):
        if qid not in sections:
            raise RecordError(f"{qid}: the packet has no section for {PATH_OF_69.get(qid)}")
        path, body = sections[qid]
        if path != PATH_OF_69.get(qid):
            raise RecordError(f"{qid}: the packet section names {path!r}")
        after = [line for line in body if line.startswith("- After:")]
        if len(after) != 1:
            raise RecordError(f"{qid}: {len(after)} after lines in the packet section")
        match = re.match(AFTER_LINE_67, after[0])
        if match is None:
            raise RecordError(f"{qid}: the packet's after line is malformed")
        found[qid] = (int(match.group(1)), match.group(2))
    return found


def ruled_after_69(record: str, packet: bytes | None) -> dict[str, tuple[int, str]]:
    """CR67-01 shape: {id: (length, sha256)} of the after-bytes each ruled Phase 69 question was
    shown. The record cites the packet's sha256 once before its first `## ` line, each section's
    after-bytes are read from the packet, and the one question line of the section shows them.
    RecordError otherwise (fail-closed)."""
    if packet is None:
        raise RecordError("the Phase 69 packet is not committed")
    problem = _citation_problem_67(record, packet, "Phase 69 rulings record")
    if problem is not None:
        raise RecordError(problem)
    rulers = {qid: body for qid, (_path, body) in _section_lines_69(record).items()}
    ruled = packet_after_69(packet, set(rulers))
    for qid in sorted(ruled):
        questions = [line for line in rulers[qid] if line.startswith(QUESTION_LINE_67)]
        if len(questions) != 1:
            raise RecordError(f"{qid}: {len(questions)} question lines in the record section")
        if not _question_shows_69(questions[0], *ruled[qid]):
            raise RecordError(f"{qid}: the ruled question does not show the packet's after-bytes")
    return ruled


def committed_ruled_69() -> dict[str, tuple[int, str]]:
    """ruled_after_69 over the committed record and packet at HEAD; RecordError while the record
    is absent."""
    record, _raw = committed_69()
    if record is None:
        raise RecordError("the Phase 69 rulings record is not committed")
    return ruled_after_69(record, _blob("HEAD", PACKET_69))


def ruled_after_problem_69(qid: str, after: bytes, ruled: dict) -> str | None:
    """CR67-01 shape: None when `after` is the (length, sha256) the ruling of `qid` was shown."""
    return ruled_after_problem_67(qid, after, ruled)


def _start_problem_69(path: str, qid: str, pre: dict) -> str | None:
    """WR67-02 shape: the START_COMMIT_69 problem for `path` before `qid`, or None."""
    if pre.get(path) != start_bytes_69(path):
        return f"{path}: before {qid} it is not its START_COMMIT_69 bytes"
    return None


def phase_69_step(
    stepped: dict,
    fresh: dict,
    record: str | None,
    raw: bytes | None,
    *,
    ruled: dict | None = None,
) -> tuple[dict, list[str]]:
    """DOUT-01: `stepped` (the chain carried through the frozen Phase 67 step) with the admitted
    Phase 69 ids applied, and one problem per way the step is unfounded: a record committed
    without its table, a record or table that does not parse, an admitted id the table does not
    hold or whose recorded question is not the emit of `fresh` (drift), a touched path whose
    `stepped` bytes are not its START_COMMIT_69 bytes, or an id whose after-bytes are not the
    `ruled` (default committed_ruled_69()) bytes its question was shown; that path keeps its
    `stepped` bytes. No record: `stepped` unchanged, no problem."""
    problems = presence_69_problems(record, raw)
    if problems or record is None or raw is None:
        return dict(stepped), problems
    try:
        admitted = admitted_ids_69(record)
        table = edits_table_69(raw)
        emitted = edits_table_69(emit_69_bytes(fresh))
        ruled = committed_ruled_69() if ruled is None else ruled
    except (RecordError, TableError, NoOpEdit, SiteMismatch) as exc:
        return dict(stepped), [f"Phase 69: {exc}"]
    expected = dict(stepped)
    for qid in sorted(admitted):
        if qid not in table:
            problems.append(f"{qid}: admitted, but the Phase 69 edits table has no question")
            continue
        if table[qid] != emitted.get(qid):
            problems.append(f"{qid}: the recorded edits differ from a fresh regeneration")
            continue
        path = table[qid]["path"]
        start = _start_problem_69(path, qid, stepped)
        if start is not None:
            problems.append(start)
            continue
        try:
            after = question_bytes_69(table[qid], stepped[path], fresh)
        except SiteMismatch as exc:
            problems.append(f"{qid}: {exc}")
            continue
        problem = ruled_after_problem_69(qid, after, ruled)
        if problem is None:
            expected[path] = after
        else:
            problems.append(problem)
    return expected, problems


def apply_plan_69(
    ids: list[str],
    admitted: set,
    table: dict,
    fresh: dict,
    tree: dict,
    pre: dict,
    *,
    halts: list,
    ruled: dict | None = None,
) -> dict:
    """{path: bytes} to write for the Phase 69 `ids`; ApplyRefused for a halting committed record
    (`halts`), an id not admitted or without a question, drift of any question from a fresh
    regeneration, a path whose `pre` bytes are not its START_COMMIT_69 bytes, ruled after-bytes
    that cannot be read, an id whose after-bytes are not the `ruled` (default
    committed_ruled_69()) bytes it was shown, or a touched path whose tree bytes are neither its
    `pre` bytes nor its bytes with the question applied."""
    if halts:
        raise ApplyRefused("the committed Phase 69 record halts: " + "; ".join(halts))
    for qid in ids:
        if qid not in admitted:
            raise ApplyRefused(f"{qid} is not admitted by the committed Phase 69 record")
        if qid not in table:
            raise ApplyRefused(f"{qid} has no entry in the committed Phase 69 edits table")
    drift = table_drift_69(table, fresh)
    if drift:
        raise ApplyRefused("drift (a STOP): " + "; ".join(drift))
    if ruled is None:
        try:
            ruled = committed_ruled_69()
        except RecordError as exc:
            raise ApplyRefused(f"the ruled after-bytes cannot be read: {exc}") from exc
    planned = {}
    for qid in ids:
        path = table[qid]["path"]
        before = pre[path]
        start = _start_problem_69(path, qid, pre)
        if start is not None:
            raise ApplyRefused(start)
        after = question_bytes_69(table[qid], before, fresh)
        problem = ruled_after_problem_69(qid, after, ruled)
        if problem is not None:
            raise ApplyRefused(problem)
        if tree.get(path) not in (before, after):
            raise ApplyRefused(f"{path}: the tree holds neither its bytes before {qid} nor after")
        planned[path] = after
    return planned


def descends_from(commit: str) -> bool:
    """Whether HEAD is `commit` or descends from it (`rev-list HEAD` holds it)."""
    done = _git("rev-list", "HEAD")
    if done.returncode != 0:
        raise ValueError(f"rev-list HEAD failed: {done.stderr!r}")
    return commit in done.stdout.decode("ascii").split()


def write_planned(planned: dict[str, bytes]) -> None:
    """Write each planned path in the repository and name it."""
    for path, data in planned.items():
        (REPO_ROOT / path).write_bytes(data)
        print(f"wrote {path} ({_describe(data)})")


# ---------------------------------------------------------------------------------------------
# Output files, the helper-source child (W-A), main()
# ---------------------------------------------------------------------------------------------


def write_out(result: dict, out: Path) -> None:
    for path, data in result["files"].items():
        if data is not None:
            target = out / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    report = {
        "derived": result["derived"],
        "start_commit": START_COMMIT,
        "sites": result["sites"],
        "whole": result["whole"],
    }
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    (out / "regen.json").write_bytes(text.encode("utf-8"))


_CHILD_BOOTSTRAP: Final[str] = '''\
import hashlib
import importlib.abc
import importlib.util
import json
import sys
from pathlib import Path

root, served_json, work, out = (Path(argument) for argument in sys.argv[1:5])
sys.path.insert(0, str(root / "src"))
sys.path.insert(0, str(root / "tests"))
import aa4_suite_netblock

aa4_suite_netblock.install_network_block()
paths = json.loads(served_json.read_bytes().decode("utf-8"))
served = {name: Path(path).read_bytes() for name, path in paths.items()}


class Loader(importlib.abc.Loader):
    def create_module(self, spec):
        return None

    def exec_module(self, module):
        origin = str(root / "tests" / (module.__name__ + ".py"))
        module.__file__ = origin
        exec(compile(served[module.__name__], origin, "exec"), module.__dict__)


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name not in served:
            return None
        origin = str(root / "tests" / (name + ".py"))
        spec = importlib.util.spec_from_loader(name, LOADER, origin=origin)
        spec.has_location = True
        return spec


LOADER = Loader()
sys.meta_path.insert(0, Finder())
import pytest
import test_ems_v2_output_regen as regen

with pytest.MonkeyPatch.context() as patch:
    result = regen.regenerate(work, patch, derived=False)
regen.write_out(result, out)
modules = {}
for name, data in served.items():
    module = sys.modules.get(name)
    modules[name] = {
        "bootstrap_loader": module is not None and module.__loader__ is LOADER,
        "imported": module is not None,
        "sha256": hashlib.sha256(data).hexdigest(),
    }
report = {
    "hayes_verify_file": sys.modules["hayes_verify"].__file__,
    "modules": modules,
    "netblock_installed": True,
}
text = json.dumps(report, indent=2, sort_keys=True) + "\\n"
(out / "served.json").write_bytes(text.encode("utf-8"))
'''


def helper_source_sets(fresh: dict, table: dict) -> dict[str, dict[str, bytes]]:
    """W-A: each helper module's E63 bytes, and its all-edits-applied form (every fresh site
    edit on it plus every N logic edit on it from the committed table)."""
    edits = [dict(site) for site in fresh["sites"]]
    for entry_ in table.values():
        if entry_["kind"] == "node":
            edits.extend(entry_["edits"])
    sets: dict[str, dict[str, bytes]] = {"e63": {}, "applied": {}}
    for name in HELPER_SOURCE_MODULES:
        path = f"tests/{name}.py"
        start = start_bytes(path)
        sets["e63"][name] = start
        sets["applied"][name] = apply_edits(start, [e for e in edits if e["path"] == path])
    return sets


def run_child(served: dict[str, bytes], base: Path) -> tuple[subprocess.CompletedProcess, Path]:
    """Regenerate once in a fresh interpreter that serves `served` for those module names."""
    holder = base / "served"
    holder.mkdir(parents=True)
    paths = {}
    for name, data in served.items():
        paths[name] = str(holder / f"{name}.bin")
        Path(paths[name]).write_bytes(data)
    served_json = base / "served.json"
    served_json.write_bytes(json.dumps(paths, sort_keys=True).encode("utf-8"))
    work, out = base / "work", base / "out"
    work.mkdir()
    out.mkdir()
    environment = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    arguments = [str(REPO_ROOT), str(served_json), str(work), str(out)]
    completed = subprocess.run(
        [sys.executable, "-c", _CHILD_BOOTSTRAP, *arguments],
        cwd=REPO_ROOT,
        capture_output=True,
        env=environment,
        timeout=900,
        check=False,
    )
    return completed, out


def regen_helper_imports() -> set[str]:
    """The HELPER_SOURCE_MODULES this module imports directly (by AST)."""
    tree = ast.parse(Path(__file__).read_bytes().decode("utf-8"))
    names = set()
    for node in tree.body:
        if isinstance(node, ast.Import):
            names |= {alias.name for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module is not None:
            names.add(node.module)
    return names & set(HELPER_SOURCE_MODULES)


def child_problems(completed: subprocess.CompletedProcess, out: Path, served: dict, fresh: dict):
    """Every way a child run differs from the in-process regeneration or its serving contract."""
    if completed.returncode != 0:
        tail = completed.stderr.decode("utf-8", errors="replace")[-3000:]
        return [f"child exit {completed.returncode}: {tail}"]
    files = {path: _read_optional(out / path) for path in fresh["files"]}
    problems = output_problems(files, fresh["files"])
    report = json.loads((out / "regen.json").read_bytes().decode("utf-8"))
    if _site_facts(report["sites"]) != _site_facts(fresh["sites"]):
        problems.append("the child's per-site values differ")
    served_report = json.loads((out / "served.json").read_bytes().decode("utf-8"))
    if served_report.get("netblock_installed") is not True:
        problems.append("the child did not install the network block")
    try:
        Path(served_report["hayes_verify_file"]).resolve().relative_to(REPO_ROOT / "src")
    except (KeyError, ValueError):
        problems.append(f"hayes_verify came from {served_report.get('hayes_verify_file')!r}")
    modules = served_report["modules"]
    for name, data in served.items():
        fact = modules.get(name, {})
        if fact.get("sha256") != _sha(data):
            problems.append(f"{name}: served bytes sha256 differs")
        if fact.get("imported") and not fact.get("bootstrap_loader"):
            problems.append(f"{name}: imported, but not through the bootstrap loader")
    for name in sorted(regen_helper_imports()):
        if not modules.get(name, {}).get("imported"):
            problems.append(f"{name}: imported by REGEN, but not imported in the child")
    return problems


def _read_optional(path: Path) -> bytes | None:
    return path.read_bytes() if path.is_file() else None


def _inside_repository(value: str) -> bool:
    resolved = os.path.normcase(str(Path(os.path.abspath(value)).resolve()))
    root = os.path.normcase(str(REPO_ROOT.resolve()))
    return resolved == root or resolved.startswith(root + os.sep)


USAGE: Final[str] = (
    "usage: test_ems_v2_output_regen.py --work <dir> "
    "(--out <dir> | --apply <ID>... | --emit67 | --apply67 <ID>... "
    "| --emit69 | --apply69 <ID>...)"
)


def _two_regenerations(work_dir: Path) -> tuple[list[dict], list[str]]:
    results = []
    for name in ("first", "second"):
        with pytest.MonkeyPatch.context() as patch:
            target = Path(tempfile.mkdtemp(prefix=f"{name}-", dir=work_dir))
            results.append(regenerate(target, patch))
    return results, regeneration_problems(results[0], results[1])


def _ids_after(argv: list[str], index: int) -> tuple[list[str], int]:
    ids = []
    while index < len(argv) and not argv[index].startswith("--"):
        ids.append(argv[index])
        index += 1
    return ids, index


def main(argv: list[str]) -> int:
    work: str | None = None
    out: str | None = None
    ids: list[str] | None = None
    ids67: list[str] | None = None
    emit67 = False
    ids69: list[str] | None = None
    emit69 = False
    index = 0
    while index < len(argv):
        flag = argv[index]
        if flag in ("--work", "--out") and index + 1 < len(argv):
            if flag == "--work":
                work = argv[index + 1]
            else:
                out = argv[index + 1]
            index += 2
        elif flag == "--apply" and ids is None:
            ids, index = _ids_after(argv, index + 1)
        elif flag == "--apply67" and ids67 is None:
            ids67, index = _ids_after(argv, index + 1)
        elif flag == "--emit67" and not emit67:
            emit67 = True
            index += 1
        elif flag == "--apply69" and ids69 is None:
            ids69, index = _ids_after(argv, index + 1)
        elif flag == "--emit69" and not emit69:
            emit69 = True
            index += 1
        else:
            print(USAGE, file=sys.stderr)
            return 2
    modes = (out is not None, ids is not None, emit67, ids67 is not None, emit69, ids69 is not None)
    if work is None or sum(modes) != 1 or [] in (ids, ids67, ids69):
        print(USAGE, file=sys.stderr)
        return 2
    for value in (work, out):
        if value is not None and _inside_repository(value):
            print(f"refused: {value} is inside the repository", file=sys.stderr)
            return 2
    work_dir = Path(work).resolve()
    work_dir.mkdir(parents=True, exist_ok=True)
    if ids67 is not None:
        return _main_apply67(ids67, work_dir)
    if ids69 is not None:
        return _main_apply69(ids69, work_dir)
    if out is not None or emit67 or emit69:
        results, problems = _two_regenerations(work_dir)
        if problems:
            print("refused: two regenerations differ: " + "; ".join(problems), file=sys.stderr)
            return 1
        if emit67:
            return _main_emit67(results)
        if emit69:
            return _main_emit69(results)
        write_out(results[0], Path(out).resolve())
        print(f"sites {len(results[0]['sites'])}; whole {sorted(results[0]['whole'])}")
        return 0
    admitted, table = committed_admission()
    halts = committed_halts()
    if halts:
        print("refused: the committed record halts (D64-05): " + "; ".join(halts), file=sys.stderr)
        return 3
    with pytest.MonkeyPatch.context() as patch:
        fresh = regenerate(Path(tempfile.mkdtemp(prefix="apply-", dir=work_dir)), patch)
    tree = {path: _tree_bytes(path) for path in candidate_paths(table)}
    try:
        planned = apply_plan(ids, admitted, table, fresh, tree, halts=halts)
    except ApplyRefused as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
    for path, data in planned.items():
        (REPO_ROOT / path).write_bytes(data)
        print(f"wrote {path} ({_describe(data)})")
    return 0


def _main_emit67(results: list[dict]) -> int:
    """`--emit67`: EDITS_TABLE_67 from two equal regenerations; the only path it writes."""
    data = emit_67_bytes(results[0])
    if data != emit_67_bytes(results[1]):
        print("refused: two Phase 67 emits differ", file=sys.stderr)
        return 1
    (REPO_ROOT / EDITS_TABLE_67).write_bytes(data)
    questions = sorted(json.loads(data)["questions"])
    print(f"wrote {EDITS_TABLE_67} ({_describe(data)}); questions {questions}")
    return 0


def _main_apply67(ids: list[str], work_dir: Path) -> int:
    """`--apply67`: write only the committed record's admitted Phase 67 ids (R67-06)."""
    record, raw = committed_67()
    absent = presence_67_problems(record, raw)
    if record is None or raw is None or absent:
        reason = "; ".join(absent) or "no committed Phase 67 record and edits table"
        print(f"refused: {reason}", file=sys.stderr)
        return 3
    try:
        admitted, halts = reasked_67(record, *committed_reask_67())  # X67-18
    except RecordError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
    if halts:
        print(
            "refused: the committed Phase 67 record halts (D67-03): " + "; ".join(halts),
            file=sys.stderr,
        )
        return 3
    try:
        table = edits_table_67(raw)
    except (RecordError, TableError, NoOpEdit) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
    with pytest.MonkeyPatch.context() as patch:
        fresh = regenerate(Path(tempfile.mkdtemp(prefix="apply67-", dir=work_dir)), patch)
    admitted_64, table_64 = committed_admission()
    pre, problems = admission_chain(expected_tree(admitted_64, fresh, table_64), ADMISSION_CHAIN)
    tree = {path: _tree_bytes(path) for path in pre}
    try:
        if problems:
            raise ApplyRefused("the admission chain does not hold: " + "; ".join(problems))
        planned = apply_plan_67(ids, admitted, table, fresh, tree, pre, halts=halts)
    except (ApplyRefused, SiteMismatch) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
    for path, data in planned.items():
        (REPO_ROOT / path).write_bytes(data)
        print(f"wrote {path} ({_describe(data)})")
    return 0


def _main_emit69(results: list[dict]) -> int:
    """`--emit69`: EDITS_TABLE_69 from two equal regenerations; the only path it writes."""
    data = emit_69_bytes(results[0])
    if data != emit_69_bytes(results[1]):
        print("refused: two Phase 69 emits differ", file=sys.stderr)
        return 1
    (REPO_ROOT / EDITS_TABLE_69).write_bytes(data)
    questions = sorted(json.loads(data)["questions"])
    print(f"wrote {EDITS_TABLE_69} ({_describe(data)}); questions {questions}")
    return 0


def _main_apply69(ids: list[str], work_dir: Path) -> int:
    """`--apply69`: write only the committed Phase 69 record's admitted ids (DOUT-01), each at
    the after-bytes its packet question showed; refused unless HEAD descends from
    START_COMMIT_69, and on drift."""
    if not descends_from(START_COMMIT_69):
        print(f"refused: HEAD does not descend from START_COMMIT_69 {START_COMMIT_69}",
              file=sys.stderr)
        return 3
    record, raw = committed_69()
    if record is None or raw is None:
        print("refused: no committed Phase 69 record and edits table", file=sys.stderr)
        return 3
    try:
        admitted = admitted_ids_69(record)
        table = edits_table_69(raw)
    except (RecordError, TableError, NoOpEdit) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
    halts = halt_reasons_69(record)
    if halts:
        print("refused: the committed Phase 69 record halts: " + "; ".join(halts), file=sys.stderr)
        return 3
    with pytest.MonkeyPatch.context() as patch:
        fresh = regenerate(Path(tempfile.mkdtemp(prefix="apply69-", dir=work_dir)), patch)
    admitted_64, table_64 = committed_admission()
    chained, problems = admission_chain(
        expected_tree(admitted_64, fresh, table_64), ADMISSION_CHAIN
    )
    pre, step = frozen_67_step(chained)
    problems = problems + step
    tree = {path: _tree_bytes(path) for path in pre}
    try:
        if problems:
            raise ApplyRefused(
                "the admission chain or the frozen Phase 67 step does not hold: "
                + "; ".join(problems)
            )
        planned = apply_plan_69(ids, admitted, table, fresh, tree, pre, halts=halts)
    except (ApplyRefused, SiteMismatch) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 3
    write_planned(planned)
    return 0


# ---------------------------------------------------------------------------------------------
# D64-03 tests
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def regenerations(tmp_path_factory: pytest.TempPathFactory) -> tuple[dict, dict]:
    """The module's two in-process regenerations, each on its own MonkeyPatch."""
    results = []
    for name in ("first", "second"):
        with pytest.MonkeyPatch.context() as patch:
            results.append(regenerate(tmp_path_factory.mktemp(f"regen-{name}"), patch))
    return results[0], results[1]


@pytest.fixture(scope="module")
def fresh(regenerations: tuple[dict, dict]) -> dict:
    return regenerations[0]


# P69-A1: the one terminal-record field C69-L added (TERMINAL_FIELDS 13 -> 14).
LABEL_FIELD: Final[str] = "synthetic_controls_label"


def _pre_label_regeneration(work: Path, patch: pytest.MonkeyPatch) -> dict:
    """P69-A1: a regeneration with the C69-L label disarmed in memory. For the duration of the call
    the terminal module has the START_COMMIT_67 behaviour of its three moved names: TERMINAL_FIELDS
    without LABEL_FIELD; `_scalars_ok` without the label conjunct (the labelled check over the
    record with the label supplied); `terminal_record_for` building the labelled record under the
    labelled names, dropping LABEL_FIELD and validating the result under the disarmed ones. The
    MonkeyPatch `disarm` is undone in `finally`."""
    labelled_fields = terminal.TERMINAL_FIELDS
    labelled_scalars = terminal._scalars_ok
    labelled_for = terminal.terminal_record_for

    def scalars_ok(record: dict) -> bool:
        return labelled_scalars({**record, LABEL_FIELD: terminal.SYNTHETIC_CONTROLS_LABEL})

    def record_for(**keywords: object) -> dict:
        with pytest.MonkeyPatch.context() as labelled:
            labelled.setattr(terminal, "TERMINAL_FIELDS", labelled_fields)
            labelled.setattr(terminal, "_scalars_ok", labelled_scalars)
            record = labelled_for(**keywords)
        del record[LABEL_FIELD]
        problems = terminal.terminal_record_problems(record, keywords["manifest"])
        if problems != ():
            raise ValueError(f"terminal record refused by its validator: {problems}")
        return record

    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(terminal, "TERMINAL_FIELDS", labelled_fields - {LABEL_FIELD})
        disarm.setattr(terminal, "_scalars_ok", scalars_ok)
        disarm.setattr(terminal, "terminal_record_for", record_for)
        return regenerate(work, patch)
    finally:
        disarm.undo()


@pytest.fixture(scope="module")
def pre_label(tmp_path_factory: pytest.TempPathFactory) -> dict:
    """P69-A1: the module's one pre-label regeneration, on its own MonkeyPatch."""
    with pytest.MonkeyPatch.context() as patch:
        return _pre_label_regeneration(tmp_path_factory.mktemp("regen-pre-label"), patch)


# 67-09: the no-site-read scope, every OUTPUTS and every DERIVED_67 owning constant; generation 3
# (DOUT-01) extends it to every OUTPUTS_69 owning constant.
SITE_CONSTANTS: Final[frozenset[str]] = frozenset(
    {site.constant for site in OUTPUTS}
    | {site.constant for site in DERIVED_67}
    | {_constant_67(site) for site in OUTPUTS_69}
)


def site_constant_reads(source: str) -> list[str]:
    """Every Name, Attribute or imported alias in `source` that names a SITE_CONSTANTS owning
    constant (the names may appear only as string data)."""
    names = SITE_CONSTANTS
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Name) and node.id in names:
            found.append(f"Name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in names:
            found.append(f"Attribute {node.attr} at line {node.lineno}")
        elif isinstance(node, ast.alias) and (node.name in names or node.asname in names):
            found.append(f"alias {node.name}")
    return found


def test_two_regenerations_are_byte_identical(regenerations: tuple[dict, dict]) -> None:
    first, second = regenerations
    assert regeneration_problems(first, second) == []
    assert _site_facts(first["sites"]) == _site_facts(second["sites"])
    assert len(first["sites"]) == len(OUTPUTS) == 49
    assert len({(s["path"], s["line"]) for s in first["sites"]}) == 49
    assert sorted(first["files"]) == sorted(set(_WHOLE_OWNER) | set(module_paths()))
    # 67-09: the derived-literal producers are deterministic too, one value per DERIVED_67 site.
    assert first["derived"] == second["derived"]
    assert len(first["derived"]) == len(DERIVED_67) == 52
    assert len({(s["path"], s["line"]) for s in first["derived"]}) == 52
    assert {s["producer"] for s in first["derived"]} == set(PRODUCERS_67)


def test_every_admitted_output_equals_a_fresh_regeneration(fresh: dict) -> None:
    assert admitted_tree_problems(fresh, ADMISSION_CHAIN) == []
    # IN67-05: the committed record admits ids, so the former not-admitted branch was dead.
    admitted, _table = committed_admission()
    assert admitted


def test_the_admission_chain_is_load_bearing(fresh: dict, pre_label: dict) -> None:
    """D65.1-01 CHAINLEG: dropping the R65-01 row in memory reproduces the G1 byte-pin failure;
    a duplicated, a non-candidate, a short-hash, a non-ancestor and an unruled row each give their
    named problem (CR651-W1). IN67-01, CR651-W2 (R71-11, R71-12): structural, no absolute sizes
    or hash prefixes; the chain reproduces its admitted blobs in history order."""
    edc = "edc3132a4cf3f72e786fcfb09cc9fa42fb83ed9e"
    named = "5d681a0817860c82775469376aec2196f809d400"
    chain = ADMISSION_CHAIN
    disarm = pytest.MonkeyPatch()
    disarm.setattr(sys.modules[__name__], "ADMISSION_CHAIN", ())
    disarm.setattr(sys.modules[__name__], "committed_69", lambda: (None, None))
    disarm.setattr(sys.modules[__name__], "_tree_bytes", start_bytes_69)
    try:
        # X67-13: the disarmed problem list itself, on the --apply67 tree; its structure, not
        # its sizes and hashes (IN67-01, CR651-W2; R71-11, R71-12).
        disarmed = admitted_tree_problems(fresh, ADMISSION_CHAIN)
        assert disarmed and chain_shape_problems(disarmed, chain) == [], disarmed
        with pytest.raises(AssertionError):
            test_every_admitted_output_equals_a_fresh_regeneration(fresh)
    finally:
        disarm.undo()
    test_every_admitted_output_equals_a_fresh_regeneration(fresh)
    admitted, table = committed_admission()
    expected = expected_tree(admitted, fresh, table)
    assert admission_chain(expected, ()) == (expected, [])
    chained, problems = admission_chain(expected, ADMISSION_CHAIN)
    assert problems == []
    # R65.1-04: the admitted paths are exactly the chain's paths (R71-12: no literal set).
    assert {path for path in expected if chained[path] != expected[path]} == {
        row[0] for row in ADMISSION_CHAIN
    }
    assert chained[ENTRY_SOURCES] == _blob(ADMISSION_CHAIN[2][1], ENTRY_SOURCES)
    # R71-12: each path's last chained row reproduces its admitted blob.
    for path, commit in {path: commit for path, commit, _ruling in ADMISSION_CHAIN}.items():
        assert chained[path] == _blob(commit, path), path
    # R71-12: the chain is in history order (strictly increasing in rev-list --reverse HEAD).
    history = _git("rev-list", "--reverse", "HEAD").stdout.decode().split()
    indices = [history.index(commit) for _path, commit, _ruling in ADMISSION_CHAIN]
    assert all(first < second for first, second in itertools.pairwise(indices)), indices
    assert expected[CRASH] == _blob(named, CRASH) == _blob(f"{edc}~1", CRASH)
    assert chained[CRASH] == _blob(edc, CRASH)
    # X67-14, R69-06: the frozen Phase 67 tree's crash matrix (START_COMMIT_69) is the Phase 67
    # step's output, not chained.
    # P69-A1: the regeneration the Phase 67 step compares with is the pre-label one.
    stepped = phase_67_step(chained, pre_label, *committed_67(), reask=committed_reask_67())[0]
    assert start_bytes_69(CRASH) == stepped[CRASH]
    assert start_bytes_69(CRASH) != chained[CRASH]
    assert frozen_67_step(chained)[0][CRASH] == stepped[CRASH]
    # IN67-01, CR651-W2: a duplicated chain gives one parent problem per row, in chain order.
    duplicated = admission_chain(expected, ADMISSION_CHAIN + ADMISSION_CHAIN)[1]
    assert len(duplicated) == len(ADMISSION_CHAIN), duplicated
    for problem, (path, _commit, ruling) in zip(duplicated, ADMISSION_CHAIN, strict=True):
        shape = rf"{re.escape(path)}: row {re.escape(ruling)} parent .* is not .*"
        assert re.fullmatch(shape, problem), problem
    gates = "tests/test_run_service_entry_gates.py"
    assert admission_chain(expected, ((gates, edc, "R65-01"),))[1] == [
        f"{gates}: row R65-01 names a path that is not a candidate"
    ]
    assert admission_chain(expected, ((CRASH, "edc3132a4c", "R65-01"),))[1] == [
        f"{CRASH}: row R65-01 has no full commit hash or no ruling id"
    ]
    # CR651-W1: a well-formed commit off HEAD's history is refused before any blob is read.
    module = sys.modules[__name__]
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(module, "_blob", lambda *_a: pytest.fail("_blob was called"))
        assert admission_chain(expected, ((CRASH, "a" * 40, "R65-01"),))[1] == [
            f"{CRASH}: row R65-01 commit is not an ancestor of HEAD"
        ]
    # CR651-W1: a ruling id that is not a heading of its rulings file, mapped or unmapped.
    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(RULING_FILES, "R65-99", RULING_FILES["R65-01"])
        assert admission_chain(expected, ((CRASH, edc, "R65-99"),))[1] == [
            f"{CRASH}: row R65-99 is not a heading of {RULING_FILES['R65-01']}"
        ]
    assert admission_chain(expected, ((CRASH, edc, "R65-98"),))[1] == [
        f"{CRASH}: row R65-98 is not a heading of any file of RULING_FILES"
    ]


def test_the_post_69_chain_admits_exactly_the_r92_02_edit() -> None:
    """R92-S2 (D92-02): POST_69_CHAIN is the one R92-02 row for the crash matrix; it is bound to
    its ruling, its commit changes only the crash matrix, its parent bytes are the Phase 69
    (f3eb710b1d) crash matrix, and `post_69_tree` reads the row's bytes as that parent."""
    phase_69 = "f3eb710b1d0825b3cbb2faac315f3ace14244224"
    assert len(POST_69_CHAIN) == 1
    row = POST_69_CHAIN[0]
    path, commit, ruling = row
    assert (path, ruling) == (CRASH, "R92-02")
    assert row_binding_problems(*row) == []
    assert _is_ruling_heading("R92-02")
    listed = _git("diff-tree", "--no-commit-id", "--name-only", "-r", commit)
    assert listed.stdout.decode("utf-8").splitlines() == [CRASH]
    assert _blob(commit + "~1", CRASH) == _blob(phase_69, CRASH)
    assert post_69_tree({CRASH: _blob(commit, CRASH)}, POST_69_CHAIN) == (
        {CRASH: _blob(commit + "~1", CRASH)},
        [],
    )


def test_the_post_69_chain_is_load_bearing(fresh: dict, monkeypatch: pytest.MonkeyPatch) -> None:
    """R92-S2 (D92-02), in memory: with POST_69_CHAIN emptied the gate names only the crash
    matrix, and restored it is clean; drift beyond the row commit's bytes is still named; and
    `post_69_tree` refuses a short hash, a non-ancestor, an unruled id and a path not in the
    tree, each by its named problem, keeping the tree."""
    module = sys.modules[__name__]
    monkeypatch.setattr(module, "POST_69_CHAIN", ())
    disarmed = admitted_tree_problems(fresh, ADMISSION_CHAIN)
    assert disarmed and all(problem.startswith(f"{CRASH}: ") for problem in disarmed), disarmed
    monkeypatch.undo()
    assert admitted_tree_problems(fresh, ADMISSION_CHAIN) == []
    commit = POST_69_CHAIN[0][1]
    real = _tree_bytes
    drifted = _blob(commit, CRASH) + b"\n# drift\n"
    monkeypatch.setattr(
        module, "_tree_bytes", lambda path: drifted if path == CRASH else real(path)
    )
    problems = admitted_tree_problems(fresh, ADMISSION_CHAIN)
    assert any(problem.startswith(f"{CRASH}: ") for problem in problems), problems
    monkeypatch.undo()
    tree = {CRASH: _blob(commit, CRASH)}
    planted = (
        (
            (CRASH, commit[:10], "R92-02"),
            f"{CRASH}: row R92-02 has no full commit hash or no ruling id",
        ),
        ((CRASH, "a" * 40, "R92-02"), f"{CRASH}: row R92-02 commit is not an ancestor of HEAD"),
        (
            (CRASH, commit, "R92-98"),
            f"{CRASH}: row R92-98 is not a heading of any file of RULING_FILES",
        ),
        ((LEDGER, commit, "R92-02"), f"{LEDGER}: row R92-02 names a path that is not a candidate"),
    )
    for row, problem in planted:
        assert post_69_tree(tree, (row,)) == (tree, [problem]), row


def _assert_unrelated_ruling_refused(expected: dict, **binding: object) -> None:
    """CR71-WR-07 (R72-01): the CRASH row's real ancestor commit paired with the unrelated real
    ruling of the ENTRY_SOURCES row is refused, by the subject clause alone."""
    edc, unrelated = ADMISSION_CHAIN[0][1], ADMISSION_CHAIN[2][2]
    assert admission_chain(expected, ((CRASH, edc, unrelated),), **binding)[1] == [
        f"{CRASH}: row {unrelated} commit subject does not name {unrelated}"
    ]


def test_the_admission_row_binding_is_load_bearing(capsys: pytest.CaptureFixture[str]) -> None:
    """CR71-WR-07 (R72-01): each ADMISSION_CHAIN row is bound to its ruling by its commit's
    subject naming the ruling id (word-bounded, T-72-47) and its commit changing the row's path.
    The three real rows pass; a real ancestor commit paired with an unrelated real ruling is
    refused; armed green, disarmed (a stub passed as `binding`) AssertionError, restored green."""
    expected = {path: _blob(f"{commit}~1", path) for path, commit, _r in ADMISSION_CHAIN}
    _assert_unrelated_ruling_refused(expected)
    for row in ADMISSION_CHAIN:
        assert admission_chain(expected, (row,))[1] == [], row
    with pytest.raises(AssertionError) as caught:
        _assert_unrelated_ruling_refused(expected, binding=lambda *_a: [])
    with capsys.disabled():
        print(f"RED row_binding {caught.type.__name__}")
    _assert_unrelated_ruling_refused(expected)
    edc, sources, unrelated = ADMISSION_CHAIN[0][1], ADMISSION_CHAIN[2][1], ADMISSION_CHAIN[2][2]
    assert admission_chain(expected, ((LEDGER, sources, unrelated),))[1] == [
        f"{LEDGER}: row {unrelated} commit does not change {LEDGER}"
    ]
    for path, commit, ruling in ADMISSION_CHAIN:
        assert row_binding_problems(path, commit, ruling) == [], (path, ruling)
    assert row_binding_problems(CRASH, edc, ADMISSION_CHAIN[0][2][:-1]) != []


def _assert_chain_shape_refuses(planted_sets: list[tuple[list[str], str]]) -> None:
    """Each planted problem list gives exactly one chain-shape problem, naming its path."""
    for planted, named in planted_sets:
        found = chain_shape_problems(planted, ADMISSION_CHAIN)
        assert len(found) == 1 and named in found[0], found


def test_the_chain_shape_check_is_load_bearing(capsys: pytest.CaptureFixture[str]) -> None:
    """IN67-01, CR651-W2 (R71-11, R71-12) negative control: a synthetic problem list of the real
    shape (chain paths, made-up sizes and prefixes) passes; one with a path's only line dropped,
    or with a non-chain path's line added, gives one named problem each; armed green, disarmed
    AssertionError, restored green."""
    paths = list(dict.fromkeys(row[0] for row in ADMISSION_CHAIN))
    synthetic = [f"{paths[0]}: before X07 it is not its START_COMMIT_67 bytes"] + [
        f"{path}: {100 + k} B sha256 {k:016x} is not {200 + k} B sha256 {k + 1:016x}"
        for k, path in enumerate(paths)
    ]
    assert chain_shape_problems(synthetic, ADMISSION_CHAIN) == []
    stranger = "tests/test_run_service_entry_gates.py"
    plants = [
        (synthetic[:-1], paths[-1]),
        ([*synthetic, f"{stranger}: 1 B sha256 {0:016x} is not 2 B sha256 {1:016x}"], stranger),
    ]
    _assert_chain_shape_refuses(plants)
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys.modules[__name__], "chain_shape_problems", lambda _p, _r: [])
        with pytest.raises(AssertionError):
            _assert_chain_shape_refuses(plants)
        with capsys.disabled():
            print("RED chain_shape AssertionError")
    _assert_chain_shape_refuses(plants)


def test_the_fresh_regeneration_check_is_load_bearing(fresh: dict) -> None:
    admitted = {"W02", "W04"}
    tree = expected_tree(admitted, fresh, {})
    assert output_problems(tree, expected_tree(admitted, fresh, {})) == []
    flipped = copy.deepcopy(fresh)
    data = bytearray(flipped["files"][TERMINAL_GOLDEN])
    data[len(data) // 2] ^= 0x01
    flipped["files"][TERMINAL_GOLDEN] = bytes(data)
    problems = output_problems(tree, expected_tree(admitted, flipped, {}))
    assert [p.split(":")[0] for p in problems] == [TERMINAL_GOLDEN], problems
    changed = copy.deepcopy(fresh)
    [site] = [s for s in changed["sites"] if (s["path"], s["line"]) == (REPLAY, 62)]
    at = len(_TS)
    digit = "0" if site["new"][at] != "0" else "1"
    site["new"] = site["new"][:at] + digit + site["new"][at + 1 :]
    problems = output_problems(tree, expected_tree(admitted, changed, {}))
    assert [p.split(":")[0] for p in problems] == [REPLAY], problems


def test_the_site_check_accepts_any_subset_of_applied_edits(fresh: dict) -> None:
    w_ids = sorted({site["id"] for site in fresh["sites"]} | set(_WHOLE_OWNER.values()))
    assert w_ids == [f"W{k:02d}" for k in range(1, 15)]
    subsets = [set(), set(w_ids)] + [{qid} for qid in w_ids]
    for subset in subsets:
        tree = expected_tree(subset, fresh, {})
        assert output_problems(tree, expected_tree(subset, fresh, {})) == [], subset
        for qid in w_ids:
            other = subset ^ {qid}
            assert output_problems(tree, expected_tree(other, fresh, {})) != [], (subset, qid)
    partial = expected_tree(set(), fresh, {})
    w07 = [s for s in fresh["sites"] if s["id"] == "W07" and s["line"] != 3960]
    partial[CRASH] = apply_edits(start_bytes(CRASH), w07)
    rejected = output_problems(partial, expected_tree({"W07"}, fresh, {}))
    assert [problem.split(":")[0] for problem in rejected] == [CRASH], rejected
    assert output_problems(partial, expected_tree(set(), fresh, {})) != []


def test_duplicate_site_lines_are_edited_by_position(fresh: dict) -> None:
    start = start_bytes(CRASH)
    old_lines = start.decode("utf-8").split("\n")
    assert old_lines[3959] == old_lines[3891]
    [site] = [s for s in fresh["sites"] if (s["path"], s["line"]) == (CRASH, 3960)]
    assert site["new"] != site["old"]
    new_lines = apply_edits(start, [site]).decode("utf-8").split("\n")
    assert new_lines[3959] == site["new"]
    assert new_lines[3891] == old_lines[3891]
    assert [i for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b] == [3959]
    text = start.decode("utf-8")
    for literal, count in ((_L948, 10), (_LDF4, 5), (_L106, 5)):
        table_count = sum(1 for s in OUTPUTS if (s.path, s.literal) == (CRASH, literal))
        assert text.count(literal) == table_count == count, literal[:8]
    # 67-09: a DERIVED_67 site is the position-th of its equal lines at START_COMMIT_67; its edit
    # changes that line only, and a planted position or an extra equal line is a SiteMismatch.
    base = start_bytes_67(CRASH)
    lines = base.decode("utf-8").split("\n")
    group = [s for s in derived_sites_67() if s["old"] == _Q8 + _DFD5 + _EC]
    assert [s["position"] for s in group] == [1, 2, 3, 4]
    assert [s["line"] for s in group] == [n for n, x in enumerate(lines, 1) if x == group[0]["old"]]
    [third] = [s for s in fresh["derived"] if (s["path"], s["line"]) == (CRASH, group[2]["line"])]
    edited = apply_edits(base, [third]).decode("utf-8").split("\n")
    assert [n for n, (a, b) in enumerate(zip(lines, edited), 1) if a != b] == [third["line"]]
    moved = tuple(
        site._replace(derived=site.derived._replace(position=9))
        if site.derived is not None and site.derived.key == "extra_next:90"
        else site
        for site in OUTPUTS_67
    )
    assert moved != OUTPUTS_67
    disarm = pytest.MonkeyPatch()
    disarm.setattr(sys.modules[__name__], "OUTPUTS_67", moved)
    try:
        with pytest.raises(SiteMismatch, match="at positions"):
            resolve_derived(start_bytes_67)
        extra = {CRASH: base + ("\n" + group[0]["old"]).encode("utf-8")}
        disarm.setattr(sys.modules[__name__], "OUTPUTS_67", OUTPUTS_67)
        with pytest.raises(SiteMismatch, match="5 lines equal a derived line of 4 sites"):
            resolve_derived(lambda path: extra.get(path) or start_bytes_67(path))
    finally:
        disarm.undo()


def _answered_record(labels: dict[str, str]) -> str:
    sections = []
    for qid in QUESTION_KINDS:
        label = labels[qid]
        selected = SELECTED + (NOT_RULED if label == NOT_RULED else f'"{label}"')
        sections.append(
            f"## {qid} -- some/path\n\n"
            f"**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch 1.\n\n"
            f'**Question as asked (verbatim):** "question {qid}"\n\n'
            f"{selected}\n\n**Free-text notes (verbatim):** none\n"
        )
    return "# record\n\n" + "\n".join(sections)


def test_the_admitted_set_is_read_from_an_answered_record() -> None:
    labels = {qid: {"file": "Keep old", "packet": "Keep old", "node": "Keep red"}[kind]
              for qid, kind in QUESTION_KINDS.items()}
    labels.update({"W09": "Accept", "W02": "Keep old", "N01": "Rewrite (Recommended)"})
    labels.update({"P01": "Stop", "N07": NOT_RULED})
    text = _answered_record(labels)
    assert admitted_ids(text) == {"W09", "N01"}
    with pytest.raises(RecordError):
        admitted_ids(_answered_record({**labels, "W05": "Approve"}))
    duplicated = text + "\n## W04 -- again\n\n" + SELECTED + '"Accept"\n'
    with pytest.raises(RecordError):
        admitted_ids(duplicated)
    with pytest.raises(RecordError):
        admitted_ids(_answered_record({**labels, "P01": "Accept"}))


def _halting_labels() -> dict[str, str]:
    labels = {qid: {"file": "Keep old", "packet": "Keep old", "node": "Keep red"}[kind]
              for qid, kind in QUESTION_KINDS.items()}
    labels.update({"W09": "Accept", "N01": "Rewrite (Recommended)"})
    labels.update({"P01": "Stop", "N07": NOT_RULED})
    return labels


_W13_HEADING: Final[str] = "## W13 -- some/path"
_MALFORMED_W13: Final[tuple[str, ...]] = ("## W13 - some/path", "## W13 – some/path")


def test_the_halt_reasons_name_stop_not_ruled_and_malformed_headings() -> None:
    labels = _halting_labels()
    text = _answered_record(labels)
    assert halt_reasons(text) == ["Stop", "Not ruled."]
    assert halt_reasons(text.replace("\n", "\r\n")) == ["Stop", "Not ruled."]
    for malformed in _MALFORMED_W13:
        planted = text.replace(_W13_HEADING, malformed)
        assert planted != text
        assert halt_reasons(planted) == [
            f"malformed section heading {malformed!r}", "Stop", "Not ruled."
        ]
    # Per-check disarm legs (in memory): each halt cause removed removes exactly its reason.
    assert halt_reasons(_answered_record({**labels, "P01": "Keep old"})) == ["Not ruled."]
    assert halt_reasons(_answered_record({**labels, "N07": "Keep red"})) == ["Stop"]
    assert halt_reasons(_answered_record({**labels, "P01": "Stop (Recommended)"}))[0] == "Stop"
    answered = _answered_record({**labels, "P01": "Keep old", "N07": "Keep red"})
    assert halt_reasons(answered) == []
    assert admitted_ids(answered) == {"W09", "N01"}


def test_admitted_ids_refuses_a_malformed_heading() -> None:
    text = _answered_record({**_halting_labels(), "P01": "Keep old", "N07": "Keep red"})
    assert admitted_ids(text) == {"W09", "N01"}
    for malformed in _MALFORMED_W13:
        planted = text.replace(_W13_HEADING, malformed)
        assert planted != text
        with pytest.raises(RecordError, match="malformed section heading"):
            admitted_ids(planted)
        # Restore leg: the same heading written well-formed parses again.
        assert admitted_ids(planted.replace(malformed, _W13_HEADING)) == {"W09", "N01"}


def test_apply_refuses_a_halting_record() -> None:
    with pytest.raises(ApplyRefused, match=r"the committed record halts \(D64-05\): Stop"):
        apply_plan(["W09"], {"W09"}, {}, {}, {}, halts=["Stop"])
    # Load-bearing leg (in memory): without the halt the same call refuses for another cause.
    with pytest.raises(ApplyRefused, match="has no entry in the committed edits table"):
        apply_plan(["W09"], {"W09"}, {}, {}, {}, halts=[])


def test_main_apply_refuses_a_halting_record_before_regenerating(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def refusing(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("regenerate ran")

    def not_applying(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("apply_plan ran")

    module = sys.modules[__name__]
    monkeypatch.setattr(module, "regenerate", refusing)
    monkeypatch.setattr(module, "apply_plan", not_applying)
    monkeypatch.setattr(module, "_inside_repository", lambda _value: False)
    monkeypatch.setattr(module, "committed_halts", lambda: ["Stop"])
    work = tmp_path / "work"
    assert main(["--work", str(work), "--apply", "W01"]) == 3
    assert "refused: the committed record halts (D64-05): Stop" in capsys.readouterr().err
    assert work.is_dir() and list(work.iterdir()) == []
    # Load-bearing leg (in memory): with no halt the same call reaches regenerate.
    monkeypatch.setattr(module, "committed_halts", list)
    with pytest.raises(AssertionError, match="regenerate ran"):
        main(["--work", str(work), "--apply", "W01"])


def test_the_committed_record_does_not_halt_and_admits_21_ids() -> None:
    raw = _blob("HEAD", RULINGS_RECORD)
    assert raw is not None
    text = raw.decode("utf-8")
    assert halt_reasons(text) == []
    expected = {f"N{k:02d}" for k in range(1, 8)} | {f"W{k:02d}" for k in range(1, 15)}
    assert admitted_ids(text) == expected
    # Load-bearing legs (in memory): the same record with a planted halt does halt.
    assert halt_reasons(text + "\n" + SELECTED + '"Stop"\n') == ["Stop"]
    assert halt_reasons(text + "\n## W13 - planted\n") == [
        "malformed section heading '## W13 - planted'"
    ]


def test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line(fresh: dict) -> None:
    start = start_bytes(CRASH)
    [site] = [s for s in fresh["sites"] if (s["path"], s["line"]) == (CRASH, 3960)]
    [first] = [s for s in fresh["sites"] if (s["path"], s["line"]) == (CRASH, 456)]
    with pytest.raises(SiteMismatch):
        apply_edits(start, [{**site, "line": 456}])
    with pytest.raises(SiteMismatch):
        apply_edits(start, [{**first, "line": 457}])
    with pytest.raises(SiteMismatch):
        apply_edits(start, [site, {**site, "new": site["new"] + " "}])
    with pytest.raises(SiteMismatch):
        apply_edits(apply_edits(start, [site]), [site])
    table = {"W07": {"kind": "file", "edits": [s for s in fresh["sites"] if s["id"] == "W07"],
                     "whole": None}}
    edits = {"W07": table["W07"]["edits"]}
    assert matching_subsets(CRASH, start, {"W07"}, edits, fresh) == [frozenset()]
    garbage = start + b"# planted\n"
    assert matching_subsets(CRASH, garbage, {"W07"}, edits, fresh) == []
    with pytest.raises(ApplyRefused):
        apply_plan(["W07"], {"W07"}, table, fresh, {CRASH: garbage}, halts=[])
    assert apply_plan(["W07"], {"W07"}, table, fresh, {CRASH: start}, halts=[]) == {
        CRASH: expected_tree({"W07"}, fresh, {})[CRASH]
    }
    with pytest.raises(ApplyRefused):
        apply_plan(["W07"], set(), table, fresh, {CRASH: start}, halts=[])
    base = {"version": 1, "start_commit": START_COMMIT}
    noop_edit = {**base, "questions": [{"id": "W07", "edits": [{**site, "new": site["old"]}],
                                        "whole": None}]}
    with pytest.raises(NoOpEdit):
        edits_table(json.dumps(noop_edit).encode("utf-8"))
    noop_whole = {**base, "questions": [{"id": "W02", "edits": [], "whole": {
        "path": TERMINAL_GOLDEN, "old_sha256": "a" * 64, "old_length": 1,
        "new_sha256": "a" * 64, "new_length": 1}}]}
    with pytest.raises(NoOpEdit):
        edits_table(json.dumps(noop_whole).encode("utf-8"))


def test_the_site_table_excludes_the_same_literal_sites() -> None:
    for site in OUTPUTS:
        assert site.path not in SAME_LITERAL_EXCLUDED, site
        assert not site.path.startswith("docs/demo3/"), site
    assert all(not path.startswith("docs/demo3/") for path in _WHOLE_OWNER)
    per_module: dict[tuple[str, str], int] = {}
    for site in OUTPUTS:
        if site.literal is not None:
            per_module[(site.path, site.literal)] = per_module.get((site.path, site.literal), 0) + 1
    assert sum(per_module.values()) == 48
    for (path, literal), count in sorted(per_module.items()):
        assert start_bytes(path).decode("utf-8").count(literal) == count, (path, literal[:8])
    for site in OUTPUTS:
        lines = start_bytes(site.path).decode("utf-8").split("\n")
        assert lines[site.line - 1] == site.old, (site.path, site.line)
    # 67-09: a DERIVED_67 site is never in an excluded module, except test_run_service_terminal.py's
    # one SEALED_RECORD_SHA256 line; no derived site is a generation-1 site's line.
    excluded = [(s.path, s.constant) for s in DERIVED_67 if s.path in SAME_LITERAL_EXCLUDED]
    assert excluded == [(TERMINAL_TESTS, "SEALED_RECORD_SHA256")]
    assert all(not site.path.startswith("docs/demo3/") for site in DERIVED_67)
    generation_1 = {(site["path"], site["line"]) for site in sites_67() if site["origin"]}
    assert not generation_1 & {(site["path"], site["line"]) for site in derived_sites_67()}


def test_the_generator_reads_no_site_constant() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    assert site_constant_reads(source) == []
    planted = source + "\n_planted = crash_tests.VERIFY_TERMINAL_SHA256\n"
    assert len(site_constant_reads(planted)) == 1


def _phase_67_producer_sources() -> dict[str, str]:
    """The source of every module-level `_p67_*` and `_g2_*` function of this file, by name."""
    source = Path(__file__).read_bytes().decode("utf-8")
    return {
        node.name: ast.get_source_segment(source, node)
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name.startswith(("_p67_", "_g2_"))
    }


def test_the_no_site_read_check_covers_the_phase_67_producers() -> None:
    """67-09 (D64-02): the no-site-read scope holds every DERIVED_67 owning constant; every
    registered Phase 67 producer is a `_p67_*` function of this file whose source, like its
    `_g2_*` helpers', reads none; a planted producer reading any of them is reported."""
    sources = _phase_67_producer_sources()
    assert {produce.__name__ for produce in PRODUCERS_67.values()} == {
        name for name in sources if name.startswith("_p67_")
    }
    assert set(PRODUCERS_67) == {site.producer for site in DERIVED_67}
    assert {name: site_constant_reads(text) for name, text in sources.items()} == {
        name: [] for name in sources
    }
    added = sorted({site.constant for site in DERIVED_67} - {site.constant for site in OUTPUTS})
    assert len(added) == 12
    for name in added:
        planted = (
            "def _p67_planted(work, patch, values):\n"
            f"    return {{'run_id': crash_tests.{name}}}\n"
        )
        assert site_constant_reads(planted) == [f"Attribute {name} at line 2"], name
    # Load-bearing leg (in memory): the generation-1 scope does not see the planted reads.
    disarm = pytest.MonkeyPatch()
    disarm.setattr(
        sys.modules[__name__], "SITE_CONSTANTS", frozenset(site.constant for site in OUTPUTS)
    )
    try:
        unseen = [name for name in added if not site_constant_reads(f"crash_tests.{name}\n")]
    finally:
        disarm.undo()
    assert unseen == added


def test_main_refuses_a_directory_inside_the_repository(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    def refusing(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("regenerate ran")

    monkeypatch.setattr(sys.modules[__name__], "regenerate", refusing)
    inside = REPO_ROOT / "64-03-refusal-probe"
    assert not inside.exists()
    assert main(["--out", str(inside), "--work", str(tmp_path / "work")]) == 2
    assert main(["--out", str(tmp_path / "out"), "--work", str(inside)]) == 2
    assert main(["--work", str(inside), "--apply", "W01"]) == 2
    assert not inside.exists()
    assert not (tmp_path / "out").exists() and not (tmp_path / "work").exists()


def test_the_generator_runs_offline_through_the_run_service(fresh: dict) -> None:
    assert getattr(sys, NETBLOCK_FLAG, False) is True
    record = json.loads(fresh["files"][TERMINAL_GOLDEN])
    assert record["record_kind"] == "RUN_SERVICE_TERMINAL_RECORD"
    assert record["terminal_state"] == "SEALED"
    rows = record["control_accounting"]
    assert len(rows) == 21
    assert {row["accounting_state"] for row in rows} == {"EVALUATED"}
    assert record["package_sha256"] == _sha(fresh["files"][NEWGOLD])


def test_the_regeneration_does_not_depend_on_the_helper_modules_edits(
    fresh: dict, tmp_path: Path
) -> None:
    _admitted, table = committed_admission()
    sets = helper_source_sets(fresh, table)
    name = "test_run_service_entry"
    assert sets["applied"][name] != sets["e63"][name]
    assert regen_helper_imports() >= {"test_run_service_entry", "test_run_service_crash_matrix"}
    for label, served in sets.items():
        completed, out = run_child(served, tmp_path / label)
        assert child_problems(completed, out, served, fresh) == [], label


# ---------------------------------------------------------------------------------------------
# Generation 2 tests (R67-06, D67-07)
# ---------------------------------------------------------------------------------------------


def test_the_phase_64_tree_is_frozen_from_its_committed_table(fresh: dict) -> None:
    """R67-06: the Phase 64 expected tree is the E63 bytes plus each admitted Phase 64 id's
    recorded edit, and each admitted whole output is the committed blob whose sha256 the table
    records; a fresh regeneration does not move it, a planted table value does."""
    admitted, table = committed_admission()
    expected = expected_tree(admitted, fresh, table)
    for qid, path in (("W01", NEWGOLD), ("W02", TERMINAL_GOLDEN)):
        whole = table[qid]["whole"]
        recorded = (whole["new_sha256"], whole["new_length"])
        assert (_sha(expected[path]), len(expected[path])) == recorded, qid
    planted = copy.deepcopy(fresh)
    for site in planted["sites"]:
        site["new"] = site["new"] + " # planted"
    for path in _WHOLE_OWNER:
        planted["files"][path] = b"planted\n"
    assert expected_tree(admitted, planted, table) == expected
    changed = copy.deepcopy(table)
    [edit] = [e for e in changed["W04"]["edits"] if (e["path"], e["line"]) == (REPLAY, 62)]
    at = len(_TS)
    digit = "0" if edit["new"][at] != "0" else "1"
    edit["new"] = edit["new"][:at] + digit + edit["new"][at + 1 :]
    moved = expected_tree(admitted, fresh, changed)
    assert [path for path in expected if moved[path] != expected[path]] == [REPLAY]


def _answered_record_67(labels: dict[str, str]) -> str:
    sections = []
    for qid, label in labels.items():
        selected = SELECTED + (NOT_RULED if label == NOT_RULED else f'"{label}"')
        sections.append(
            f"## {qid} -- {PATH_OF_67[qid]}\n\n"
            f"**Asked:** 2026-11-29, by the orchestrator's own AskUserQuestion, batch 1.\n\n"
            f'**Question as asked (verbatim):** "question {qid}"\n\n'
            f"{selected}\n\n**Free-text notes (verbatim):** none\n"
        )
    return "# record\n\n" + "\n".join(sections)


_IDS_67: Final[tuple[str, ...]] = ("X02", "X03", "X04", "X05", "X07", "X08", "X09", "X12", "X13")
_ACCEPTED_67: Final[dict[str, str]] = {qid: "Accept (Recommended)" for qid in _IDS_67}
_TABLE_67_STUB: Final[dict] = {
    "questions": {
        "X03": {
            "edits": [{"line": 1, "new": "b", "old": "a"}],
            "kind": "file",
            "path": ENTRY,
            "whole": None,
        }
    },
    "start_commit": START_COMMIT_67,
    "version": 1,
}


def _pre_67(fresh: dict) -> dict:
    admitted, table = committed_admission()
    pre, problems = admission_chain(expected_tree(admitted, fresh, table), ADMISSION_CHAIN)
    assert problems == []
    return pre


def test_the_phase_67_admitted_set_is_read_from_an_answered_record() -> None:
    accepted = _answered_record_67(_ACCEPTED_67)
    assert admitted_ids_67(accepted) == set(_IDS_67)
    assert halt_reasons_67(accepted) == []
    assert halt_reasons_67(accepted.replace("\n", "\r\n")) == []
    kept = _answered_record_67({**_ACCEPTED_67, "X07": "Keep old"})
    assert admitted_ids_67(kept) == set(_IDS_67) - {"X07"}
    assert halt_reasons_67(kept) == ["Keep old"]
    stopped = _answered_record_67({**_ACCEPTED_67, "X04": "Stop", "X13": "Keep old (Recommended)"})
    assert admitted_ids_67(stopped) == set(_IDS_67) - {"X04", "X13"}
    assert halt_reasons_67(stopped) == ["Stop", "Keep old"]
    unruled = _answered_record_67({**_ACCEPTED_67, "X05": NOT_RULED})
    assert admitted_ids_67(unruled) == set(_IDS_67) - {"X05"}
    assert halt_reasons_67(unruled) == [NOT_RULED]
    heading = f"## X07 -- {CRASH}"
    for malformed in (f"## X07 - {CRASH}", f"## W07 -- {CRASH}", f"## X07 -- {CRASH} extra"):
        planted = accepted.replace(heading, malformed)
        assert planted != accepted
        assert halt_reasons_67(planted) == [f"malformed section heading {malformed!r}"]
        with pytest.raises(RecordError, match="malformed section heading"):
            admitted_ids_67(planted)
    refusals = (
        (accepted.replace(heading, f"## X99 -- {CRASH}"), "not a Phase 67 question id"),
        (accepted.replace(heading, f"## X07 -- {LEDGER}"), "the heading names"),
        (_answered_record_67({**_ACCEPTED_67, "X08": "Rewrite"}), "label set"),
        (accepted + "\n" + accepted.split("\n\n", 1)[1], "second section"),
    )
    for text, reason in refusals:
        with pytest.raises(RecordError, match=reason):
            admitted_ids_67(text)
    # The generation-1 parser does not read a Phase 67 record (the id sets are distinct).
    with pytest.raises(RecordError, match="not a Phase 64 question id"):
        admitted_ids(accepted)


def test_apply67_refuses_a_halting_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    halting = r"the committed Phase 67 record halts \(D67-03\): Keep old"
    with pytest.raises(ApplyRefused, match=halting):
        apply_plan_67(["X03"], {"X03"}, {}, {}, {}, {}, halts=["Keep old"])
    # Load-bearing leg (in memory): without the halt the same call refuses for another cause.
    with pytest.raises(ApplyRefused, match="has no entry in the committed Phase 67 edits table"):
        apply_plan_67(["X03"], {"X03"}, {}, {}, {}, {}, halts=[])

    def refusing(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("regenerate ran")

    module = sys.modules[__name__]
    monkeypatch.setattr(module, "regenerate", refusing)
    monkeypatch.setattr(module, "_inside_repository", lambda _value: False)
    # IN67-05: independent of HEAD's re-ask record.
    monkeypatch.setattr(module, "committed_reask_67", lambda: (None, None))
    stub = json.dumps(_TABLE_67_STUB).encode("utf-8")
    kept = _answered_record_67({"X03": "Keep old"})
    monkeypatch.setattr(module, "committed_67", lambda: (kept, stub))
    work = tmp_path / "work"
    assert main(["--work", str(work), "--apply67", "X03"]) == 3
    assert "refused: the committed Phase 67 record halts (D67-03): Keep old" in (
        capsys.readouterr().err
    )
    assert work.is_dir() and list(work.iterdir()) == []
    monkeypatch.setattr(module, "committed_67", lambda: (None, None))
    assert main(["--work", str(work), "--apply67", "X03"]) == 3
    assert "no committed Phase 67 record and edits table" in capsys.readouterr().err
    # Load-bearing leg (in memory): an accepting record reaches regenerate.
    accepted = _answered_record_67({"X03": "Accept"})
    monkeypatch.setattr(module, "committed_67", lambda: (accepted, stub))
    with pytest.raises(AssertionError, match="regenerate ran"):
        main(["--work", str(work), "--apply67", "X03"])


def test_apply67_writes_only_admitted_ids(pre_label: dict) -> None:
    fresh = pre_label  # P69-A1: the regeneration with the C69-L label disarmed in memory
    pre = _pre_67(fresh)
    table = edits_table_67(emit_67_bytes(fresh))
    ids = sorted(table)
    assert len(ids) >= 2
    tree = dict(pre)
    for qid in ids:
        path = table[qid]["path"]
        planned = apply_plan_67([qid], set(ids), table, fresh, tree, pre, halts=[])
        assert sorted(planned) == [path], qid
        assert planned[path] != pre[path]
        assert planned[path] == question_bytes_67(table[qid], pre[path], fresh)
        # Already applied, the same id plans the same bytes again.
        again = apply_plan_67([qid], set(ids), table, fresh, {**tree, **planned}, pre, halts=[])
        assert again == planned
    pair = ids[:2]
    planned = apply_plan_67(pair, set(ids), table, fresh, tree, pre, halts=[])
    assert sorted(planned) == sorted(table[qid]["path"] for qid in pair)
    first = ids[0]
    with pytest.raises(ApplyRefused, match="is not admitted"):
        apply_plan_67([first], set(ids) - {first}, table, fresh, tree, pre, halts=[])
    drifted = copy.deepcopy(table)
    question = next(q for q in drifted.values() if q["edits"])
    question["edits"][0]["new"] = question["edits"][0]["new"] + " "
    with pytest.raises(ApplyRefused, match="drift"):
        apply_plan_67([first], set(ids), drifted, fresh, tree, pre, halts=[])
    planted = {**tree, table[first]["path"]: b"# planted\n"}
    with pytest.raises(ApplyRefused, match="neither its bytes before"):
        apply_plan_67([first], set(ids), table, fresh, planted, pre, halts=[])
    # The expected tree's Phase 67 step applies exactly the admitted ids' questions.
    edited = next(qid for qid in ids if table[qid]["edits"])
    record = _answered_record_67({**{qid: "Keep old" for qid in ids}, edited: "Accept"})
    raw = emit_67_bytes(fresh)
    stepped, problems = phase_67_step(pre, fresh, record, raw)
    assert problems == []
    path = table[edited]["path"]
    assert [p for p in pre if stepped[p] != pre[p]] == [path]
    applied = apply_plan_67([edited], {edited}, table, fresh, tree, pre, halts=[])
    assert stepped[path] == applied[path]
    document = json.loads(raw)
    document["questions"][edited]["edits"][0]["new"] += " "
    drifted_raw = json.dumps(document).encode("utf-8")
    assert phase_67_step(pre, fresh, record, drifted_raw) == (
        pre,
        [f"{edited}: the recorded edits differ from a fresh regeneration"],
    )


def test_the_phase_67_record_and_table_are_both_present_or_both_absent() -> None:
    record, raw = committed_67()
    assert presence_67_problems(record, raw) == []
    assert (record is None) == (raw is None)
    assert presence_67_problems(None, None) == []
    assert presence_67_problems("# record\n", b"{}") == []
    tail = "is not (both or neither)"
    only_record = [f"{RULINGS_RECORD_67} is committed but {EDITS_TABLE_67} {tail}"]
    only_table = [f"{EDITS_TABLE_67} is committed but {RULINGS_RECORD_67} {tail}"]
    assert presence_67_problems("# record\n", None) == only_record
    assert presence_67_problems(None, b"{}") == only_table
    pre = {ENTRY: b"entry\n"}
    assert phase_67_step(pre, {}, "# record\n", None) == (pre, only_record)
    assert phase_67_step(pre, {}, None, b"{}") == (pre, only_table)
    assert phase_67_step(pre, {}, None, None) == (pre, [])


# X67-18: the re-ask record binding. A packet stand-in and a re-ask record built like the
# answered Phase 67 records above, citing the stand-in's sha256 on its one packet line.
_REASK_PACKET: Final[bytes] = b"# packet addendum stand-in\n"


def _reask_record_67(labels: dict[str, str], cited: str) -> str:
    sections = _answered_record_67(labels).split("\n\n", 1)[1]
    return f"# re-ask\n\n{REASK_PACKET_LINE}`{cited}`\n\n{sections}"


def _refusal_67(call: Callable[[], object]) -> str:
    try:
        call()
    except RecordError as exc:
        return str(exc)
    return "no refusal"


def test_the_reask_record_rules_the_reask_ids() -> None:
    """X67-18: X13's record section never admits; the re-ask record alone rules it."""
    record = _answered_record_67(_ACCEPTED_67)
    others = set(_IDS_67) - {"X13"}
    cited = _sha(_REASK_PACKET)
    assert reasked_67(record, None, None) == (others, [])
    assert reasked_67(record, None, _REASK_PACKET) == (others, [])
    for label, admitted, halts in (
        ("Accept (Recommended)", set(_IDS_67), []),
        ("Keep old", others, ["Keep old"]),
        ("Stop", others, ["Stop"]),
        (NOT_RULED, others, [NOT_RULED]),
    ):
        reask = _reask_record_67({"X13": label}, cited)
        assert reasked_67(record, reask, _REASK_PACKET) == (admitted, halts), label
    unanswered = f"# re-ask\n\n{REASK_PACKET_LINE}`{cited}`\n"
    assert reasked_67(record, unanswered, _REASK_PACKET) == (others, [])
    # The record's own X13 section is replaced, whatever it selected.
    kept = _answered_record_67({**_ACCEPTED_67, "X13": "Keep old"})
    assert reasked_67(kept, None, None) == (others, [])
    accept = _reask_record_67({"X13": "Accept"}, cited)
    assert reasked_67(kept, accept, _REASK_PACKET) == (set(_IDS_67), [])
    # The committed state: without a committed re-ask record X13 is not admitted, the rest is.
    committed, _raw = committed_67()
    reask, packet = committed_reask_67()
    if committed is not None and reask is None:
        assert reasked_67(committed, reask, packet)[0] == admitted_ids_67(committed) - {"X13"}
    assert REASK_IDS_67 == frozenset({"X13"})


def test_the_reask_record_is_refused_unless_well_formed() -> None:
    record = _answered_record_67(_ACCEPTED_67)
    cited = _sha(_REASK_PACKET)
    accept = _reask_record_67({"X13": "Accept"}, cited)
    section = accept.split("\n\n", 2)[2]
    for reask, packet, reason in (
        (accept + "\n" + section, _REASK_PACKET, "X13 has a second section"),
        (_reask_record_67({"X07": "Accept"}, cited), _REASK_PACKET, "re-ask question id"),
        (_reask_record_67({"X13": "Accept"}, "0" * 64), _REASK_PACKET, "does not cite"),
        (accept, None, "does not cite"),
        (accept, _REASK_PACKET + b" ", "does not cite"),
        (accept.replace(REASK_PACKET_LINE, "**Packet:** "), _REASK_PACKET, "0 packet addendum"),
        (f"{REASK_PACKET_LINE}`{cited}`\n" + accept, _REASK_PACKET, "2 packet addendum"),
    ):
        assert reason in _refusal_67(lambda r=reask, p=packet: reasked_67(record, r, p)), reason


def test_apply67_plans_a_reask_id_only_under_its_reask_record(pre_label: dict) -> None:
    fresh = pre_label  # P69-A1: the regeneration with the C69-L label disarmed in memory
    pre = _pre_67(fresh)
    table = edits_table_67(emit_67_bytes(fresh))
    assert "X13" in table and table["X13"]["path"] == LEDGER
    record = _answered_record_67({qid: "Accept" for qid in table})
    admitted, halts = reasked_67(record, None, None)
    assert "X13" not in admitted and halts == []
    stepped, problems = phase_67_step(pre, fresh, record, emit_67_bytes(fresh))
    # X67-19: a synthetic record is never overridden by the committed re-ask record.
    assert stepped[LEDGER] == pre[LEDGER] and problems == []
    accept = _reask_record_67({"X13": "Accept"}, _sha(_REASK_PACKET))
    reask = (accept, _REASK_PACKET)
    stepped, problems = phase_67_step(pre, fresh, record, emit_67_bytes(fresh), reask=reask)
    assert stepped[LEDGER] != pre[LEDGER] and problems == []
    try:
        apply_plan_67(["X13"], admitted, table, fresh, dict(pre), pre, halts=halts)
        refused = "no refusal"
    except ApplyRefused as exc:
        refused = str(exc)
    assert "is not admitted" in refused
    reask = _reask_record_67({"X13": "Accept"}, _sha(_REASK_PACKET))
    admitted, halts = reasked_67(record, reask, _REASK_PACKET)
    planned = apply_plan_67(["X13"], admitted, table, fresh, dict(pre), pre, halts=halts)
    assert sorted(planned) == [LEDGER]


def test_apply67_refuses_a_halting_or_unbound_reask_record(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def refusing(*_args: object, **_kwargs: object) -> dict:
        raise AssertionError("regenerate ran")

    module = sys.modules[__name__]
    monkeypatch.setattr(module, "regenerate", refusing)
    monkeypatch.setattr(module, "_inside_repository", lambda _value: False)
    stub = json.dumps(_TABLE_67_STUB).encode("utf-8")
    record = _answered_record_67({"X03": "Accept", "X13": "Accept"})
    monkeypatch.setattr(module, "committed_67", lambda: (record, stub))
    cited = _sha(_REASK_PACKET)
    work = tmp_path / "work"
    for reask, reason in (
        (_reask_record_67({"X13": "Keep old"}, cited), "(D67-03): Keep old"),
        (_reask_record_67({"X13": "Stop"}, cited), "(D67-03): Stop"),
        (_reask_record_67({"X13": "Accept"}, "0" * 64), "does not cite"),
    ):
        monkeypatch.setattr(module, "committed_reask_67", lambda r=reask: (r, _REASK_PACKET))
        assert main(["--work", str(work), "--apply67", "X03"]) == 3
        assert reason in capsys.readouterr().err, reason
    # In memory: an accepting re-ask record reaches regenerate.
    accept = _reask_record_67({"X13": "Accept"}, cited)
    monkeypatch.setattr(module, "committed_reask_67", lambda: (accept, _REASK_PACKET))
    try:
        main(["--work", str(work), "--apply67", "X03"])
        reached = False
    except AssertionError as exc:
        reached = str(exc) == "regenerate ran"
    assert reached


def test_the_reask_binding_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    """X67-18 disarm legs, in memory: with no re-ask ids the record's own X13 Accept admits X13
    again, and with every digest read as the all-zero one a wrong citation is accepted; each
    makes the rule test fail."""
    module = sys.modules[__name__]
    test_the_reask_record_rules_the_reask_ids()
    test_the_reask_record_is_refused_unless_well_formed()
    record = _answered_record_67(_ACCEPTED_67)
    failed = []
    for name, value, rule in (
        ("REASK_IDS_67", frozenset(), test_the_reask_record_rules_the_reask_ids),
        ("_sha", lambda _data: "0" * 64, test_the_reask_record_is_refused_unless_well_formed),
    ):
        with monkeypatch.context() as disarm:
            disarm.setattr(module, name, value)
            try:
                rule()
                failed.append(False)
            except AssertionError:
                failed.append(True)
    assert failed == [True, True]
    with monkeypatch.context() as disarm:
        disarm.setattr(module, "REASK_IDS_67", frozenset())
        assert "X13" in reasked_67(record, None, None)[0]


def test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration(pre_label: dict) -> None:
    fresh = pre_label  # P69-A1: the regeneration with the C69-L label disarmed in memory
    record, raw = committed_67()
    pre = _pre_67(fresh)
    emitted = emit_67_bytes(fresh)
    assert emitted == emit_67_bytes(fresh)
    assert emitted.endswith(b"}\n") and b"\r" not in emitted
    # IN67-05 (W7): both records are committed; the former absent-table branch was dead.
    assert record is not None and raw is not None
    assert raw == emitted
    table = edits_table_67(emitted)
    assert set(table) <= set(QUESTION_KINDS_67)
    for qid, question in table.items():
        before = pre[question["path"]]
        assert question_bytes_67(question, before, fresh) != before, qid
    new_at = {(site["path"], site["line"]): site["new"] for site in fresh["sites"]}
    derived_at = {(site["path"], site["line"]): site["new"] for site in fresh["derived"]}
    for qid in sorted(set(QUESTION_KINDS_67) - set(table)):
        path = PATH_OF_67[qid]
        if path in _WHOLE_OWNER:
            assert fresh["files"][path] == start_bytes_67(path), qid
        for site in (s for s in sites_67() if s["path"] == path):
            if site["origin"] is None:
                assert derived_at[(path, site["line"])] == site["old"], (qid, site["line"])
            else:
                assert new_at[site["origin"]] == site["old"], (qid, site["line"])
    # 67-09: the four GEN2_CANDIDATES are candidate paths whose expected bytes before the Phase 67
    # step are their START_COMMIT_67 bytes; each derived site's question edits its own line.
    assert GEN2_CANDIDATES == (IDENTITY, SINGLE_USE, STORE_SEALED, TERMINAL_TESTS)
    assert [ID_OF_67[path] for path in GEN2_CANDIDATES] == ["X15", "X16", "X17", "X18"]
    for path in GEN2_CANDIDATES:
        assert pre[path] == start_bytes_67(path), path
    edited = {(table[qid]["path"], edit["line"]) for qid in table for edit in table[qid]["edits"]}
    changed = {(s["path"], s["line"]) for s in fresh["derived"] if s["new"] != s["old"]}
    assert changed <= edited


# CR67-01, WR67-01, WR67-02 (X67-23): the ruled after-bytes binding, the committed-halt gate and
# the --apply67 START_COMMIT_67 check. No length or digest is typed below; each is read.
_RULED_IDS_67: Final[frozenset[str]] = frozenset(
    {"X02", "X03", "X04", "X05", "X07", "X08", "X09", "X12", "X13", "X15", "X16", "X17", "X18"}
)


def _ruled_refusal_67(
    record: str, packet: bytes | None, reask: str | None, reask_packet: bytes | None
) -> str:
    try:
        ruled_after_67(record, packet, reask, reask_packet)
    except RecordError as exc:
        return str(exc)
    return "no refusal"


def _apply_refusal_67(call: Callable[[], object]) -> str:
    try:
        call()
    except ApplyRefused as exc:
        return str(exc)
    return "no refusal"


def test_the_ruled_after_bytes_are_read_from_the_committed_packets() -> None:
    """CR67-01: the committed records bind each ruled id to the after-bytes its question showed,
    read from the sha-bound packets, here over the frozen Phase 67 tree (START_COMMIT_69 bytes,
    R69-06); every way the binding is unfounded is a RecordError."""
    record, _raw = committed_67()
    reask, reask_packet = committed_reask_67()
    packet = _blob("HEAD", PACKET_67)
    assert record is not None and reask is not None
    assert packet is not None and reask_packet is not None
    ruled = committed_ruled_67()
    assert ruled == ruled_after_67(record, packet, reask, reask_packet)
    assert set(ruled) == _RULED_IDS_67
    for qid in sorted(ruled):
        data = start_bytes_69(PATH_OF_67[qid])
        assert data is not None, qid
        assert ruled[qid] == (len(data), _sha(data)), qid
    # The re-ask replaced X13's after-bytes; the main packet's X13 section is never read for it.
    assert ruled["X13"] != packet_after_67(packet, {"X13"})["X13"]
    text = packet.decode("utf-8")
    length, sha = packet_after_67(packet, {"X03"})["X03"]
    line = f"- After: {length} B, sha256 `{sha}`."
    assert text.count(line) == 1
    digit = "0" if sha[0] != "0" else "1"
    heading = f"## X03 -- {ENTRY}\n"
    assert text.count(heading) == 1
    second = record.replace("\n\n## ", f"\n{_sha(b'second')}\n\n## ", 1)
    assert second != record
    cases = (
        (record, None, "the Phase 67 packet is not committed"),
        (record, packet + b" ", "the rulings record does not cite the sha256 of its packet"),
        (second, packet, "the rulings record preamble cites 2 sha256 values, not 1"),
    )
    for text_record, data, reason in cases:
        refusal = _ruled_refusal_67(text_record, data, reask, reask_packet)
        assert reason in refusal, (reason, refusal)
    recited = (
        (text.replace(line + "\n", "", 1), "X03: 0 after lines in the packet section"),
        (text.replace(line + "\n", line + "\n" + line + "\n", 1), "X03: 2 after lines"),
        (text.replace(line, line[:-1], 1), "X03: the packet's after line is malformed"),
        (
            text.replace(line, line.replace(sha, digit + sha[1:]), 1),
            "X03: the ruled question does not show the packet's after-bytes",
        ),
        (
            text.replace(heading, f"## Y03 -- {ENTRY}\n", 1),
            f"X03: the packet has no section for {ENTRY}",
        ),
    )
    for modified_text, reason in recited:
        modified = modified_text.encode("utf-8")
        assert modified != packet, reason
        cited = record.replace(_sha(packet), _sha(modified))
        assert cited != record, reason
        refusal = _ruled_refusal_67(cited, modified, reask, reask_packet)
        assert reason in refusal, (reason, refusal)
    reask_cases = (
        (None, "the re-ask packet is not committed"),
        (reask_packet + b" ", "the re-ask record does not cite the sha256 of its packet"),
    )
    for data, reason in reask_cases:
        refusal = _ruled_refusal_67(record, packet, reask, data)
        assert reason in refusal, (reason, refusal)


def test_admission_is_bound_to_the_ruled_after_bytes(
    pre_label: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR67-01: a table re-emitted from a regeneration that moves one value has no drift, yet the
    step and --apply67's plan refuse the id until a ruling shows those bytes (the ruled bytes read
    from the frozen Phase 67 tree, START_COMMIT_69, R69-06); with the packet absent the step, the
    plan and the tree gate fail closed."""
    fresh = pre_label  # P69-A1: the regeneration with the C69-L label disarmed in memory
    module = sys.modules[__name__]
    pre = _pre_67(fresh)
    record, raw = committed_67()
    reask = committed_reask_67()
    assert record is not None and raw is not None
    admitted = reasked_67(record, *reask)[0]
    # Leg X02: the whole file, one byte flipped.
    flipped = copy.deepcopy(fresh)
    data = bytearray(flipped["files"][TERMINAL_GOLDEN])
    data[len(data) // 2] ^= 0x01
    flipped["files"][TERMINAL_GOLDEN] = bytes(data)
    raw2 = emit_67_bytes(flipped)
    assert table_drift_67(edits_table_67(raw2), flipped) == []
    ruled_bytes = start_bytes_69(TERMINAL_GOLDEN)
    assert ruled_bytes is not None
    expected = (
        f"X02: the after-bytes {_describe(bytes(data))} are not the {len(ruled_bytes)} B sha256"
        f" {_sha(ruled_bytes)[:16]} its ruling was shown"
    )
    stepped, problems = phase_67_step(pre, flipped, record, raw2, reask=reask)
    assert problems == [expected]
    assert problems[0].startswith("X02: the after-bytes")
    assert problems[0].endswith("its ruling was shown")
    assert stepped[TERMINAL_GOLDEN] == pre[TERMINAL_GOLDEN]
    table2 = edits_table_67(raw2)
    refusal = _apply_refusal_67(
        lambda: apply_plan_67(["X02"], admitted, table2, flipped, dict(pre), pre, halts=[])
    )
    assert refusal == expected
    # Leg X13: the lowest-line derived site of the ledger, its first hex digit changed.
    changed = copy.deepcopy(fresh)
    site = min((s for s in changed["derived"] if s["path"] == LEDGER), key=lambda s: s["line"])
    value = site["new"][len(site["prefix"]) :]
    at = len(site["prefix"]) + next(i for i, c in enumerate(value) if c in "0123456789abcdef")
    digit = "0" if site["new"][at] != "0" else "1"
    site["new"] = site["new"][:at] + digit + site["new"][at + 1 :]
    raw3 = emit_67_bytes(changed)
    table3 = edits_table_67(raw3)
    assert table_drift_67(table3, changed) == []
    after = question_bytes_67(table3["X13"], pre[LEDGER], changed)
    ledger = start_bytes_69(LEDGER)
    assert ledger is not None and after != ledger
    expected = (
        f"X13: the after-bytes {_describe(after)} are not the {len(ledger)} B sha256"
        f" {_sha(ledger)[:16]} its ruling was shown"
    )
    stepped, problems = phase_67_step(pre, changed, record, raw3, reask=reask)
    assert problems == [expected]
    assert problems[0].startswith("X13: the after-bytes")
    assert problems[0].endswith("its ruling was shown")
    assert stepped[LEDGER] == pre[LEDGER]
    refusal = _apply_refusal_67(
        lambda: apply_plan_67(["X13"], admitted, table3, changed, dict(pre), pre, halts=[])
    )
    assert refusal == expected
    # Leg fail-closed: the packet absent at HEAD.
    table = edits_table_67(raw)
    with monkeypatch.context() as absent:
        absent.setattr(module, "PACKET_67", PH67 + "/67-WOUT-PACKET-ABSENT.md")
        assert phase_67_step(pre, fresh, record, raw, reask=reask) == (
            pre,
            ["Phase 67: the Phase 67 packet is not committed"],
        )
        refusal = _apply_refusal_67(
            lambda: apply_plan_67(["X02"], admitted, table, fresh, dict(pre), pre, halts=[])
        )
        assert "the ruled after-bytes cannot be read" in refusal
        tree_problems = admitted_tree_problems(fresh, ADMISSION_CHAIN)
        assert "Phase 67: the Phase 67 packet is not committed" in tree_problems


def test_the_ruled_bytes_binding_is_load_bearing(
    pre_label: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR67-01 disarm legs, in memory: with the ruled-bytes problem, the packet citation or the
    question-shows check disarmed, its rule test fails with AssertionError."""
    fresh = pre_label  # P69-A1: the regeneration with the C69-L label disarmed in memory
    module = sys.modules[__name__]
    test_the_ruled_after_bytes_are_read_from_the_committed_packets()
    test_admission_is_bound_to_the_ruled_after_bytes(fresh, monkeypatch)

    def bound_rule() -> None:
        test_admission_is_bound_to_the_ruled_after_bytes(fresh, monkeypatch)

    failed = []
    for name, value, rule in (
        ("ruled_after_problem_67", lambda *_a: None, bound_rule),
        (
            "_citation_problem_67",
            lambda *_a: None,
            test_the_ruled_after_bytes_are_read_from_the_committed_packets,
        ),
        (
            "_question_shows_67",
            lambda *_a: True,
            test_the_ruled_after_bytes_are_read_from_the_committed_packets,
        ),
    ):
        with monkeypatch.context() as disarm:
            disarm.setattr(module, name, value)
            try:
                rule()
                failed.append(False)
            except AssertionError:
                failed.append(True)
    assert failed == [True, True, True]


def _admits_the_ruled_ids_67(record: str, reask: str | None, packet: bytes | None) -> None:
    admitted, halts = reasked_67(record, reask, packet)
    assert halts == []
    assert admitted == _RULED_IDS_67


def test_the_committed_phase_67_record_admits_the_ruled_ids_and_does_not_halt(
    fresh: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR67-01: the committed record and its re-ask record admit exactly the 13 ruled ids and do
    not halt; a planted Stop, Keep old or Not ruled fails that check, and a halting committed
    re-ask record is a tree-gate problem."""
    module = sys.modules[__name__]
    record, _raw = committed_67()
    reask, packet = committed_reask_67()
    assert record is not None and reask is not None
    _admits_the_ruled_ids_67(record, reask, packet)
    accept = SELECTED + '"Accept (Recommended)"'
    stopped = record + "\n" + _answered_record_67({"X06": "Stop"}).split("\n\n", 1)[1]
    kept = reask.replace(accept, SELECTED + '"Keep old"')
    heading = f"## X03 -- {ENTRY}\n"
    head, tail = record.split(heading, 1)
    unruled = head + heading + tail.replace(accept, SELECTED + NOT_RULED, 1)
    assert kept != reask and unruled != record
    for planted_record, planted_reask in ((stopped, reask), (record, kept), (unruled, reask)):
        with pytest.raises(AssertionError):
            _admits_the_ruled_ids_67(planted_record, planted_reask, packet)
    with monkeypatch.context() as planted:
        planted.setattr(module, "committed_reask_67", lambda: (kept, packet))
        tree_problems = admitted_tree_problems(fresh, ADMISSION_CHAIN)
        assert "the committed Phase 67 record halts (D67-03): Keep old" in tree_problems


def _start_commit_refusal_67(
    fresh: dict, pre: dict, planted: dict, table: dict, raw: bytes
) -> None:
    expected = f"{TERMINAL_GOLDEN}: before X02 it is not its START_COMMIT_67 bytes"
    refusal = _apply_refusal_67(
        lambda: apply_plan_67(["X02"], {"X02"}, table, fresh, dict(planted), planted, halts=[])
    )
    assert refusal == expected
    record = _answered_record_67({"X02": "Accept"})
    assert phase_67_step(planted, fresh, record, raw)[1] == [expected]
    planned = apply_plan_67(["X02"], {"X02"}, table, fresh, dict(pre), pre, halts=[])
    assert sorted(planned) == [TERMINAL_GOLDEN]


def test_apply67_refuses_a_path_not_at_its_start_commit_bytes(
    pre_label: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR67-02: --apply67's plan refuses a path whose pre bytes are not its START_COMMIT_67
    bytes, with phase_67_step's message; with that check disarmed in memory it plans the write."""
    fresh = pre_label  # P69-A1: the regeneration with the C69-L label disarmed in memory
    module = sys.modules[__name__]
    pre = _pre_67(fresh)
    raw = emit_67_bytes(fresh)
    table = edits_table_67(raw)
    planted = {**pre, TERMINAL_GOLDEN: pre[TERMINAL_GOLDEN] + b"\n"}
    _start_commit_refusal_67(fresh, pre, planted, table, raw)
    with monkeypatch.context() as disarm:
        disarm.setattr(module, "_start_problem_67", lambda *_a: None)
        with pytest.raises(AssertionError):
            _start_commit_refusal_67(fresh, pre, planted, table, raw)


# Generation 3, first half (Phase 69, P69-A1, DOUT-01): the frozen Phase 67 step.
# Every name whose call or reference would let the frozen step read a regeneration.
_REGENERATING_NAMES: Final[frozenset[str]] = frozenset(
    {
        "regenerate",
        "_pre_label_regeneration",
        "emit_67_bytes",
        "phase_67_table",
        "table_drift_67",
        "question_bytes_67",
        "phase_67_step",
        "apply_plan_67",
        "fresh",
        "pre_label",
    }
)


def _regenerating_reads(name: str) -> list[str]:
    """Every parameter, Name or Attribute in the body of this file's module-level function `name`
    that is a regenerating name or a registered producer."""
    source = Path(__file__).read_bytes().decode("utf-8")
    [function] = [
        node
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name == name
    ]
    producers = {produce.__name__ for produce in (*PRODUCERS.values(), *PRODUCERS_67.values())}
    names = _REGENERATING_NAMES | producers
    found = [f"parameter {a.arg}" for a in function.args.kwonlyargs + function.args.args]
    found = [entry_ for entry_ in found if entry_.split(" ", 1)[1] in names]
    for node in ast.walk(function):
        if isinstance(node, ast.Name) and node.id in names:
            found.append(f"Name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in names:
            found.append(f"Attribute {node.attr} at line {node.lineno}")
    return found


def test_the_phase_67_tree_is_frozen_from_its_committed_record(fresh: dict) -> None:
    """P69-A1 (DOUT-01), R69-05: every admitted Phase 67 path at START_COMMIT_69 (the frozen Phase
    67 tree) is the after-bytes its ruled question was shown (CR67-01), and in the tree too unless
    an admitted Phase 69 id moves it; the frozen step moves exactly those paths, to exactly those
    bytes, with no problem; its body reads START_COMMIT_69 bytes, never the working tree, and
    reads no regeneration and calls no producer (AST)."""
    record, raw = committed_67()
    assert record is not None and raw is not None
    admitted = reasked_67(record, *committed_reask_67())[0]
    ruled = committed_ruled_67()
    assert admitted == set(ruled) == _RULED_IDS_67
    record_69, _raw_69 = committed_69()
    moved_69 = set()
    if record_69 is not None:
        moved_69 = {PATH_OF_69[qid] for qid in admitted_ids_69(record_69)}
    for qid in sorted(admitted):
        data = start_bytes_69(PATH_OF_67[qid])
        assert data is not None, qid
        assert (len(data), _sha(data)) == ruled[qid], qid
        if PATH_OF_67[qid] not in moved_69:
            assert _tree_bytes(PATH_OF_67[qid]) == data, qid
    pre = _pre_67(fresh)
    final, problems = frozen_67_step(pre)
    assert problems == []
    moved = {path for path in pre if final[path] != pre[path]}
    assert moved == {PATH_OF_67[qid] for qid in admitted}
    for qid in sorted(admitted):
        path = PATH_OF_67[qid]
        assert (len(final[path]), _sha(final[path])) == ruled[qid], qid
    assert _regenerating_reads("frozen_67_step") == []
    source = Path(__file__).read_bytes().decode("utf-8")
    [step] = [
        node
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef) and node.name == "frozen_67_step"
    ]
    step_names = {node.id for node in ast.walk(step) if isinstance(node, ast.Name)}
    assert "start_bytes_69" in step_names and "_tree_bytes" not in step_names
    # The AST check sees a regenerating read: phase_67_step takes `fresh` and emits from it.
    assert "parameter fresh" in _regenerating_reads("phase_67_step")
    assert any(f.startswith("Name emit_67_bytes") for f in _regenerating_reads("phase_67_step"))


def test_the_frozen_phase_67_step_is_load_bearing(fresh: dict, pre_label: dict) -> None:
    """P69-A1 disarm legs, in memory: one ruled after sha altered gives exactly one named problem
    and leaves that path at its pre bytes; with the admission readers (and the Phase 69 record)
    disarmed the frozen step gives the START_COMMIT_67 bytes and the tree gate names every
    admitted path. The label moves the fresh terminal golden off its ruled after; the pre-label
    regeneration reproduces it, and its disarm is undone. R69-05: the frozen step's bytes are the
    START_COMMIT_69 bytes."""
    module = sys.modules[__name__]
    golden = start_bytes_69(TERMINAL_GOLDEN)
    assert golden is not None
    assert (len(golden), _sha(golden)) == committed_ruled_67()["X02"]
    assert pre_label["files"][TERMINAL_GOLDEN] == golden != fresh["files"][TERMINAL_GOLDEN]
    assert LABEL_FIELD in terminal.TERMINAL_FIELDS and len(terminal.TERMINAL_FIELDS) == 14
    pre = _pre_67(fresh)
    ruled = committed_ruled_67()
    final, problems = frozen_67_step(pre, ruled=ruled)
    assert problems == []
    length, sha = ruled["X03"]
    digit = "0" if sha[0] != "0" else "1"
    altered = {**ruled, "X03": (length, digit + sha[1:])}
    data = start_bytes_69(ENTRY)
    assert data is not None
    stepped, problems = frozen_67_step(pre, ruled=altered)
    named = (
        f"{ENTRY}: X03 START_COMMIT_69 bytes {_describe(data)} are not its ruled after"
        f" {length} B sha256 {digit + sha[1:16]}"
    )
    assert problems == [named]
    assert [path for path in pre if stepped[path] != final[path]] == [ENTRY]
    assert stepped[ENTRY] == pre[ENTRY] != data
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(module, "committed_67", lambda: (None, None))
        disarm.setattr(module, "committed_reask_67", lambda: (None, None))
        disarm.setattr(module, "committed_69", lambda: (None, None))
        unadmitted, problems = frozen_67_step(pre)
        tree_problems = admitted_tree_problems(fresh, ADMISSION_CHAIN)
    finally:
        disarm.undo()
    assert problems == []
    paths = sorted(PATH_OF_67[qid] for qid in _RULED_IDS_67)
    for path in paths:
        assert unadmitted[path] == start_bytes_67(path), path
    assert [problem.split(":")[0] for problem in tree_problems] == paths
    # Restored: the frozen step and the tree gate are clean again.
    assert frozen_67_step(pre) == (final, [])
    assert admitted_tree_problems(fresh, ADMISSION_CHAIN) == []


# ---------------------------------------------------------------------------------------------
# Generation 3 tests, second half (Phase 69, P69-A1, DOUT-01)
# ---------------------------------------------------------------------------------------------

PREREG_69: Final[str] = PH69 + "/69-PREREG.md"
# 69-PREREG.md as committed at C69-R (95b8b6ab08); _MOVED_SITES_69 is copied from its § Moved
# sites: (path, START_COMMIT_69 line, constant, producer, kind, key, base-line), in record order.
_PREREG_69_SHA256: Final[str] = "74fc0d2cdaa509f42fccd38ca4899b245bbb1086c8904857e18933da9dc00de2"
_MOVED_SITES_69: Final[tuple[tuple[str, int, str, str, str, str, int], ...]] = (
    (COMMAND, 527, _CMD_TEST, "command_sealed", "gen1", "terminal_sha256", 527),
    (COMMAND, 1226, _REL_TEST, "command_relative", "gen1", "terminal_sha256", 1226),
    (CRASH, 456, "TERMINAL_SHA256", "crash_row_20", "gen1", "terminal_sha256", 456),
    (CRASH, 1567, "VERIFY_TERMINAL_SHA256", "verify_seal", "gen1", "terminal_sha256", 1567),
    (CRASH, 1571, "VERIFY_RESEALED_SHA256", "verify_row_41", "gen1", "terminal_sha256", 1571),
    (CRASH, 1935, "SEAL_ENVELOPES", _C + "1", "derived", "seal:input", 1935),
    (CRASH, 1943, "SEAL_ENVELOPES", _C + "2", "derived", "seal:resume_auth", 1943),
    (CRASH, 1951, "SEAL_ENVELOPES", _C + "3", "derived", "seal:spent", 1951),
    (CRASH, 1959, "SEAL_ENVELOPES", _C + "4", "derived", "seal:race", 1959),
    (CRASH, 1967, "SEAL_ENVELOPES", "seal_finish", "gen1", "terminal_sha256", 1967),
    (CRASH, 1975, _SN, _C + "5", "derived", "seal_next:input", 1975),
    (CRASH, 1976, _SN, _C + "6", "derived", "seal_next:resume_auth", 1976),
    (CRASH, 1977, _SN, _C + "7", "derived", "seal_next:spent", 1977),
    (CRASH, 1978, _SN, _C + "3", "derived", "seal_next:race", 1978),
    (CRASH, 2758, _FF, _C + "8", "derived", "fresh:assembly_changed", 2758),
    (CRASH, 2766, _FF, _C + "9", "derived", "fresh:assembly_refused", 2766),
    (CRASH, 2774, _FF, _C + "8", "derived", "fresh:bound_changed", 2774),
    (CRASH, 2782, _FF, _C + "10", "derived", "fresh:package_refused", 2782),
    (CRASH, 2790, _FF, _C + "11", "derived", "fresh:raised", 2790),
    (CRASH, 2797, _FN, _C + "12", "derived", "fresh_next:assembly_changed", 2797),
    (CRASH, 2798, _FN, _C + "13", "derived", "fresh_next:assembly_refused", 2798),
    (CRASH, 2799, _FN, _C + "12", "derived", "fresh_next:bound_changed", 2799),
    (CRASH, 2800, _FN, _C + "12", "derived", "fresh_next:package_refused", 2800),
    (CRASH, 2801, _FN, _C + "12", "derived", "fresh_next:raised", 2801),
    (CRASH, 3436, "CROSSTALK_TERMINAL_SHA256", _C + "3", "derived", "crosstalk", 3436),
    (CRASH, 3895, _XE, _C + "12", "derived", "extra:verify_failed", 3895),
    (CRASH, 3903, _XE, "extra_resume_seal", "gen1", "terminal_sha256", 3891),
    (CRASH, 3911, _XE, _C + "1", "derived", "extra:finish_blocked", 3911),
    (CRASH, 3919, _XE, _C + "11", "derived", "extra:finish_failed", 3919),
    (CRASH, 3971, _XN, "extra_next_83", "gen1", "terminal_sha256", 3959),
    (CRASH, 3977, _XN, _C + "12", "derived", "extra_next:84", 3977),
    (CRASH, 3983, _XN, _C + "12", "derived", "extra_next:85", 3983),
    (CRASH, 3998, _XN, "extra_next_87", "gen1", "terminal_sha256", 3986),
    (CRASH, 4004, _XN, _C + "14", "derived", "extra_next:88", 4004),
    (CRASH, 4010, _XN, _C + "14", "derived", "extra_next:89", 4010),
    (CRASH, 4016, _XN, _C + "14", "derived", "extra_next:90", 4016),
    (CRASH, 4022, _XN, _C + "14", "derived", "extra_next:91", 4022),
    (CRASH, 4028, _XN, _C + "15", "derived", "extra_next:92", 4028),
    (CRASH, 4034, _XN, _C + "15", "derived", "extra_next:93", 4034),
    (CRASH, 4040, _XN, _C + "16", "derived", "extra_next:94", 4040),
    (CRASH, 4046, _XN, _C + "16", "derived", "extra_next:95", 4046),
    (CRASH, 4052, _XN, "extra_next_96", "gen1", "terminal_sha256", 4040),
    (CRASH, 4058, _XN, "extra_next_97", "gen1", "terminal_sha256", 4046),
    (CRASH, 4064, _XN, "extra_next_98", "gen1", "terminal_sha256", 4052),
    (CRASH, 4070, _XN, "extra_next_99", "gen1", "terminal_sha256", 4058),
    (CRASH, 4076, _XN, "extra_next_100", "gen1", "terminal_sha256", 4064),
    (CRASH, 4082, _XN, _C + "1", "derived", "extra_next:101", 4082),
    (CRASH, 4088, _XN, _C + "1", "derived", "extra_next:102", 4088),
    (CRASH, 4094, _XN, _C + "11", "derived", "extra_next:103", 4094),
    (CRASH, 4100, _XN, _C + "11", "derived", "extra_next:104", 4100),
    (DUPLICATE, 179, _DUP_TEST, "duplicate_sealed", "gen1", "terminal_sha256", 179),
    (ENTRY, 66, "TERMINAL_SHA256", "clean_run", "gen1", "terminal_sha256", 66),
    (ENTRY, 67, "TERMINAL_LENGTH", "clean_run", "gen1", "terminal_length", 67),
    (LEDGER, 496, _LEDGER_TEST, "clean_run", "gen1", "terminal_sha256", 496),
    (REPLAY, 61, "TERMINAL_LENGTH", "clean_run", "gen1", "terminal_length", 61),
    (REPLAY, 62, "TERMINAL_SHA256", "clean_run", "gen1", "terminal_sha256", 62),
    (RESUME, 82, "TERMINAL_SHA256", "resume_finish", "gen1", "terminal_sha256", 82),
    (SEAL, 58, "FIXTURE_ONLY_TERMINAL_SHA256", "clean_run", "gen1", "terminal_sha256", 58),
    (
        TERMINAL_TESTS, 84, "SEALED_RECORD_SHA256", "p67_sealed_record_1", "derived",
        "terminal_sha256", 84,
    ),
)
_MOVED_LINE_69: Final[str] = r"MOVED (\S+) ([0-9]+) (\S+) (\S+)"
_KIND_LINE_69: Final[str] = r"  kind (\S+) key (\S+) base-line ([0-9]+)"
_WHOLE_LINE_69: Final[str] = (
    r"^WHOLE (\S+) before ([0-9]+) ([0-9a-f]{64}) after ([0-9]+) ([0-9a-f]{64})$"
)


def _prereg_moved_69(text: str) -> tuple[list[tuple], list[tuple], list[tuple]]:
    """69-PREREG.md § Moved sites read: one (path, line, constant, producer, kind, key, base-line,
    old, new) per MOVED entry, the WHOLE lines and the MOVED_FILE (path, sites, whole) lines."""
    block = text.split("\n## Moved sites\n", 1)[1].split("\n## ", 1)[0]
    lines = block.split("\n")
    moved = []
    for index, line in enumerate(lines):
        head = re.fullmatch(_MOVED_LINE_69, line)
        if head is None:
            continue
        kind = re.fullmatch(_KIND_LINE_69, lines[index + 1])
        old, new = lines[index + 2], lines[index + 3]
        assert kind is not None and old.startswith("  old ") and new.startswith("  new "), line
        path, at, constant, producer = head.groups()
        facts = (kind[1], kind[2], int(kind[3]), old[len("  old ") :], new[len("  new ") :])
        moved.append((path, int(at), constant, producer, *facts))
    whole = re.findall(_WHOLE_LINE_69, block, re.MULTILINE)
    files = re.findall(r"^MOVED_FILE (\S+) sites ([0-9]+) whole (\S+)$", block, re.MULTILINE)
    return moved, whole, files


def _pre_69(fresh: dict) -> dict:
    """The tree before the Phase 69 step: the chain through the frozen Phase 67 step."""
    pre, problems = frozen_67_step(_pre_67(fresh))
    assert problems == []
    return pre


def _afters_69(fresh: dict, pre: dict, table: dict) -> dict[str, tuple[int, str]]:
    """{id: (length, sha256)} of each question of `table` applied over `pre` (in memory)."""
    afters = {}
    for qid, question in table.items():
        data = question_bytes_69(question, pre[question["path"]], fresh)
        afters[qid] = (len(data), _sha(data))
    return afters


def _answered_record_69(labels: dict[str, str]) -> str:
    sections = []
    for qid, label in labels.items():
        selected = SELECTED + (NOT_RULED if label == NOT_RULED else f'"{label}"')
        sections.append(
            f"## {qid} -- {PATH_OF_69[qid]}\n\n"
            f"**Asked:** 2026-12-02, by the orchestrator's own AskUserQuestion, batch 1.\n\n"
            f'**Question as asked (verbatim):** "question {qid}"\n\n'
            f"{selected}\n\n**Free-text notes (verbatim):** none\n"
        )
    return "# record\n\n" + "\n".join(sections)


def _packet_69(afters: dict[str, tuple[int, str]]) -> bytes:
    """An in-memory packet stand-in: one section per id with its `- After:` line."""
    sections = [
        f"## {qid} -- {PATH_OF_69[qid]}\n\n- Before: stand-in.\n"
        f"- After: {length} B, sha256 `{sha}`.\n"
        for qid, (length, sha) in sorted(afters.items())
    ]
    return ("# Phase 69 packet stand-in\n\n" + "\n".join(sections)).encode("utf-8")


def _ruled_record_69(packet: bytes, shown: dict[str, tuple[int, str]]) -> str:
    """An in-memory record that cites `packet` and accepts each id of `shown`, its question
    showing that id's (length, sha256)."""
    sections = [
        f"## {qid} -- {PATH_OF_69[qid]}\n\n"
        f'**Question as asked (verbatim):** "{qid} -> {length} B sha256 {sha[:8]}; accept?"\n\n'
        f'{SELECTED}"Accept (Recommended)"\n'
        for qid, (length, sha) in sorted(shown.items())
    ]
    return f"# record\n\nPacket sha256 `{_sha(packet)}`.\n\n" + "\n".join(sections)


def _ruled_refusal_69(record: str, packet: bytes | None) -> str:
    try:
        ruled_after_69(record, packet)
    except RecordError as exc:
        return str(exc)
    return "no refusal"


def test_the_phase_69_sites_are_the_preregistered_moved_set(fresh: dict) -> None:
    """P69-A1 (DOUT-01): OUTPUTS_69 re-keyed at START_COMMIT_69 is exactly 69-PREREG.md § Moved
    sites (record sha256 pinned): each site's line, constant, producer, key, old line and fresh new
    line; every other generation-1 or generation-2 site is unmoved by the fresh regeneration; the
    whole output and the moved files are the record's; every producer already exists."""
    raw = _blob("HEAD", PREREG_69)
    assert raw is not None and _sha(raw) == _PREREG_69_SHA256
    moved, whole, files = _prereg_moved_69(raw.decode("utf-8"))
    assert [entry_[:7] for entry_ in moved] == list(_MOVED_SITES_69)
    sites = sites_69()
    assert len(moved) == len(OUTPUTS_69) == len(sites) == 59
    by_site = {(site["path"], site["line"]): site for site in sites}
    assert len(by_site) == 59
    for path, line, constant, producer, kind, key, base_line, old, new in moved:
        site = by_site[(path, line)]
        facts = (site["constant"], site["producer"], site["kind"], site["key"], site["base_line"])
        assert facts == (constant, producer, kind, key, base_line), (path, line)
        assert site["producer"] in PRODUCERS, (path, line)
        assert site["id"] == ID_OF_69[path], (path, line)
        start = start_bytes_69(path)
        assert start is not None
        assert start.decode("utf-8").split("\n")[line - 1] == site["old"], (path, line)
        assert site["old"].strip() == old, (path, line)
        assert _new_69(fresh, site).strip() == new, (path, line)
    others = [site for site in rekeyed_sites_69() if not site["phase_69"]]
    assert len(others) == len(OUTPUTS_67) - 59 == 42
    assert [(s["path"], s["line"]) for s in others if _new_69(fresh, s) != s["old"]] == []
    [(path, before_length, before_sha, after_length, after_sha)] = whole
    assert path == TERMINAL_GOLDEN == PATH_OF_69["Y01"]
    table = phase_69_table(fresh)
    assert table["questions"]["Y01"]["whole"] == {
        "new_length": int(after_length),
        "new_sha256": after_sha,
        "old_length": int(before_length),
        "old_sha256": before_sha,
    }
    counts = {path: int(count) for path, count, _whole in files}
    questioned = sorted(question["path"] for question in table["questions"].values())
    assert sorted(counts) == sorted(PATHS_69) == questioned
    assert sorted(table["questions"]) == sorted(QUESTION_KINDS_69)
    for qid, question in table["questions"].items():
        assert len(question["edits"]) == counts[question["path"]], qid


def test_emit69_writes_only_the_phase_69_table(
    fresh: dict,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """DOUT-01: `--emit69` writes EDITS_TABLE_69 and nothing else, the emit of a regeneration with
    no drift; two differing emits write nothing; a work directory inside the repository, or a
    second mode, is refused before any regeneration. The repository is never written: its root is
    a temporary directory for the write legs."""
    module = sys.modules[__name__]
    real = REPO_ROOT / EDITS_TABLE_69
    real_before = real.read_bytes() if real.is_file() else None

    def refusing(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("regenerate ran")

    monkeypatch.setattr(module, "regenerate", refusing)
    inside = REPO_ROOT / "69-05-refusal-probe"
    assert not inside.exists()
    assert main(["--work", str(inside), "--emit69"]) == 2
    assert main(["--work", str(inside), "--apply69", "Y01"]) == 2
    assert main(["--work", str(tmp_path / "work"), "--emit69", "--emit67"]) == 2
    assert main(["--work", str(tmp_path / "work"), "--apply69"]) == 2
    assert not inside.exists() and not (tmp_path / "work").exists()
    repo = tmp_path / "repo"
    (repo / PH69).mkdir(parents=True)
    monkeypatch.setattr(module, "REPO_ROOT", repo)
    changed = copy.deepcopy(fresh)
    origins = {tuple(site["origin"]) for site in sites_69() if site["origin"] is not None}
    site = next(s for s in changed["sites"] if (s["path"], s["line"]) in origins)
    site["new"] = site["new"] + " "
    monkeypatch.setattr(module, "_two_regenerations", lambda _work: ([fresh, changed], []))
    capsys.readouterr()
    assert main(["--work", str(tmp_path / "work"), "--emit69"]) == 1
    assert "refused: two Phase 69 emits differ" in capsys.readouterr().err
    assert [p for p in repo.rglob("*") if p.is_file()] == []
    monkeypatch.setattr(module, "_two_regenerations", lambda _work: ([fresh, fresh], []))
    assert main(["--work", str(tmp_path / "work"), "--emit69"]) == 0
    written = sorted(p.relative_to(repo).as_posix() for p in repo.rglob("*") if p.is_file())
    assert written == [EDITS_TABLE_69]
    data = (repo / EDITS_TABLE_69).read_bytes()
    assert data == emit_69_bytes(fresh)
    table = edits_table_69(data)
    assert sorted(table) == sorted(QUESTION_KINDS_69)
    assert table_drift_69(table, fresh) == []
    assert (real.read_bytes() if real.is_file() else None) == real_before


def test_apply69_writes_only_admitted_ids(
    fresh: dict,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """DOUT-01: the plan writes exactly the admitted ids' paths, each at its ruled after-bytes,
    and refuses an id not admitted, drift, a planted tree and a halting record; the Phase 69 step
    applies exactly the admitted ids; `--apply69` hands the writer only admitted paths (the writer
    and the regeneration are in-memory stand-ins)."""
    module = sys.modules[__name__]
    pre = _pre_69(fresh)
    raw = emit_69_bytes(fresh)
    table = edits_table_69(raw)
    ids = sorted(table)
    assert ids == sorted(QUESTION_KINDS_69)
    ruled = _afters_69(fresh, pre, table)
    tree = dict(pre)
    for qid in ids:
        path = table[qid]["path"]
        planned = apply_plan_69([qid], set(ids), table, fresh, tree, pre, halts=[], ruled=ruled)
        assert sorted(planned) == [path], qid
        assert planned[path] != pre[path]
        assert (len(planned[path]), _sha(planned[path])) == ruled[qid]
        applied = {**tree, **planned}
        again = apply_plan_69([qid], set(ids), table, fresh, applied, pre, halts=[], ruled=ruled)
        assert again == planned
    first = ids[0]
    drifted = copy.deepcopy(table)
    question = next(q for q in drifted.values() if q["edits"])
    question["edits"][0]["new"] = question["edits"][0]["new"] + " "
    planted = {**tree, table[first]["path"]: b"# planted\n"}
    cases = (
        ([first], set(ids) - {first}, table, tree, [], "is not admitted"),
        ([first], set(ids), drifted, tree, [], "drift"),
        ([first], set(ids), table, planted, [], "neither its bytes before"),
        ([first], set(ids), table, tree, ["Stop"], "the committed Phase 69 record halts: Stop"),
    )
    for chosen, admitted, used, held, halts, reason in cases:
        with pytest.raises(ApplyRefused, match=reason):
            apply_plan_69(chosen, admitted, used, fresh, held, pre, halts=halts, ruled=ruled)
    edited = next(qid for qid in ids if table[qid]["edits"])
    record = _answered_record_69({**{qid: "Keep old" for qid in ids}, edited: "Accept"})
    stepped, problems = phase_69_step(pre, fresh, record, raw, ruled=ruled)
    assert problems == []
    assert [p for p in pre if stepped[p] != pre[p]] == [table[edited]["path"]]

    def refusing(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("regenerate ran")

    work = tmp_path / "work"
    monkeypatch.setattr(module, "_inside_repository", lambda _value: False)
    monkeypatch.setattr(module, "regenerate", refusing)
    monkeypatch.setattr(module, "committed_69", lambda: (None, None))
    capsys.readouterr()
    assert main(["--work", str(work), "--apply69", "Y01"]) == 3
    assert "refused: no committed Phase 69 record and edits table" in capsys.readouterr().err
    stopped = _answered_record_69({"Y01": "Stop"})
    monkeypatch.setattr(module, "committed_69", lambda: (stopped, raw))
    assert main(["--work", str(work), "--apply69", "Y01"]) == 3
    assert "refused: the committed Phase 69 record halts: Stop" in capsys.readouterr().err
    written: dict[str, bytes] = {}
    accepted = _answered_record_69({"Y01": "Accept", "Y03": "Accept"})
    monkeypatch.setattr(module, "committed_69", lambda: (accepted, raw))
    monkeypatch.setattr(module, "committed_ruled_69", lambda: ruled)
    monkeypatch.setattr(module, "regenerate", lambda _work, _patch: fresh)
    monkeypatch.setattr(module, "write_planned", written.update)
    assert main(["--work", str(work), "--apply69", "Y02"]) == 3
    assert "refused: Y02 is not admitted by the committed Phase 69 record" in (
        capsys.readouterr().err
    )
    assert written == {}
    assert main(["--work", str(work), "--apply69", "Y01", "Y03"]) == 0
    assert sorted(written) == sorted([PATH_OF_69["Y01"], PATH_OF_69["Y03"]])
    for qid in ("Y01", "Y03"):
        data = written[PATH_OF_69[qid]]
        assert (len(data), _sha(data)) == ruled[qid], qid


def _start_commit_refusal_69(
    fresh: dict, pre: dict, planted: dict, table: dict, raw: bytes, ruled: dict
) -> None:
    expected = f"{TERMINAL_GOLDEN}: before Y01 it is not its START_COMMIT_69 bytes"
    refusal = _apply_refusal_67(
        lambda: apply_plan_69(
            ["Y01"], {"Y01"}, table, fresh, dict(planted), planted, halts=[], ruled=ruled
        )
    )
    assert refusal == expected
    record = _answered_record_69({"Y01": "Accept"})
    assert phase_69_step(planted, fresh, record, raw, ruled=ruled)[1] == [expected]
    planned = apply_plan_69(["Y01"], {"Y01"}, table, fresh, dict(pre), pre, halts=[], ruled=ruled)
    assert sorted(planned) == [TERMINAL_GOLDEN]


def test_apply69_refuses_before_start_commit_69(
    fresh: dict,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """DOUT-01: `--apply69` refuses, before reading any record or regenerating, unless HEAD
    descends from START_COMMIT_69; the plan and the step refuse a path whose bytes before it are
    not its START_COMMIT_69 bytes. In-memory disarm legs show both checks are load-bearing."""
    module = sys.modules[__name__]
    assert descends_from(START_COMMIT_69) is True
    assert descends_from("0" * 40) is False

    def refusing(*_arguments: object, **_keywords: object) -> dict:
        raise AssertionError("ran past the ancestry check")

    monkeypatch.setattr(module, "_inside_repository", lambda _value: False)
    monkeypatch.setattr(module, "regenerate", refusing)
    monkeypatch.setattr(module, "committed_69", refusing)
    argv = ["--work", str(tmp_path / "work"), "--apply69", "Y01"]
    capsys.readouterr()
    with monkeypatch.context() as older:
        older.setattr(module, "descends_from", lambda _commit: False)
        assert main(argv) == 3
    reason = f"refused: HEAD does not descend from START_COMMIT_69 {START_COMMIT_69}"
    assert reason in capsys.readouterr().err
    with pytest.raises(AssertionError, match="ran past the ancestry check"):
        main(argv)
    pre = _pre_69(fresh)
    raw = emit_69_bytes(fresh)
    table = edits_table_69(raw)
    ruled = _afters_69(fresh, pre, table)
    planted = {**pre, TERMINAL_GOLDEN: pre[TERMINAL_GOLDEN] + b"\n"}
    _start_commit_refusal_69(fresh, pre, planted, table, raw, ruled)
    with monkeypatch.context() as disarm:
        disarm.setattr(module, "_start_problem_69", lambda *_a: None)
        with pytest.raises(AssertionError):
            _start_commit_refusal_69(fresh, pre, planted, table, raw, ruled)


# CR69-IN-06: (question id, kind, malformation) over the committed Phase 69 table; each drops one
# field the parser reads, or makes an edit a list.
_MALFORMED_69: Final[tuple[tuple[str, str, str], ...]] = (
    ("Y02", "edits", "new"),
    ("Y02", "edits", "line"),
    ("Y01", "whole", "new_sha256"),
    ("Y10", "overlay", "new"),
    ("Y02", "edits", "list"),
)


@pytest.mark.parametrize(("qid", "where", "change"), _MALFORMED_69)
def test_edits_table_69_reports_a_malformed_entry_as_table_error(
    qid: str, where: str, change: str
) -> None:
    """CR69-IN-06: a malformed edit, overlay or whole entry of the Phase 69 table is a TableError
    naming its question, never a KeyError or TypeError; the committed table still parses."""
    raw = _blob("HEAD", EDITS_TABLE_69)
    assert raw is not None
    document = json.loads(raw.decode("utf-8"))
    assert edits_table_69(json.dumps(document).encode("utf-8")) == edits_table_69(raw)
    question = document["questions"][qid]
    if where == "whole":
        del question["whole"][change]
    elif change == "list":
        question[where][0] = list(question[where][0].values())
    else:
        del question[where][0][change]
    with pytest.raises(TableError, match=qid):
        edits_table_69(json.dumps(document).encode("utf-8"))


# CR71-IN-04 (R72-02): (question id, shape) over the committed Phase 69 table; the question itself
# made a list, or its `edits`/`overlay` container made a non-list.
_MALFORMED_QUESTIONS_69: Final[tuple[tuple[str, str], ...]] = (
    ("Y02", "question"),
    ("Y02", "edits"),
    ("Y10", "overlay"),
)


@pytest.mark.parametrize(("qid", "shape"), _MALFORMED_QUESTIONS_69)
def test_edits_table_69_reports_a_malformed_question_or_container_as_table_error(
    qid: str, shape: str
) -> None:
    """CR71-IN-04 (R72-02): a question that is not an object, or an edits/overlay container that
    is not a list, is a TableError naming its question, never an AttributeError or TypeError;
    the committed table still parses to the same value."""
    raw = _blob("HEAD", EDITS_TABLE_69)
    assert raw is not None
    document = json.loads(raw.decode("utf-8"))
    assert edits_table_69(json.dumps(document).encode("utf-8")) == edits_table_69(raw)
    if shape == "question":
        document["questions"][qid] = []
    else:
        assert type(document["questions"][qid][shape]) is list, (qid, shape)
        document["questions"][qid][shape] = 5
    with pytest.raises(TableError, match=qid):
        edits_table_69(json.dumps(document).encode("utf-8"))


def test_the_phase_69_record_halts_on_stop_keep_old_and_malformed_headings(
    fresh: dict, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DOUT-01, answered forms built in memory (never written): Accept admits, Keep old does not
    and halts only once the tree has changed its path, Stop and Not ruled halt, a malformed
    heading halts and is refused; with no record (table or not) the tree gate is clean over the
    frozen Phase 67 tree (START_COMMIT_69 bytes, R69-06), and a halting record fails it."""
    module = sys.modules[__name__]
    ids = list(QUESTION_KINDS_69)
    labels = {qid: "Accept (Recommended)" for qid in ids}
    accepted = _answered_record_69(labels)
    assert admitted_ids_69(accepted) == set(ids)
    assert halt_reasons_69(accepted) == []
    assert halt_reasons_69(accepted.replace("\n", "\r\n")) == []
    crash = ID_OF_69[CRASH]
    original = _tree_bytes

    def changed(path: str) -> bytes | None:
        return b"# changed\n" if path == CRASH else original(path)

    keep = f"Keep old: {crash} {CRASH} is not its START_COMMIT_69 bytes in the tree"
    for label in ("Keep old", "Keep old (Recommended)"):
        kept = _answered_record_69({**labels, crash: label})
        assert admitted_ids_69(kept) == set(ids) - {crash}
        assert halt_reasons_69(kept, tree=start_bytes_69) == []
        assert halt_reasons_69(kept, tree=changed) == [keep]
    stopped = _answered_record_69({**labels, "Y02": "Stop"})
    assert admitted_ids_69(stopped) == set(ids) - {"Y02"}
    assert halt_reasons_69(stopped, tree=start_bytes_69) == ["Stop"]
    unruled = _answered_record_69({**labels, "Y04": NOT_RULED})
    assert admitted_ids_69(unruled) == set(ids) - {"Y04"}
    assert halt_reasons_69(unruled, tree=start_bytes_69) == [NOT_RULED]
    heading = f"## {crash} -- {CRASH}"
    malformed_records = []
    for malformed in (f"## {crash} - {CRASH}", f"## X07 -- {CRASH}", f"## {crash} -- {CRASH} x"):
        planted = accepted.replace(heading, malformed)
        assert planted != accepted
        malformed_records.append((planted, malformed))
        reason = f"malformed section heading {malformed!r}"
        assert halt_reasons_69(planted, tree=start_bytes_69) == [reason]
        with pytest.raises(RecordError, match="malformed section heading"):
            admitted_ids_69(planted)
    refusals = (
        (accepted.replace(heading, f"## Y99 -- {CRASH}"), "not a Phase 69 question id"),
        (accepted.replace(heading, f"## {crash} -- {LEDGER}"), "the heading names"),
        (_answered_record_69({**labels, "Y08": "Rewrite"}), "label set"),
        (accepted + "\n" + accepted.split("\n\n", 1)[1], "second section"),
    )
    for text, reason in refusals:
        with pytest.raises(RecordError, match=reason):
            admitted_ids_69(text)
    with pytest.raises(RecordError, match="malformed section heading"):
        admitted_ids_67(accepted)
    raw = emit_69_bytes(fresh)
    for pair in ((None, None), (None, raw)):
        with monkeypatch.context() as absent:
            absent.setattr(module, "committed_69", lambda pair=pair: pair)
            absent.setattr(module, "_tree_bytes", start_bytes_69)
            assert admitted_tree_problems(fresh, ADMISSION_CHAIN) == []
    prefix = "the committed Phase 69 record halts: "
    planted, malformed = malformed_records[0]
    halting = (
        (stopped, prefix + "Stop"),
        (planted, prefix + f"malformed section heading {malformed!r}"),
    )
    for text, reason in halting:
        with monkeypatch.context() as committed:
            committed.setattr(module, "committed_69", lambda text=text: (text, raw))
            assert reason in admitted_tree_problems(fresh, ADMISSION_CHAIN)
    kept = _answered_record_69({**labels, crash: "Keep old"})
    with monkeypatch.context() as committed:
        committed.setattr(module, "committed_69", lambda: (kept, raw))
        committed.setattr(module, "_tree_bytes", start_bytes_69)
        problems = admitted_tree_problems(fresh, ADMISSION_CHAIN)
        assert not [problem for problem in problems if problem.startswith(prefix)]
        committed.setattr(module, "_tree_bytes", changed)
        assert prefix + keep in admitted_tree_problems(fresh, ADMISSION_CHAIN)


def test_the_phase_69_step_is_load_bearing(fresh: dict, monkeypatch: pytest.MonkeyPatch) -> None:
    """DOUT-01 disarm legs, in memory: with every id accepted the step moves exactly the moved
    files to their ruled afters, and with the step disarmed (no record) that applied tree fails
    the gate at exactly those paths; an admitted id whose packet after differs is refused by name
    by the step and the plan, and is accepted only with the after-binding disarmed; a question
    that does not show its packet's after is refused, and accepted only with that check
    disarmed."""
    module = sys.modules[__name__]
    pre = _pre_69(fresh)
    raw = emit_69_bytes(fresh)
    table = edits_table_69(raw)
    afters = _afters_69(fresh, pre, table)
    packet = _packet_69(afters)
    record = _ruled_record_69(packet, afters)
    ruled = ruled_after_69(record, packet)
    assert ruled == afters
    assert admitted_ids_69(record) == set(table) == set(QUESTION_KINDS_69)
    stepped, problems = phase_69_step(pre, fresh, record, raw, ruled=ruled)
    assert problems == []
    assert sorted(path for path in pre if stepped[path] != pre[path]) == sorted(PATHS_69)
    unstepped, problems = phase_69_step(pre, fresh, None, None)
    assert (unstepped, problems) == (pre, [])
    named = [problem.split(":")[0] for problem in output_problems(stepped, unstepped)]
    assert named == sorted(PATHS_69)
    assert output_problems(stepped, phase_69_step(pre, fresh, record, raw, ruled=ruled)[0]) == []
    qid = ID_OF_69[REPLAY]
    length, sha = afters[qid]
    digit = "0" if sha[0] != "0" else "1"
    shown = {**afters, qid: (length, digit + sha[1:])}
    packet2 = _packet_69(shown)
    record2 = _ruled_record_69(packet2, shown)
    ruled2 = ruled_after_69(record2, packet2)
    expected = (
        f"{qid}: the after-bytes {_describe(stepped[REPLAY])} are not the {length} B sha256"
        f" {digit + sha[1:16]} its ruling was shown"
    )
    stepped2, problems = phase_69_step(pre, fresh, record2, raw, ruled=ruled2)
    assert problems == [expected]
    assert [path for path in pre if stepped2[path] != stepped[path]] == [REPLAY]
    assert stepped2[REPLAY] == pre[REPLAY]
    refusal = _apply_refusal_67(
        lambda: apply_plan_69([qid], {qid}, table, fresh, dict(pre), pre, halts=[], ruled=ruled2)
    )
    assert refusal == expected
    mismatched = _ruled_record_69(packet2, afters)
    shows = f"{qid}: the ruled question does not show the packet's after-bytes"
    assert _ruled_refusal_69(mismatched, packet2) == shows
    assert _ruled_refusal_69(record, None) == "the Phase 69 packet is not committed"
    cite = "the Phase 69 rulings record does not cite the sha256 of its packet"
    assert _ruled_refusal_69(record, packet2) == cite
    with monkeypatch.context() as disarm:
        disarm.setattr(module, "ruled_after_problem_69", lambda *_a: None)
        assert phase_69_step(pre, fresh, record2, raw, ruled=ruled2) == (stepped, [])
    with monkeypatch.context() as disarm:
        disarm.setattr(module, "_question_shows_69", lambda *_a: True)
        assert ruled_after_69(mismatched, packet2) == shown
    assert phase_69_step(pre, fresh, record2, raw, ruled=ruled2)[1] == [expected]
    assert _ruled_refusal_69(mismatched, packet2) == shows


# The module-level functions of the Phase 69 step besides those whose name holds `69`.
_PHASE_69_HELPERS: Final[frozenset[str]] = frozenset(
    {"_path_67", "_constant_67", "_ruled_lines_67", "descends_from", "write_planned", "main"}
)


def test_no_phase_69_value_is_read_from_a_site_constant(fresh: dict) -> None:
    """R67-06 carried (D64-02): no Phase 69 function reads a site's owning constant (AST, the
    generation-1 check extended to OUTPUTS_69); every OUTPUTS_69 owning constant is in the scope
    and a planted read of each is reported; every edit of the Phase 69 table is its producer's
    regenerated line. Disarm leg (in memory): the generation-1 scope misses the
    generation-2 constants."""
    module = sys.modules[__name__]
    source = Path(__file__).read_bytes().decode("utf-8")
    sources = {
        node.name: ast.get_source_segment(source, node)
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef)
        and not node.name.startswith("test_")
        and ("69" in node.name or node.name in _PHASE_69_HELPERS)
    }
    assert {
        "rekeyed_sites_69", "sites_69", "phase_69_table", "emit_69_bytes", "phase_69_step",
        "apply_plan_69", "_main_emit69", "_main_apply69", "_new_69",
    } <= set(sources)
    assert {name: site_constant_reads(text) for name, text in sources.items()} == {
        name: [] for name in sources
    }
    constants = sorted({_constant_67(site) for site in OUTPUTS_69})
    assert set(constants) <= SITE_CONSTANTS
    for name in constants:
        planted = f"def phase_69_planted(fresh):\n    return crash_tests.{name}\n"
        assert site_constant_reads(planted) == [f"Attribute {name} at line 2"], name
    table = phase_69_table(fresh)
    produced = {(site["path"], site["line"]): _new_69(fresh, site) for site in sites_69()}
    edits = [(q["path"], e) for q in table["questions"].values() for e in q["edits"]]
    assert len(edits) == 59
    for path, edit in edits:
        assert edit["new"] == produced[(path, edit["line"])], (path, edit["line"])
    generation_1 = frozenset(site.constant for site in OUTPUTS)
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(module, "SITE_CONSTANTS", generation_1)
        unseen = [name for name in constants if not site_constant_reads(f"crash_tests.{name}\n")]
    finally:
        disarm.undo()
    assert unseen == sorted(set(constants) - generation_1) != []


# 69-14 (R69-05): the after of the terminal tests question (its one harness site plus the three
# R69-03 overlay lines over START_COMMIT_69), as pre-registered in 69-14-PLAN.md (Y10).
_TERMINAL_AFTER_69: Final[tuple[int, str]] = (
    38483,
    "b790e55dbd44d0f452bbcc2219dfeb340374c5a8128abbc47de4fd15bcfe467b",
)
_HAND_LINE_69: Final[str] = r"HAND (\S+):([0-9]+) (?:\S+ )?`(.*)` -> `(.*)` \(R69-03\)"


def test_the_hand_overlay_69_is_the_three_r69_03_lines(
    fresh: dict,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """R69-03, R69-05 (69-14): HAND_OVERLAY_69 is exactly 69-PREREG.md's three HAND lines (record
    sha256 pinned), one key, each old line its START_COMMIT_69 line; only the terminal tests
    question carries an overlay; its after is the pre-registered one, which differs from
    START_COMMIT_69 at exactly lines 84, 86, 427 and 428; the plan for its id and `--apply69`
    (the writer and the regeneration in-memory stand-ins) write exactly that path at that after."""
    module = sys.modules[__name__]
    prereg = _blob("HEAD", PREREG_69)
    assert prereg is not None and _sha(prereg) == _PREREG_69_SHA256
    found = [re.fullmatch(_HAND_LINE_69, line) for line in prereg.decode("utf-8").split("\n")]
    parsed = [(m[1], int(m[2]), m[3], m[4]) for m in found if m is not None]
    assert sorted(HAND_OVERLAY_69) == [TERMINAL_TESTS]
    overlay = HAND_OVERLAY_69[TERMINAL_TESTS]
    assert len(parsed) == len(overlay) == 3
    assert parsed == [(TERMINAL_TESTS, e["line"], e["old"], e["new"]) for e in overlay]
    start = start_bytes_69(TERMINAL_TESTS)
    assert start is not None
    start_lines = start.decode("utf-8").split("\n")
    for entry_ in overlay:
        assert "R69-03" in entry_["rulings"] and "R69-05" in entry_["rulings"], entry_
        assert start_lines[entry_["line"] - 1] == entry_["old"], entry_
    document = phase_69_table(fresh)
    carriers = [q["path"] for q in document["questions"].values() if "overlay" in q]
    assert carriers == [TERMINAL_TESTS]
    raw = emit_69_bytes(fresh)
    table = edits_table_69(raw)
    tid = ID_OF_69[TERMINAL_TESTS]
    after = question_bytes_69(table[tid], start, fresh)
    assert (len(after), _sha(after)) == _TERMINAL_AFTER_69
    after_lines = after.decode("utf-8").split("\n")
    assert len(after_lines) == len(start_lines)
    differ = [n for n, (a, b) in enumerate(zip(after_lines, start_lines), 1) if a != b]
    assert differ == [84, 86, 427, 428]
    pre = _pre_69(fresh)
    ruled = _afters_69(fresh, pre, table)
    assert ruled[tid] == _TERMINAL_AFTER_69
    planned = apply_plan_69([tid], {tid}, table, fresh, dict(pre), pre, halts=[], ruled=ruled)
    assert sorted(planned) == [TERMINAL_TESTS]
    assert (len(planned[TERMINAL_TESTS]), _sha(planned[TERMINAL_TESTS])) == _TERMINAL_AFTER_69
    written: dict[str, bytes] = {}
    accepted = _answered_record_69({tid: "Accept"})
    monkeypatch.setattr(module, "_inside_repository", lambda _value: False)
    monkeypatch.setattr(module, "committed_69", lambda: (accepted, raw))
    monkeypatch.setattr(module, "committed_ruled_69", lambda: ruled)
    monkeypatch.setattr(module, "regenerate", lambda _work, _patch: fresh)
    monkeypatch.setattr(module, "write_planned", written.update)
    capsys.readouterr()
    assert main(["--work", str(tmp_path / "work"), "--apply69", tid]) == 0
    assert sorted(written) == [TERMINAL_TESTS]
    data = written[TERMINAL_TESTS]
    assert (len(data), _sha(data)) == _TERMINAL_AFTER_69


def test_the_hand_overlay_69_is_load_bearing(fresh: dict, monkeypatch: pytest.MonkeyPatch) -> None:
    """R69-05 disarm legs, in memory: with the overlay the Phase 69 step is clean; with
    HAND_OVERLAY_69 emptied the recorded table drifts at the terminal tests question and the step
    refuses it, and an overlay-less table and emit with the with-overlay ruled after is refused
    by name by the step and the plan; one overlay line changed is refused by name the same way;
    restored, drift is [] and the step is clean."""
    module = sys.modules[__name__]
    tid = ID_OF_69[TERMINAL_TESTS]
    pre = _pre_69(fresh)
    raw = emit_69_bytes(fresh)
    table = edits_table_69(raw)
    afters = _afters_69(fresh, pre, table)
    packet = _packet_69(afters)
    record = _ruled_record_69(packet, afters)
    ruled = ruled_after_69(record, packet)
    assert ruled[tid] == _TERMINAL_AFTER_69
    assert phase_69_step(pre, fresh, record, raw, ruled=ruled)[1] == []
    drifted = f"{tid}: the recorded edits differ from a fresh regeneration"
    length, sha = _TERMINAL_AFTER_69
    overlay = HAND_OVERLAY_69[TERMINAL_TESTS]
    changed = (*overlay[:2], {**overlay[2], "new": overlay[2]["new"].replace("== 48", "== 49")})
    assert changed[2] != overlay[2]
    for value, shown in (({}, (38482, "2ca98296fdbde6e7")), ({TERMINAL_TESTS: changed}, None)):
        with monkeypatch.context() as disarm:
            disarm.setattr(module, "HAND_OVERLAY_69", value)
            assert table_drift_69(table, fresh) == [drifted]
            assert phase_69_step(pre, fresh, record, raw, ruled=ruled)[1] == [drifted]
            other_raw = emit_69_bytes(fresh)
            other = edits_table_69(other_raw)
            other_after = question_bytes_69(other[tid], pre[TERMINAL_TESTS], fresh)
            assert other_after != pre[TERMINAL_TESTS]
            if shown is not None:
                assert other[tid]["overlay"] == []
                assert (len(other_after), _sha(other_after)[:16]) == shown
            refused = (
                f"{tid}: the after-bytes {_describe(other_after)} are not the {length} B sha256"
                f" {sha[:16]} its ruling was shown"
            )
            assert phase_69_step(pre, fresh, record, other_raw, ruled=ruled)[1] == [refused]
            refusal = _apply_refusal_67(
                lambda other=other: apply_plan_69(
                    [tid], {tid}, other, fresh, dict(pre), pre, halts=[], ruled=ruled
                )
            )
            assert refusal == refused
    assert table_drift_69(table, fresh) == []
    assert phase_69_step(pre, fresh, record, raw, ruled=ruled)[1] == []


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
