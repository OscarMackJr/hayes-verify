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
header-with-no-real-footer from matching, and `test_a_mismatched_pem_header_and_footer_do_not_
match` asserts this rather than assuming it holds after the widening.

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
of them) or its *verbatim Markdown quotation* (two of them) -- this sweep reads raw file bytes, never
evaluated Python, so what it actually finds is the source form of that literal: a two-character
backslash-`n` escape sequence between segments, not an actual newline byte. `_control_as_embedded_
in_source` reconstructs exactly that byte sequence from separately-declared fragments joined at call
time, so no single contiguous run of characters in *this* file's own source ever forms a complete
PEM header immediately followed (same key type) by a matching END -- which would make this file a
sixth offender needing its own exclusion, exactly the circularity D5-12 rejected for the other three.
The two real-shaped mandatory controls below use a second, independent construction (an f-string with
an interpolated key-type placeholder) for the same reason: the *source* text reads
`-----BEGIN {key_type}-----`, which the tightened PEM pattern's `[A-Z ]+` class cannot match against
literal `{`/`k`/`e`/`y`/`_`/`t`/`y`/`p`/`e`/`}` characters; only the *rendered* value, held only in
memory or written to a temp file, ever forms the real pattern.

**Why this file imports `subprocess`.** Deriving the scanned surface requires two read-only
`git ls-files` invocations. `tests/test_aa4_suite_offline.py::_SANCTIONED_NETWORK_CAPABLE_IMPORTS`
records this file as a ninth sanctioned exception, alongside the pre-existing `subprocess` grant to
`src/hayes_verify/aa4_git_object_provider.py` and `tests/test_aa4_git_object_provider.py` -- a
derivation-widening in the same shape as that file's own docstring already describes (05-01: three
entries widened to eight; this task widens eight to nine). The child git's environment is rebuilt
from `hayes_verify.aa4_git_object_provider.ALLOWED_GIT_ENV_NAMES` (closing `GIT_DIR`/`GIT_WORK_TREE`,
which silently override `-C`) and `GIT_CONFIG_OVERRIDES` is passed as `-c` before the verb (closing an
injected `core.*` setting from executing a program) -- the same CR-02/CR-03 hardening
`aa4_git_object_provider._run_git` applies, reused here rather than duplicated as a second literal
list. The verb itself is the fixed literal `"ls-files"`, never a caller-supplied string, so no verb
allowlist is needed in this file.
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
    r"-----BEGIN ((?:[A-Z ]+ )?PRIVATE KEY)-----.*?-----END \1-----", re.DOTALL
)

_GIT_SUBPROCESS_TIMEOUT_SECONDS = 30


def _git_ls_files_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from `ALLOWED_GIT_ENV_NAMES` rather than
    inherited and filtered -- reused from `aa4_git_object_provider._git_env`'s own construction."""
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def _run_git_ls_files(*extra_args: str) -> tuple[str, ...]:
    """One read-only `git ls-files` invocation, hardened against ambient-environment redirection
    the same way `aa4_git_object_provider._run_git` is. The verb is the fixed literal `"ls-files"`.
    """
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *config_args, "ls-files", *extra_args],
        capture_output=True,
        check=True,
        env=_git_ls_files_env(),
        timeout=_GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return tuple(cp.stdout.decode("utf-8", errors="replace").splitlines())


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


def _derive_offender_set() -> set[str]:
    offenders: set[str] = set()
    for entry in _scanned_surface():
        path = REPO_ROOT / entry
        if not path.is_file():
            continue
        text = _read_text_or_none(path)
        if text is None:
            continue
        if _is_offender(text):
            offenders.add(entry)
    return offenders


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
    zero matches on all three tightened patterns."""
    surface = _scanned_surface()
    assert surface, "scanned surface derivation found nothing -- vacuous derivation"

    offenders: dict[str, tuple[str, ...]] = {}
    for entry in surface:
        if entry in _PINNED_EXCLUDED_FILES:
            continue
        path = REPO_ROOT / entry
        if not path.is_file():
            continue
        text = _read_text_or_none(path)
        if text is None:
            continue
        matches = _scan_matches(text)
        if matches:
            offenders[entry] = tuple(sorted(matches))

    assert offenders == {}, (
        f"credential/key-material pattern(s) found outside the pinned exclusion set: {offenders}"
    )


def test_the_exclusion_set_is_exactly_the_pinned_tuple():
    """T-5-49. An addition to the offender set requires a deliberate edit to `_PINNED_EXCLUDED_FILES`."""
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

# The six PEM key-type fragments: "" is bare PKCS#8, the modern default form the committed pattern
# could not match before this widening.
_KEY_TYPE_FRAGMENTS: tuple[str, ...] = ("", "RSA ", "EC ", "DSA ", "OPENSSH ", "ENCRYPTED ")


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
def test_the_sweep_reports_every_pem_key_type_written_to_a_temp_path(key_type: str) -> None:
    """T-5-47 / CR-03 (T-5-84). Every one of the six key-type fragments -- including the empty
    fragment, bare PKCS#8 -- written as a complete BEGIN/payload/END block to a
    `tempfile.TemporaryDirectory()` path must be reported as an offender by the same
    `_is_offender` predicate the real scan calls. The source text here reads a literal
    `{key_type}` placeholder, per this module's fragment-assembly technique; only the *rendered*
    value written to the temp path ever forms a real PEM header.
    """
    with tempfile.TemporaryDirectory() as tmp_dir:
        pem_header = f"-----BEGIN {key_type}PRIVATE KEY-----"
        pem_footer = f"-----END {key_type}PRIVATE KEY-----"
        pem_payload = "\n".join("A" * 64 for _ in range(3))
        pem_path = Path(tmp_dir) / "leaked_key.pem"
        pem_path.write_text(f"{pem_header}\n{pem_payload}\n{pem_footer}\n", encoding="utf-8")
        assert _is_offender(pem_path.read_text(encoding="utf-8")), (
            f"a real-shaped {key_type!r}PRIVATE KEY block written to a temp path was not "
            "reported as an offender"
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


def test_a_mismatched_pem_header_and_footer_do_not_match():
    """T-5-47's negative half, widened form. The back-reference is asserted, not assumed: a
    header naming one key type followed by a footer naming a *different* key type must not match,
    even though both individually are well-formed PEM fences. Without this control, an accidental
    drop of the `\\1` back-reference during the widening in Task 1 would go unnoticed -- both
    halves individually already have their own positive control.
    """
    header_type = "RSA "
    footer_type = "EC "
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
