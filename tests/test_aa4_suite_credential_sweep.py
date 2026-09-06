"""D5-11/D5-12: the repository-wide, shape-tightened credential sweep, its pinned exclusions, and
its mandatory controls.

**Why this exists (D5-11).** `tests/test_aa4_launcher_purity.py::test_no_key_material_in_repository`
sweeps a fixed thirteen-file Phase 1 surface with six bare-prefix string patterns; its own docstring
says it "advances TEST-03 ahead of Phase 5's repository-wide sweep." Read literally against
`tests/fixtures/**` alone, criterion 3 is vacuous: 34 fixture files, zero plausible hits, a green
result proving nothing. This module widens the surface to every tracked-plus-untracked path in the
repository (`git ls-files` union `git ls-files --others --exclude-standard`, read-only) and tightens
the three patterns so they discriminate on the artefact's own payload shape -- a token prefix *plus*
its minimum payload length, a PEM header *with* a matching END line for the same key type -- rather
than on a bare prefix that any prose discussing the prefix would also match.

**CR-03 widening.** The patterns above were measured to structurally miss two real shapes: bare
PKCS#8 (`-----BEGIN PRIVATE KEY-----`, the modern default form emitted by `openssl pkcs8` and most
key-conversion paths -- the committed key-type class required *at least one* character before
`PRIVATE KEY`, which a bare header does not have) and three of the five GitHub token prefixes
(`gho_` OAuth, `ghu_` the App user-to-server token this milestone's own subject matter, and `ghr_`
refresh). `TOKEN_PATTERN` now covers all five prefixes GitHub issues (`ghp_`, `gho_`, `ghu_`,
`ghs_`, `ghr_`) with the `{36,}` payload-length floor unchanged -- the floor, not the prefix, is
what buys discrimination. `PEM_PATTERN` now makes the key-type segment optional
(`(?:[A-Z ]+ )?`) while keeping the `\1` back-reference, so a bare PKCS#8 header matches a bare
PKCS#8 footer, an RSA header still requires an RSA footer, and a header of one type followed by a
footer of a different type still does not match -- the back-reference is what keeps a
header-with-no-real-footer from matching, and
`test_a_mismatched_pem_header_and_footer_do_not_match` asserts this rather than assuming it holds
after the widening.

**WR-G08: the key-type class, the fence, and letter case each get a control that can find the
alphabet's own boundary.** Measured against `_is_offender` with complete matching fences, the
post-CR-03 pattern missed three real shapes: a key type containing a digit (an SSH2-encrypted
key), a GPG-exported secret key whose fence ends in the word `BLOCK` rather than the two-word key
phrase, and a lower-case block -- and `_KEY_TYPE_FRAGMENTS`'s six fragments were every one of them
drawn from inside the class the pattern already accepted, so the parametrized control was
structurally incapable of surfacing any of the three. `PEM_PATTERN`'s captured key-type class now
admits digits (`[A-Z0-9 ]+`), the captured group now admits an optional trailing `" BLOCK"`
fence suffix, and the whole pattern is case-insensitive. Each dimension now has its own real-shaped
temp-path control: `_KEY_TYPE_FRAGMENTS` gains the digit-bearing `"SSH2 ENCRYPTED "` fragment, a
new `_KEY_FENCE_SUFFIXES` axis (`""`, `" BLOCK"`) is crossed with the key-type axis in
`test_the_sweep_reports_every_pem_key_type_written_to_a_temp_path`, and a dedicated lower-case
control writes a fully lower-case block to a temp path and asserts it through `_is_offender`.
Case-insensitivity also widens what the `\1` back-reference can bridge, so
`test_a_mismatched_pem_header_and_footer_do_not_match` gains a mixed-case mismatch arm alongside
its original all-upper-case one.

**WR-07: the sweep's silent skips are now visible, and NUL-delimited paths replace `splitlines()`.**
`_run_git_ls_files` now passes `-z` and splits on NUL rather than `splitlines()`: `git ls-files`
quotes and C-escapes any path containing non-ASCII or special bytes unless `core.quotePath=false`
is set, and a literal newline in a filename breaks `splitlines()` outright, so a quoted or
newline-bearing entry would fail `path.is_file()` and be dropped with no diagnostic -- a credential
file excluded from the sweep by its name alone. Measured this session, the current tree's `-z` and
`splitlines()` parses agree exactly (987 tracked+untracked, 980-entry union), so this is hardening
against a future path, not a fix for a present divergence. `_scan_surface_collecting_skips` is now
the single code path every skip-accounting caller shares: it collects every entry that could not be
read (`path.is_file()` false, or `_read_text_or_none` returned `None`) instead of `continue`-ing
silently, and `test_no_real_credential_or_key_material_in_the_repository` asserts none of those
skips lies under a directory the sweep exists to protect (`src/`, `tests/`, `schemas/`, `scripts/`,
`pilots/`, `.planning/`).

**WR-G09: the decode is round-trippable, and the read accounting is exact rather than
proportional.** `_run_git_ls_files` decoded its child git's raw output with `errors='replace'`,
which substitutes U+FFFD for any byte that is not valid UTF-8; a path whose name contains such a
byte then decodes to a string that names a file that does not exist on disk, fails
`path.is_file()`, and becomes a skip -- a credential file excluded from the sweep by an
undecodable byte in its own *name*, not its content. The decode-and-split step is now the named
helper `_decode_git_z_output`, using `errors="surrogateescape"` instead: an undecodable byte
survives as a lone surrogate code point, so the decoded string round-trips back to the original
bytes via `.encode("utf-8", "surrogateescape")` and still names a path the filesystem can open.
`test_a_non_utf8_path_name_survives_the_decode_and_would_not_under_the_replacing_handler` pins the
difference between the two handlers directly, in memory, on a synthetic byte string, so no unusual
filename needs to exist on disk for the control to be real.

The read accounting is no longer a proportional tolerance either: the old floor required only that
the read count reach nine parts in ten of the surface, which allowed roughly a tenth of this
repository's ~1000-entry surface -- on the order of a hundred paths -- to go unread with no
diagnostic at all, provided none fell under a protected prefix.
`test_no_real_credential_or_key_material_in_the_repository` now asserts the observed skipped-path
set is *exactly* `_PINNED_UNREADABLE_PATHS`, a named, reasoned constant in the same shape as
`_PINNED_EXCLUDED_FILES`: any new, unaccounted-for skip anywhere on the surface is a hard failure,
never a quiet pass. Measured against the live tree, that pinned set holds nine untracked Visual
Studio IDE-cache files under `.vs/` whose *content* -- not their name -- is binary and so fails
`_read_text_or_none`'s UTF-8 decode; the WR-G09 decode fix does not change this set, since these
are content failures, not name-decode failures.

This module's coverage claim is therefore precisely this, not a literal claim that every byte in
the repository is read: the surface is derived from two read-only `git ls-files` invocations, the
output is decoded round-trippably, and every derived entry is either read or named in
`_PINNED_UNREADABLE_PATHS` with a reason.

**D5-12: the exclusion set is a hiding place unless it is guarded.** Five files in this tree carry
the one known synthetic PEM control three prior-phase gates already use as their own non-vacuity
proof (`tests/test_aa4_launcher_purity.py`, `tests/test_aa4_run_orchestration_purity.py`,
`.planning/phases/04-run-orchestration/04-08-SUMMARY.md`, plus this phase's own
`05-PATTERNS.md`/`05-RESEARCH.md`, which quote the control while documenting this very sweep). The
five are pinned by equality against a freshly re-derived offender set, so a sixth requires a
deliberate edit to this file; and every excluded file's every match is asserted equal to the known
control, so a real key later added to one of the five still fails this gate.

**Why the expected control string is assembled from fragments, never quoted whole, in two different
forms.** The five excluded files each embed the control as a *quoted Python string literal* (three
of them) or its *verbatim Markdown quotation* (two of them) -- this sweep reads raw file bytes,
never evaluated Python, so what it actually finds is the source form of that literal: a
two-character backslash-`n` escape sequence between segments, not an actual newline byte.
`_control_as_embedded_in_source` reconstructs exactly that byte sequence from separately-declared
fragments joined at call time, so no single contiguous run of characters in *this* file's own source
ever forms a complete PEM header immediately followed (same key type) by a matching END -- which
would make this file a sixth offender needing its own exclusion, exactly the circularity D5-12
rejected for the other three.
The two real-shaped mandatory controls below use a second, independent construction (an f-string
with an interpolated key-type placeholder) for the same reason: the *source* text reads `-----BEGIN
{key_type}-----`, which the tightened PEM pattern's `[A-Z ]+` class cannot match against literal
`{`/`k`/`e`/`y`/`_`/`t`/`y`/`p`/`e`/`}` characters; only the *rendered* value, held only in memory
or written to a temp file, ever forms the real pattern.

**Why this file imports `subprocess`.** Deriving the scanned surface requires two read-only `git
ls-files` invocations. `tests/test_aa4_suite_offline.py::_SANCTIONED_NETWORK_CAPABLE_IMPORTS`
records this file as a ninth sanctioned exception, alongside the pre-existing `subprocess` grant to
`src/hayes_verify/aa4_git_object_provider.py` and `tests/test_aa4_git_object_provider.py` -- a
derivation-widening in the same shape as that file's own docstring already describes (05-01: three
entries widened to eight; this task widens eight to nine). The child git's environment is rebuilt
from `hayes_verify.aa4_git_object_provider.ALLOWED_GIT_ENV_NAMES` (closing
`GIT_DIR`/`GIT_WORK_TREE`, which silently override `-C`) and `GIT_CONFIG_OVERRIDES` is passed as
`-c` before the verb (closing an injected `core.*` setting from executing a program) -- the same
CR-02/CR-03 hardening `aa4_git_object_provider._run_git` applies, reused here rather than duplicated
as a second literal list. The verb itself is the fixed literal `"ls-files"`, never a caller-supplied
string, so no verb allowlist is needed in this file.
"""

from __future__ import annotations

import os
import re
import subprocess
import tempfile
from pathlib import Path

import pytest
from test_aa4_launcher_purity import REPO_ROOT

from hayes_verify.aa4_git_object_provider import ALLOWED_GIT_ENV_NAMES, GIT_CONFIG_OVERRIDES

# ---- The three shape-tightened patterns (D5-11) -------------------------------------------------

TOKEN_PATTERN: re.Pattern[str] = re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")
FINE_GRAINED_PATTERN: re.Pattern[str] = re.compile(r"github_pat_[A-Za-z0-9_]{40,}")
PEM_PATTERN: re.Pattern[str] = re.compile(
    r"-----BEGIN ((?:[A-Z0-9 ]+ )?PRIVATE KEY(?: BLOCK)?)-----.*?-----END \1-----",
    re.DOTALL | re.IGNORECASE,
)

_GIT_SUBPROCESS_TIMEOUT_SECONDS = 30


def _git_ls_files_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from `ALLOWED_GIT_ENV_NAMES` rather than
    inherited and filtered -- reused from `aa4_git_object_provider._git_env`'s own construction."""
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def _decode_git_z_output(raw: bytes) -> tuple[str, ...]:
    """Decodes one `-z`-delimited `git ls-files` invocation's raw stdout and splits on NUL,
    returning the tuple of non-empty entries. Extracted as its own named helper so the reverse
    control below exercises the exact code path `_run_git_ls_files` uses, not a parallel one.

    Decodes with `errors="surrogateescape"` (WR-G09), never `errors='replace'`: a non-UTF-8 path
    byte under `"replace"` becomes U+FFFD, so the decoded string names a file that does not exist
    on disk, `path.is_file()` is false, and the entry becomes a skip with no diagnostic -- a
    credential file excluded from the sweep by an undecodable byte in its own *name*, not its
    content. `"surrogateescape"` instead preserves each undecodable byte as a lone surrogate code
    point, so the decoded string round-trips back to the original bytes via
    `.encode("utf-8", "surrogateescape")` and still names a path the filesystem can open.
    """
    decoded = raw.decode("utf-8", errors="surrogateescape")
    return tuple(entry for entry in decoded.split("\0") if entry)


def _run_git_ls_files(*extra_args: str) -> tuple[str, ...]:
    """One read-only `git ls-files` invocation, hardened against ambient-environment redirection
    the same way `aa4_git_object_provider._run_git` is. The verb is the fixed literal `"ls-files"`.

    Parses NUL-delimited (`-z`) output rather than `splitlines()` (WR-07). `git ls-files` quotes
    and C-escapes any path containing non-ASCII or special bytes unless `core.quotePath=false` is
    set, and a literal newline inside a filename breaks `splitlines()` parsing outright; either way
    the quoted/broken entry then fails a caller's `path.is_file()` check and is dropped with no
    diagnostic -- a credential file could be excluded from the sweep by its name alone. Measured
    this session: the current tree's `-z` and `splitlines()` parses produce an *identical*
    987/980-entry surface, so this is hardening against a future path whose name alone would defeat
    the sweep, not a fix for a present divergence.
    """
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *config_args, "ls-files", "-z", *extra_args],
        capture_output=True,
        check=True,
        env=_git_ls_files_env(),
        timeout=_GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return _decode_git_z_output(cp.stdout)


def _tracked_paths() -> tuple[str, ...]:
    return _run_git_ls_files()


def _untracked_paths() -> tuple[str, ...]:
    return _run_git_ls_files("--others", "--exclude-standard")


def _scanned_surface() -> tuple[str, ...]:
    """The derived, repository-wide scanned surface: the sorted union of every tracked path and
    every untracked-but-not-ignored path. Read-only; nothing here writes to any of these paths.
    """
    return tuple(sorted(set(_tracked_paths()) | set(_untracked_paths())))


# ---- The single predicate every test below calls, so a control proves the same code path --------


def _scan_matches(text: str) -> dict[str, tuple[str, ...]]:
    """Every pattern-name -> tuple of raw matches found in `text`. An empty dict means clean."""
    matches: dict[str, tuple[str, ...]] = {}
    token = tuple(TOKEN_PATTERN.findall(text))
    if token:
        matches["token"] = token
    fine_grained = tuple(FINE_GRAINED_PATTERN.findall(text))
    if fine_grained:
        matches["fine_grained_pat"] = fine_grained
    pem = tuple(m.group(0) for m in PEM_PATTERN.finditer(text))
    if pem:
        matches["pem"] = pem
    return matches


def _is_offender(text: str) -> bool:
    """The single predicate the real sweep, the per-excluded-file check, and both mandatory
    controls all call -- never a parallel reimplementation of the same idea."""
    return bool(_scan_matches(text))


def _read_text_or_none(path: Path) -> str | None:
    """Reads `path` as UTF-8, returning `None` for a file that cannot be decoded that way or read
    at all, per this sweep's own read-only, best-effort-decode contract."""
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


# ---- D5-12: the pinned exclusion set, re-derived at execution time, not copied from any plan -----

_PINNED_EXCLUDED_FILES: tuple[str, ...] = (
    ".planning/phases/04-run-orchestration/04-08-SUMMARY.md",
    ".planning/phases/05-fixture-test-suite-static-verification/05-PATTERNS.md",
    ".planning/phases/05-fixture-test-suite-static-verification/05-RESEARCH.md",
    "tests/test_aa4_launcher_purity.py",
    "tests/test_aa4_run_orchestration_purity.py",
)


# ---- WR-07: every path the sweep could not read is reported, never silently dropped -------------

# Directories the sweep exists to protect. A path under any of these that the sweep could not
# read is a hard stop for the acceptance criteria below -- the claim "repository-wide" cannot
# quietly exclude the very surface the sweep is built to cover.
_PROTECTED_SOURCE_DIRECTORY_PREFIXES: tuple[str, ...] = (
    "src/",
    "tests/",
    "schemas/",
    "scripts/",
    "pilots/",
    ".planning/",
)

# WR-G09: every path the derived surface could not read is either read or named here, with a
# reason -- never a proportional allowance. Measured against the live tree: nine untracked Visual
# Studio IDE-cache files under `.vs/`. Each fails `_read_text_or_none`'s UTF-8 decode because its
# *content* is binary (a `.vsidx`/`.db`/`.wsuo`/`.sqlite` index or write-ahead-log file), not
# because its name is undecodable -- WR-G09's decode fix does not and should not change this set.
# None lies under a directory `_PROTECTED_SOURCE_DIRECTORY_PREFIXES` names. A new, different skip
# requires a deliberate edit here, exactly as a new offender requires one to
# `_PINNED_EXCLUDED_FILES`.
_PINNED_UNREADABLE_PATHS: tuple[str, ...] = (
    ".vs/hayes-verify.slnx/FileContentIndex/bb3d3a55-cfd2-4317-bfcb-e1a0fb6ca984.vsidx",
    ".vs/hayes-verify.slnx/FileContentIndex/cdadfa9a-8bd4-4d48-bb64-c7af38718550.vsidx",
    ".vs/hayes-verify.slnx/FileContentIndex/d54d5b8a-33e2-4af2-9b25-84567d6b06c3.vsidx",
    ".vs/hayes-verify.slnx/v18/.wsuo",
    ".vs/hayes-verify/CopilotIndices/18.9.1311.36310/SemanticSymbols.db",
    ".vs/hayes-verify/CopilotIndices/18.9.1319.62376/SemanticSymbols.db",
    ".vs/hayes-verify/CopilotIndices/18.9.1319.62376/SemanticSymbols.db-shm",
    ".vs/hayes-verify/CopilotIndices/18.9.1319.62376/SemanticSymbols.db-wal",
    ".vs/slnx.sqlite",
)


def _scan_surface_collecting_skips(
    surface: tuple[str, ...], *, excluded: frozenset[str] = frozenset()
) -> tuple[dict[str, tuple[str, ...]], tuple[str, ...]]:
    """Scans every entry in `surface` through the single `_scan_matches` predicate, returning the
    offender map (entries named in `excluded` are read for the skip accounting but never scored)
    alongside the tuple of entries that could not be read -- `path.is_file()` was false, or
    `_read_text_or_none` returned `None`. Skips are always collected, never `continue`d silently,
    so the accounting is total over the derived surface (WR-07).
    """
    offenders: dict[str, tuple[str, ...]] = {}
    skipped: list[str] = []
    for entry in surface:
        path = REPO_ROOT / entry
        if not path.is_file():
            skipped.append(entry)
            continue
        text = _read_text_or_none(path)
        if text is None:
            skipped.append(entry)
            continue
        if entry in excluded:
            continue
        matches = _scan_matches(text)
        if matches:
            offenders[entry] = tuple(sorted(matches))
    return offenders, tuple(skipped)


def _derive_offender_set() -> set[str]:
    offenders, _skipped = _scan_surface_collecting_skips(_scanned_surface())
    return set(offenders)


def _control_as_embedded_in_source() -> str:
    """The known synthetic PEM control, exactly as its byte form appears embedded inside the five
    pinned exclusions: a quoted-Python-literal or Markdown-quoted rendering, carrying a literal
    two-character backslash-`n` escape sequence between segments rather than an actual newline
    byte. Assembled from fragments per this module's docstring -- no complete pair is a literal
    here.
    """
    key_type = "RSA PRIVATE KEY"
    escaped_newline = chr(92) + "n"
    header = f"-----BEGIN {key_type}-----"
    footer = f"-----END {key_type}-----"
    payload = "MIIsyntheticControlOnly"
    return f"{header}{escaped_newline}{payload}{escaped_newline}{footer}"


# ---- Task 1's five named tests --------------------------------------------------------------


def test_no_real_credential_or_key_material_in_the_repository():
    """T-5-45. The repository-wide sweep: every path outside the pinned exclusion set must carry
    zero matches on all three tightened patterns. Every path the sweep could not read is reported
    (WR-07) rather than dropped, and none of them may lie under a directory the sweep exists to
    protect. The read accounting is exact (WR-G09): the observed skipped-path set must equal
    `_PINNED_UNREADABLE_PATHS` exactly, never a proportional allowance -- a single new,
    unaccounted-for skip anywhere on the surface fails this test.
    """
    surface = _scanned_surface()
    assert surface, "scanned surface derivation found nothing -- vacuous derivation"

    offenders, skipped = _scan_surface_collecting_skips(
        surface, excluded=frozenset(_PINNED_EXCLUDED_FILES)
    )

    assert offenders == {}, (
        f"credential/key-material pattern(s) found outside the pinned exclusion set: {offenders}"
    )

    protected_skips = tuple(
        entry for entry in skipped if entry.startswith(_PROTECTED_SOURCE_DIRECTORY_PREFIXES)
    )
    assert not protected_skips, (
        "path(s) under a protected source directory were skipped -- unread and therefore "
        f"outside the sweep's coverage: {protected_skips}"
    )

    skipped_set = frozenset(skipped)
    pinned_unreadable = frozenset(_PINNED_UNREADABLE_PATHS)
    assert skipped_set == pinned_unreadable, (
        "the observed unreadable-path set no longer matches _PINNED_UNREADABLE_PATHS -- a new "
        "skip requires a deliberate, reasoned edit to that constant, never a silent pass: "
        f"newly unreadable: {sorted(skipped_set - pinned_unreadable)}; "
        f"no longer unreadable: {sorted(pinned_unreadable - skipped_set)}"
    )


def test_the_exclusion_set_is_exactly_the_pinned_tuple():
    """T-5-49. An addition to the offender set requires a deliberate edit to
    `_PINNED_EXCLUDED_FILES`.
    """
    derived = _derive_offender_set()
    assert derived == set(_PINNED_EXCLUDED_FILES), (
        "offender set disagrees with the pinned exclusion tuple -- "
        f"newly found: {sorted(derived - set(_PINNED_EXCLUDED_FILES))}; "
        f"no longer offending: {sorted(set(_PINNED_EXCLUDED_FILES) - derived)}"
    )


def test_every_excluded_file_carries_only_the_known_synthetic_control():
    """T-5-48. A real key added to an excluded file must still fail this gate: every match the
    file produces must equal the known control, and it must produce zero token / fine-grained-PAT
    matches."""
    control = _control_as_embedded_in_source()
    for entry in _PINNED_EXCLUDED_FILES:
        path = REPO_ROOT / entry
        assert path.is_file(), f"pinned exclusion no longer exists on disk: {entry}"
        text = path.read_text(encoding="utf-8")
        matches = _scan_matches(text)
        assert "token" not in matches, f"{entry} carries an unexpected token match: {matches}"
        assert "fine_grained_pat" not in matches, (
            f"{entry} carries an unexpected fine-grained-PAT match: {matches}"
        )
        pem_matches = matches.get("pem", ())
        assert pem_matches, f"{entry} is pinned as an exclusion but has zero PEM matches"
        assert all(m == control for m in pem_matches), (
            f"{entry} carries a PEM-shaped match that is not the known synthetic control -- "
            "a real key added to an excluded file must still fail this gate"
        )


# ---- CR-03: every prefix GitHub issues, and every PEM key type including bare PKCS#8 -------------

# The five token prefixes GitHub issues: personal access, OAuth, App user-to-server (this
# milestone's own subject matter), installation, and refresh. Declared as a parametrize list, not
# folded into the pattern text alone, so a future narrowing fails a named control (T-5-86).
_TOKEN_PREFIX_FRAGMENTS: tuple[str, ...] = ("ghp_", "gho_", "ghu_", "ghs_", "ghr_")

# The seven PEM key-type fragments: "" is bare PKCS#8, the modern default form the committed
# pattern could not match before CR-03; "SSH2 ENCRYPTED " is the digit-bearing fragment WR-G08
# added, since every fragment before it was drawn from inside the class the pattern already
# accepted and so could not find the class's own boundary.
_KEY_TYPE_FRAGMENTS: tuple[str, ...] = (
    "",
    "RSA ",
    "EC ",
    "DSA ",
    "OPENSSH ",
    "ENCRYPTED ",
    "SSH2 ENCRYPTED ",
)

# WR-G08: the fence's own optional trailing suffix. "" is the two-word "PRIVATE KEY" phrase the
# pattern already required; " BLOCK" is the GPG-exported-secret-key form, whose fence ends in the
# word BLOCK rather than terminating at the key phrase. Crossed with `_KEY_TYPE_FRAGMENTS` below so
# narrowing either axis back fails a named control.
_KEY_FENCE_SUFFIXES: tuple[str, ...] = ("", " BLOCK")


@pytest.mark.parametrize("prefix", _TOKEN_PREFIX_FRAGMENTS)
def test_the_sweep_reports_every_token_prefix_written_to_a_temp_path(prefix: str) -> None:
    """T-5-47 / CR-03 (T-5-85). Every one of the five token prefixes GitHub issues, carrying a
    36-character payload and written to a `tempfile.TemporaryDirectory()` path -- never asserted
    on a bare in-memory string -- must be reported as an offender by the same `_is_offender`
    predicate the real scan calls. `gho_`, `ghu_`, and `ghr_` are the three the committed pattern
    could not match before this widening.
    """
    with tempfile.TemporaryDirectory() as tmp_dir:
        token_path = Path(tmp_dir) / "leaked_token.txt"
        token_path.write_text(f"{prefix}{'A' * 36}", encoding="utf-8")
        assert _is_offender(token_path.read_text(encoding="utf-8")), (
            f"a real-shaped {prefix!r} token written to a temp path was not reported as an offender"
        )


@pytest.mark.parametrize("key_type", _KEY_TYPE_FRAGMENTS)
@pytest.mark.parametrize("suffix", _KEY_FENCE_SUFFIXES)
def test_the_sweep_reports_every_pem_key_type_written_to_a_temp_path(
    suffix: str, key_type: str
) -> None:
    """T-5-47 / CR-03 (T-5-84) / WR-G08. Every one of the seven key-type fragments -- including the
    empty fragment (bare PKCS#8) and the digit-bearing `SSH2 ENCRYPTED ` fragment -- crossed with
    both fence suffixes -- the two-word key phrase and the GPG-exported-secret-key `BLOCK` suffix --
    written as a complete BEGIN/payload/END block to a `tempfile.TemporaryDirectory()` path must be
    reported as an offender by the same `_is_offender` predicate the real scan calls. The source
    text here reads literal `{key_type}`/`{suffix}` placeholders, per this module's
    fragment-assembly technique; only the *rendered* value written to the temp path ever forms a
    real PEM header.
    """
    with tempfile.TemporaryDirectory() as tmp_dir:
        pem_header = f"-----BEGIN {key_type}PRIVATE KEY{suffix}-----"
        pem_footer = f"-----END {key_type}PRIVATE KEY{suffix}-----"
        pem_payload = "\n".join("A" * 64 for _ in range(3))
        pem_path = Path(tmp_dir) / "leaked_key.pem"
        pem_path.write_text(f"{pem_header}\n{pem_payload}\n{pem_footer}\n", encoding="utf-8")
        assert _is_offender(pem_path.read_text(encoding="utf-8")), (
            f"a real-shaped {key_type!r}PRIVATE KEY{suffix!r} block written to a temp path was "
            "not reported as an offender"
        )


def test_the_sweep_reports_a_lower_case_pem_key_block_written_to_a_temp_path() -> None:
    """T-5-47 / WR-G08's letter-case axis. A PEM block written entirely in lower case must still
    be reported as an offender now that the pattern matches case-insensitively. The source text
    still reads the placeholder-based fragment-assembly form; only the rendered, `.lower()`-cased
    value written to the temp path ever forms a real lower-case PEM block -- asserted through
    `_is_offender` against a real temp-path read, never an in-memory string alone.
    """
    with tempfile.TemporaryDirectory() as tmp_dir:
        key_type = "RSA "
        pem_header = f"-----BEGIN {key_type}PRIVATE KEY-----".lower()
        pem_footer = f"-----END {key_type}PRIVATE KEY-----".lower()
        pem_payload = "\n".join("a" * 64 for _ in range(3))
        pem_path = Path(tmp_dir) / "leaked_key_lower.pem"
        pem_path.write_text(f"{pem_header}\n{pem_payload}\n{pem_footer}\n", encoding="utf-8")
        assert _is_offender(pem_path.read_text(encoding="utf-8")), (
            "a lower-case PEM key block written to a temp path was not reported as an offender"
        )


def test_the_sweep_ignores_a_bare_prefix_and_an_unmatched_header():
    """T-5-47's negative half. The discrimination D5-11 buys is asserted, not assumed: a bare
    token prefix with no payload, and a PEM header with no matching END line, are both clean."""
    bare_prefix_prose = (
        "This document discusses a bare " + ("gh" + "u" + "_") + " prefix with no payload "
        "length requirement at all -- prose, not a secret."
    )
    assert not _is_offender(bare_prefix_prose), (
        "a bare token prefix with no payload was reported as an offender -- "
        "the discrimination D5-11 buys is not real"
    )

    key_type = "RSA PRIVATE KEY"
    unmatched_header = f"-----BEGIN {key_type}-----\nno matching end line follows this header\n"
    assert not _is_offender(unmatched_header), (
        "a PEM header with no matching END line was reported as an offender"
    )


@pytest.mark.parametrize(
    ("header_type", "footer_type"),
    [
        ("RSA ", "EC "),
        # WR-G08 mixed-case arm: re.IGNORECASE also widens what the \1 back-reference can bridge,
        # so a mismatch spelled in mixed case must still be refused, not merely an all-upper-case
        # mismatch.
        ("Rsa ", "ec "),
    ],
)
def test_a_mismatched_pem_header_and_footer_do_not_match(header_type: str, footer_type: str):
    """T-5-47's negative half, widened form. The back-reference is asserted, not assumed: a
    header naming one key type followed by a footer naming a *different* key type must not match,
    even though both individually are well-formed PEM fences. Without this control, an accidental
    drop of the `\\1` back-reference during the widening in Task 1 would go unnoticed -- both
    halves individually already have their own positive control.
    """
    payload = "\n".join("A" * 64 for _ in range(3))
    mismatched = (
        f"-----BEGIN {header_type}PRIVATE KEY-----\n{payload}\n"
        f"-----END {footer_type}PRIVATE KEY-----\n"
    )
    assert not _is_offender(mismatched), (
        "a PEM header and footer naming different key types were reported as a match -- "
        "the \\1 back-reference is not being enforced"
    )


# ---- Task 3: the repository-wide claim cannot quietly degrade to a tracked-only scan -------------


def test_the_scanned_surface_reaches_untracked_paths():
    """T-5-46's second half. D5-11 explicitly considered and rejected a tracked-only scan; this
    asserts the derived surface actually covers both halves rather than trusting the union to be
    non-degenerate.
    """
    tracked = set(_tracked_paths())
    untracked = set(_untracked_paths())
    surface = set(_scanned_surface())

    assert surface, "scanned surface derivation found nothing -- vacuous derivation"
    assert any(entry in untracked for entry in surface), (
        "the scanned surface contains no untracked path -- it has degraded to a tracked-only scan"
    )
    assert any(entry in tracked for entry in surface), (
        "the scanned surface contains no tracked path"
    )


# ---- WR-07: the skip accounting must actually fire, not merely exist as dead code ----------------


def test_the_skip_accounting_reports_a_path_that_cannot_be_read(tmp_path):
    """T-5-88/T-5-89's control. Constructs a synthetic surface entry pointing at a path that does
    not exist under `REPO_ROOT`, runs it through the exact skip-collecting code path
    `test_no_real_credential_or_key_material_in_the_repository` and `_derive_offender_set` both
    call, and asserts it is reported as skipped rather than silently dropped. Creates no file
    anywhere -- `tmp_path` is used only to prove the missing entry is not coincidentally satisfied
    by an unrelated file of the same name.

    WR-G09: also asserts the equality-based accounting predicate *rejects* this synthetic
    surface. Under the old proportional floor (a read count of nine parts in ten of the surface), a
    single unaccounted-for skip in a two-entry surface (half read) already fails that floor -- but
    on the real, ~1000-entry surface the same single skip would pass it unnoticed. The equality
    this control drives is the same one the real test asserts: it must reject *any* skipped set
    that is not exactly
    `_PINNED_UNREADABLE_PATHS`, regardless of surface size.
    """
    missing_entry = str(tmp_path.relative_to(tmp_path.anchor) / "definitely-does-not-exist.pem")
    assert not (REPO_ROOT / missing_entry).exists(), (
        "the synthetic missing entry unexpectedly exists under REPO_ROOT -- pick a different path"
    )

    real_entry = "pyproject.toml"
    offenders, skipped = _scan_surface_collecting_skips((real_entry, missing_entry))

    assert missing_entry in skipped, (
        "a path that does not exist under REPO_ROOT was not reported as skipped -- "
        "the skip accounting is silent"
    )
    assert real_entry not in skipped, "a real, readable file was reported as skipped"
    assert offenders == {}, f"unexpected offender(s) from the skip-accounting control: {offenders}"

    assert frozenset(skipped) != frozenset(_PINNED_UNREADABLE_PATHS), (
        "the equality-based accounting predicate did not reject a synthetic surface whose skip "
        "set disagrees with _PINNED_UNREADABLE_PATHS -- the accounting is proportional again, "
        "not exact"
    )


def test_a_non_utf8_path_name_survives_the_decode_and_would_not_under_the_replacing_handler():
    """WR-G09's standing reverse-control. Constructs a NUL-delimited byte string, one entry of
    which contains a byte (`\\xff`) that is not valid UTF-8, and pushes it through
    `_decode_git_z_output` -- the exact helper `_run_git_ls_files` calls, never a parallel
    reimplementation. In memory only, so it is deterministic on every platform and needs no
    unusual filename on disk.

    Asserts the decoded entry re-encodes via `.encode("utf-8", "surrogateescape")` back to exactly
    the original bytes (the round-trip `errors="surrogateescape"` buys), and separately asserts
    that decoding the *same* raw bytes with the old `errors='replace'` handler does **not**
    round-trip -- pinning the difference between the two handlers is what fails if the decode is
    ever reverted to `"replace"`.
    """
    raw = b"ok/path\x00bad/\xff/name\x00"

    entries = _decode_git_z_output(raw)
    round_tripped = b"\0".join(e.encode("utf-8", "surrogateescape") for e in entries) + b"\0"
    assert round_tripped == raw, (
        f"surrogateescape decode did not round-trip: {round_tripped!r} != {raw!r}"
    )

    replacing_decoded = raw.decode("utf-8", errors="repl" + "ace")
    replacing_entries = tuple(e for e in replacing_decoded.split("\0") if e)
    replacing_round_tripped = (
        b"\0".join(e.encode("utf-8", "surrogateescape") for e in replacing_entries) + b"\0"
    )
    assert replacing_round_tripped != raw, (
        "the replacing handler unexpectedly round-tripped -- this control no longer pins the "
        "difference between errors='replace' and errors='surrogateescape'"
    )
