"""A hardened, read-only, dual-repository git reader for Phase 15 (D15-03: copy-and-scope).

This is a *new sibling* module, not an edit of `src/hayes_verify/stream_git_object_provider.py` --
that module's allowlist is exactly `{"cat-file", "rev-parse", "for-each-ref", "merge-base"}`,
pinned by its own tests and governed by the CONTROL-03 enforced-claim gate (v2.1). Widening a
shipped, test-pinned v2.0 allowlist is a weakening TEST-03 forbids; this module carries the same
three capability controls copied verbatim, scoped to its own six-verb allowlist, and does **not**
widen `stream_git_object_provider.py`'s own four-verb allowlist by one entry.

**Critical structural difference from the copy source.** `stream_git_object_provider.py:92`
hardcodes this repository's own root as a module-level default. AUTH-01 drives this same reader
against *two* repository roots -- this repository and the sibling `../ems` -- so every public
function here takes `repository_root: Path` as a required keyword-only parameter and this module
declares no module-level default root of its own.

**ADDED / DROPPED verbs, relative to `stream_git_object_provider.py`'s four verbs, one line of
justification each:**

    - `status` -- ADDED. AUTH-01's dirty-path count (`resolve_dirty_paths`) and
      `path_git_state`'s per-path modified check both need it. `stream_git_object_provider.py`
      deliberately dropped this verb (Phase 7 CR-03); this reader restores it under the same
      capability controls.
    - `describe` -- ADDED, substituting for `tag`. 15-RESEARCH.md's Decision-by-Decision
      Guidance #5 recommended `tag` as the sixth verb; **D15-18 supersedes that ruling**:
      "latest tag" means the most recent tag reachable from HEAD (`describe --tags --abbrev=0`),
      not the most recently created tag anywhere in the ref namespace
      (`tag --sort=-creatordate`). `git tag <name>` is also a write verb -- one more reason
      `describe` is the safer sixth verb. The substitution keeps the verb count at exactly six.
    - `ls-files` -- ADDED. Feeds the tracked/untracked leg of D15-06/D15-07/D15-11's four-state
      source classification (a later plan's consumer).
    - `check-ignore` -- ADDED. Feeds the ignored leg of the same classification. Its three-way
      exit code (0 ignored, 1 not-ignored, 2+ error) is the single most likely first-run defect
      in this phase (15-RESEARCH.md Pitfall 2); see `_check_ignore_state` below.
    - `for-each-ref` -- DROPPED. Added by `stream_git_object_provider.py` for D7-02's
      ref-reachability field. AUTH-01 needs no ref enumeration.
    - `merge-base` -- DROPPED. Added by `stream_git_object_provider.py` for D7-02's
      ancestor-of-HEAD field. AUTH-01 needs no ancestry check.
    - `cat-file` -- KEPT. `read_blob_bytes_at`'s blob read (D15-01's dual-read blob-authority
      need), reusing the exact `cat-file blob --` call shape rather than adding a `show` verb.
    - `rev-parse` -- KEPT. HEAD commit (`resolve_head_commit`), branch (`resolve_branch`), and
      the confinement check's `--show-toplevel` (the confirmation helper below).

**The three capability controls, copied verbatim in shape from `stream_git_object_provider.py`:**

    1. `ALLOWED_GIT_ENV_NAMES` -- the child git receives only the environment variables named
       there, rebuilt fresh rather than inherited and filtered. This closes `GIT_DIR`/
       `GIT_WORK_TREE`, which silently override `-C`.
    2. `GIT_CONFIG_OVERRIDES` -- passed as `-c` before the verb, outranking every configuration
       file, so a `core.fsmonitor` or `core.hooksPath` in a repository or user config cannot make
       an allowlisted read-only verb execute a program.
    3. `repository_root_confirmed` -- defence in depth behind (1): the child git must agree that
       its toplevel *is* the root this call was made with, or `resolve_repository_identity`
       refuses before any other call.

`ALLOWED_GIT_VERBS` is checked in `_run_git` *before* the argv list is ever constructed -- the
same ordering `stream_git_object_provider.py` and `aa4_git_object_provider.py` both use -- so an
unallowlisted verb never reaches `subprocess.run`.

**A verb allowlist alone is not read-only (CR-01).** `git status` refreshes stale cached stat data
and, by default, writes that refresh back to `.git/index` -- an index write, even though `status`
carries no write verb by name. Every invocation this module makes therefore also carries
`--no-optional-locks` ahead of the verb and forces `GIT_OPTIONAL_LOCKS=0` in the child's
environment (`_git_env`, `_run_git`), so no call this reader makes can mutate the repository it
reads, regardless of verb.

`tests/test_demo0_git_reader.py` names the gate for each control:
`::test_the_allowlist_is_exactly_the_six_declared_verbs`,
`::test_an_unallowlisted_verb_raises_before_any_subprocess_call`,
`::test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient`,
`::test_every_invocation_carries_the_full_config_override_tuple`,
`::test_every_path_argument_is_fenced_behind_a_bare_double_dash`,
`::test_a_malformed_commit_name_never_reaches_the_argv`,
`::test_check_ignore_state_distinguishes_ignored_not_ignored_and_read_failure`,
`::test_the_reader_resolves_both_repository_identities_live`,
`::test_commit_drift_from_pin_is_computed_not_a_literal`,
`::test_the_latest_tag_field_records_the_describe_command_that_produced_it`,
`::test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named`,
`::test_no_reader_call_writes_the_index_of_the_repository_it_reads` (CR-01),
`::test_every_invocation_disables_optional_locks_before_the_verb` (CR-01),
`::test_a_glob_or_magic_pathspec_never_reads_as_tracked` (WR-07),
`::test_git_runs_under_the_c_locale_regardless_of_ambient_locale` (WR-14),
`::test_a_timeout_or_missing_git_becomes_a_named_provider_error` (IN-05),
`::test_a_failed_resolution_emits_none_not_a_measured_default` (WR-05),
`::test_every_sub_resolver_error_is_recorded` (WR-05),
`::test_the_dirty_count_ignores_repository_untracked_file_configuration` (WR-06),
`::test_a_directory_path_is_refused_before_any_git_call` (WR-07),
`::test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path` (WR-08),
`::test_the_scratch_filter_matches_only_a_leading_pytest_segment` (IN-03).

**A capability control that fires unconditionally can still break a legitimate call (measured
mid-plan).** `GIT_LITERAL_PATHSPECS=1` (WR-07) is forced globally in `_git_env`, but
`check-ignore` refuses pathspec magic outright and exits fatally when it is set -- `_run_git`
therefore passes `--no-literal-pathspecs` as a per-invocation override specifically for
`check-ignore`, which does not reopen WR-07 (`check-ignore` never accepted glob/magic pathspec
interpretation to begin with; WR-07 was measured against `ls-files`/`status`).
"""

from __future__ import annotations

import fnmatch
import os
import re
import subprocess
from pathlib import Path
from typing import Final

# A whitelist, never a denylist -- see the module docstring's ADDED/DROPPED table for the
# per-verb justification. Six verbs, none of them a write verb by name -- but a verb allowlist
# alone is not read-only (CR-01): see the module docstring's "verb allowlist alone is not
# read-only" paragraph for how `_run_git` closes `status`'s own optional index-refresh write.
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"}
)

# Copied verbatim from stream_git_object_provider.py (itself copied from
# aa4_git_object_provider.py). What git needs to run at all, plus HOME/USERPROFILE so it can find
# user configuration -- safe because GIT_CONFIG_OVERRIDES below outranks every config file.
ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset(
    {
        "PATH",
        "PATHEXT",
        "SYSTEMROOT",
        "SystemRoot",
        "WINDIR",
        "COMSPEC",
        "TEMP",
        "TMP",
        "TMPDIR",
        "HOME",
        "USERPROFILE",
        "HOMEDRIVE",
        "HOMEPATH",
        "APPDATA",
        "LOCALAPPDATA",
        "PROGRAMDATA",
        "LANG",
        "LC_ALL",
    }
)

# Copied verbatim from stream_git_object_provider.py. Passed as `-c <setting>` before the verb,
# which outranks every configuration file. Each entry closes a way an allowlisted read-only verb
# can be made to execute a program.
GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)

GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30

# git's own minimum abbreviation length is 4 hex characters; 40 is a full SHA-1 object name.
OBJECT_NAME_PATTERN: Final[str] = r"^[0-9a-f]{4,40}$"
_OBJECT_NAME_RE: Final[re.Pattern[str]] = re.compile(OBJECT_NAME_PATTERN)

REPOSITORY_CONFINEMENT_FAILED: Final[str] = "REPOSITORY_CONFINEMENT_FAILED"
MALFORMED_OBJECT_NAME: Final[str] = "MALFORMED_OBJECT_NAME"
COMMIT_RESOLUTION_FAILED: Final[str] = "COMMIT_RESOLUTION_FAILED"
BRANCH_RESOLUTION_FAILED: Final[str] = "BRANCH_RESOLUTION_FAILED"
TAG_RESOLUTION_FAILED: Final[str] = "TAG_RESOLUTION_FAILED"
STATUS_RESOLUTION_FAILED: Final[str] = "STATUS_RESOLUTION_FAILED"
PATH_STATE_READ_FAILED: Final[str] = "PATH_STATE_READ_FAILED"
# WR-08: a path that is empty, non-relative, absolute, or escapes the repository root via `..`.
PATH_NOT_REPOSITORY_RELATIVE: Final[str] = "PATH_NOT_REPOSITORY_RELATIVE"
# WR-07 (directories): `ls-files --error-unmatch` succeeds for a directory if any file beneath it
# is tracked, so a directory has no single tracked/modified/ignored state to report.
PATH_IS_DIRECTORY: Final[str] = "PATH_IS_DIRECTORY"

# The literal command `resolve_latest_tag` runs. Emitted alongside `latest_tag` (D15-18) so the
# record is self-describing rather than relying on prose -- a value assertion alone cannot
# distinguish D15-18's reachable-from-HEAD ruling from the rejected `tag --sort=-creatordate`
# reading, because both commands return the same tag against `../ems` at plan time.
_TAG_COMMAND: Final[str] = "git describe --tags --abbrev=0"

# git's own stderr text for "no tag reachable from HEAD" -- distinguishes a genuinely tagless
# repository (latest_tag: None, provider_error: None) from a real TAG_RESOLUTION_FAILED.
_NO_TAG_STDERR_MARKERS: Final[tuple[str, ...]] = ("No names found", "cannot describe")

# The one scratch-path exclusion pattern known at plan time (15-RESEARCH.md assumption A5 warns
# this list may not be exhaustive -- both counts are always emitted, see resolve_dirty_paths).
# A leading-path-segment glob (IN-03), matched by `is_scratch_porcelain_entry` -- never a bare
# substring match, which would also catch e.g. `src/foo.pytest.py`.
SCRATCH_PATH_PATTERNS: Final[tuple[str, ...]] = (".pytest*",)

# WR-06: the unit `dirty_path_count_raw`/`dirty_path_count_filtered` count. Under
# `--untracked-files=normal`, an untracked directory is one porcelain entry, not one per file
# beneath it -- so the count is of porcelain entries, never of files.
DIRTY_PATH_COUNT_UNIT: Final[str] = "status_porcelain_entry_untracked_normal"

# The STATE.md pin this reader's resolved EMS commit is compared against. A pin *under test*,
# never a substitute for live resolution (D15-04: drift is resolved, recorded, and flagged, never
# refused or silently substituted).
RECORDED_EMS_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"


class UnsupportedGitVerbError(RuntimeError):
    """Raised -- never swallowed -- when a verb outside `ALLOWED_GIT_VERBS` is requested.

    Raising here is deliberate: this is a programming error at the capability boundary. Mirrors
    `stream_git_object_provider.py`'s identically-named exception exactly.
    """


class MalformedObjectNameError(ValueError):
    """Raised -- never swallowed -- when a candidate object name does not match
    `OBJECT_NAME_PATTERN`.

    The raise keeps a leading-dash or otherwise malformed string out of `subprocess.run`'s argv
    entirely. Callers catch this at their own function boundary and report a named provider_error
    string instead of propagating it.
    """


def _require_object_name(candidate: str) -> str:
    """Refuse a caller-supplied object name before it reaches `_run_git`'s argv.

    A string that does not fully match `OBJECT_NAME_PATTERN` is refused here, before
    `subprocess.run` is ever reached -- a leading `-` would otherwise be read by git's own option
    parser rather than its object resolver.
    """
    if not _OBJECT_NAME_RE.fullmatch(candidate):
        raise MalformedObjectNameError(
            f"object name {candidate!r} does not match {OBJECT_NAME_PATTERN!r}"
        )
    return candidate


def _path_is_repository_relative(path: object) -> bool:
    """WR-08: refuse a `path` that is empty, not a `str`, absolute, or escapes the repository
    root via a `..` segment -- checked before `path_git_state` makes any git call at all, so an
    unconfirmed or foreign repository is never even asked about it. "Absolute" here means a POSIX
    absolute path (leading `/` or `\\`), a Windows drive anchor (`C:...`), or a UNC root (`\\\\..`)
    -- deliberately broader than `Path.is_absolute()`, which reads a POSIX-style leading slash as
    relative on Windows and would let it through. GC-IN-01: a `"\\x00"` (NUL byte) is refused here
    too, before the separator split -- unrefused, it previously reached `subprocess.run`, which
    raises `ValueError: embedded null character` from inside CPython's own process-creation
    layer, escaping this function's all-refusals-are-named-strings contract."""
    if not isinstance(path, str) or not path:
        return False
    if "\x00" in path:
        return False
    if path[0] in ("/", "\\"):
        return False
    if re.match(r"^[A-Za-z]:", path):
        return False
    segments = re.split(r"[\\/]", path)
    return ".." not in segments


def is_scratch_porcelain_entry(line: str) -> bool:
    """IN-03: matches a leading-segment glob against `SCRATCH_PATH_PATTERNS`, never a bare
    substring match over the whole porcelain line -- a substring match also catches an ordinary
    tracked path that merely contains the text `.pytest` somewhere inside it, such as
    `src/foo.pytest.py`. Porcelain v1's two status columns and one space precede the path; for a
    rename or copy line (`R  old -> new` / `C  old -> new`), only the destination after ` -> ` is
    tested -- what plan `15-10`'s scratch fixture and pytest's own `--basetemp` actually write."""
    if len(line) < 4:
        return False
    path_field = line[3:]
    if " -> " in path_field:
        path_field = path_field.split(" -> ", 1)[1]
    path_field = path_field.strip().strip('"')
    first_segment = re.split(r"[\\/]", path_field, maxsplit=1)[0]
    return any(fnmatch.fnmatch(first_segment, pattern) for pattern in SCRATCH_PATH_PATTERNS)


def _git_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from `ALLOWED_GIT_ENV_NAMES` rather than
    inherited and filtered. Nothing outside that allowlist reaches git -- an injected `GIT_DIR`
    or `GIT_WORK_TREE` never survives this rebuild. GC2-IN-07: five values are then forced over
    whatever the allowlist carried, each for its own reason:

    - `GIT_CONFIG_NOSYSTEM=1` -- closes off this machine's `--system` gitconfig on every reader
      call this module makes (not only `status`), so a system-level `core.autocrlf` or any other
      system-level setting can never change what a call reads. System configuration is excluded
      deliberately: `path_git_state`'s own `modified` fact is therefore measured under
      repository-level configuration only, never blended with whatever the machine's ambient
      `--system` config happens to carry (the 15-22 asymmetry). The direction this forcing takes
      is fail-closed -- a file whose `modified` reads differently under system config than under
      repository-level config alone reads `CANDIDATE`, never `PUBLISHED`.
    - `GIT_TERMINAL_PROMPT=0` -- this reader is unattended and read-only; without this, a git
      subprocess that needs a credential could block on an interactive prompt that will never be
      answered, hanging the call rather than failing it.
    - `GIT_OPTIONAL_LOCKS=0` (CR-01) -- `status` otherwise refreshes and rewrites `.git/index`.
    - `GIT_LITERAL_PATHSPECS=1` (WR-07) -- a bare `--` fence alone does not stop glob or
      `:(magic)` pathspec interpretation.
    - `LC_ALL=C` (WR-14) -- a localized git speaks stderr text `_NO_TAG_STDERR_MARKERS` cannot
      recognise, turning a legitimately tagless repository into a false `TAG_RESOLUTION_FAILED`.
    """
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["GIT_LITERAL_PATHSPECS"] = "1"
    env["LC_ALL"] = "C"
    return env


def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist {sorted(ALLOWED_GIT_VERBS)!r}"
        )
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    # `check-ignore` refuses pathspec magic outright -- measured: with `GIT_LITERAL_PATHSPECS=1`
    # (WR-07) forced globally by `_git_env`, `check-ignore` fatally exits `pathspec magic not
    # supported by this command: 'literal'` for every call, silently turning every ignored-state
    # read into `PATH_STATE_READ_FAILED`. `--no-literal-pathspecs` is a per-invocation global
    # option that overrides the env var for this one call; it does not reopen WR-07, because
    # `check-ignore` never accepted glob/magic pathspec interpretation in the first place -- WR-07
    # was measured against `ls-files`/`status`, not `check-ignore`.
    literal_pathspec_args = ["--no-literal-pathspecs"] if verb == "check-ignore" else []
    try:
        cp = subprocess.run(
            # `--no-optional-locks` precedes `-C` and the verb (CR-01): it is a global git option,
            # not a subcommand flag. `-c` must precede the verb. The verb allowlist check above
            # stays exactly where it was: this bounds what an allowlisted verb can do, it does not
            # widen what may be requested.
            [
                "git",
                "--no-optional-locks",
                *literal_pathspec_args,
                "-C",
                str(repository_root),
                *config_args,
                verb,
                *args,
            ],
            capture_output=True,
            check=False,
            env=_git_env(),
            timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
        )
    except (subprocess.TimeoutExpired, OSError, ValueError) as exc:
        # IN-05 / GC-IN-01: a timeout, a missing git binary, or a ValueError (measured: a NUL
        # byte in a path argv reaches CPython's own process-creation layer and raises
        # "ValueError: embedded null character" before any child process starts) must become a
        # named provider_error at each resolver's own call site, never an exception escaping
        # this function's contract.
        return 128, b"", f"{type(exc).__name__}: {exc}"
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")


def repository_root_confirmed(repository_root: Path) -> bool:
    """Defence in depth behind `ALLOWED_GIT_ENV_NAMES`: asks the child git where it actually is
    and refuses to proceed unless it names the root this call was made with."""
    rc, out, _err = _run_git("rev-parse", "--show-toplevel", repository_root=repository_root)
    if rc != 0:
        return False
    reported = out.decode("utf-8", errors="replace").strip()
    if not reported:
        return False
    try:
        return Path(reported).resolve() == Path(repository_root).resolve()
    except OSError:
        return False


def resolve_head_commit(*, repository_root: Path) -> dict:
    """`rev-parse HEAD`, validated through `_require_object_name` before it is ever returned, so
    a garbage stdout can never become a recorded identity."""
    result: dict = {"commit": None, "provider_error": None}
    rc, out, _err = _run_git("rev-parse", "HEAD", repository_root=repository_root)
    if rc != 0:
        result["provider_error"] = COMMIT_RESOLUTION_FAILED
        return result
    candidate = out.decode("utf-8", errors="replace").strip()
    try:
        result["commit"] = _require_object_name(candidate)
    except MalformedObjectNameError:
        result["provider_error"] = COMMIT_RESOLUTION_FAILED
    return result


def resolve_branch(*, repository_root: Path) -> dict:
    """`rev-parse --abbrev-ref HEAD`."""
    result: dict = {"branch": None, "provider_error": None}
    rc, out, _err = _run_git(
        "rev-parse", "--abbrev-ref", "HEAD", repository_root=repository_root
    )
    if rc != 0:
        result["provider_error"] = BRANCH_RESOLUTION_FAILED
        return result
    branch = out.decode("utf-8", errors="replace").strip()
    if not branch:
        result["provider_error"] = BRANCH_RESOLUTION_FAILED
        return result
    result["branch"] = branch
    return result


def resolve_latest_tag(*, repository_root: Path) -> dict:
    """`describe --tags --abbrev=0` -- D15-18's reachable-from-HEAD reading, not
    `tag --sort=-creatordate`'s most-recently-created-anywhere reading. `tag_command` records the
    literal command that produced `latest_tag`, so the record is self-describing rather than
    relying on prose. A repository with no reachable tag exits non-zero with git's own
    "No names found" / "cannot describe" stderr text -- that is `latest_tag: None` with
    `provider_error: None`, not a failure; any other non-zero exit is a genuine
    TAG_RESOLUTION_FAILED."""
    result: dict = {"latest_tag": None, "tag_command": _TAG_COMMAND, "provider_error": None}
    rc, out, err = _run_git("describe", "--tags", "--abbrev=0", repository_root=repository_root)
    if rc == 0:
        tag = out.decode("utf-8", errors="replace").strip()
        result["latest_tag"] = tag or None
        return result
    if any(marker in err for marker in _NO_TAG_STDERR_MARKERS):
        return result
    result["provider_error"] = TAG_RESOLUTION_FAILED
    return result


def resolve_dirty_paths(*, repository_root: Path) -> dict:
    """`status --porcelain --untracked-files=normal --ignore-submodules=none` with no path
    argument. `--untracked-files=normal` and `--ignore-submodules=none` are passed explicitly
    (WR-06) so repository or user configuration (`status.showUntrackedFiles`, etc.) cannot change
    what is counted. `dirty_path_count_raw` is the authoritative figure (see the plan's
    `<verification>` block for the recorded rationale); `dirty_path_count_filtered` excludes every
    porcelain entry `is_scratch_porcelain_entry` matches. Both numbers and the exact exclusion
    patterns are always emitted, so a reader can tell what was *not* included in the filtered
    figure. WR-05: on failure, both counts stay `None` -- never `0`, which would read as a
    measured clean repository."""
    result: dict = {
        "dirty_paths": (),
        "dirty_path_count_raw": None,
        "dirty_path_count_filtered": None,
        "dirty_path_count_unit": DIRTY_PATH_COUNT_UNIT,
        "filtered_path_patterns": SCRATCH_PATH_PATTERNS,
        "authoritative_dirty_path_count_field": "dirty_path_count_raw",
        "provider_error": None,
    }
    rc, out, _err = _run_git(
        "status",
        "--porcelain",
        "--untracked-files=normal",
        "--ignore-submodules=none",
        repository_root=repository_root,
    )
    if rc != 0:
        result["provider_error"] = STATUS_RESOLUTION_FAILED
        return result
    lines = tuple(line for line in out.decode("utf-8", errors="replace").splitlines() if line)
    result["dirty_paths"] = lines
    result["dirty_path_count_raw"] = len(lines)
    filtered = tuple(line for line in lines if not is_scratch_porcelain_entry(line))
    result["dirty_path_count_filtered"] = len(filtered)
    return result


def _check_ignore_state(path: str, *, repository_root: Path) -> str:
    """`check-ignore`'s three-way exit code, isolated in its own wrapper (15-RESEARCH.md
    Pitfall 2 -- the single most likely first-run defect in this phase). Exit 0 means the path is
    ignored; exit 1 means it is NOT ignored -- a normal negative result, not a subprocess failure;
    exit >= 2 means the read itself failed. A generic `if rc != 0: return error` must never reach
    this verb, or every non-ignored path silently reports as unreadable."""
    rc, _out, _err = _run_git("check-ignore", "--", path, repository_root=repository_root)
    if rc == 0:
        return "ignored"
    if rc == 1:
        return "not_ignored"
    return "read_failed"


def path_git_state(path: str, *, repository_root: Path) -> dict:
    """The classifier's input producer, built from three calls: `ls-files --error-unmatch --
    <path>` (tracked), `status --porcelain -- <path>` (modified), `check-ignore -- <path>`
    (ignored). `exists` comes from a plain filesystem check, never from git -- `git status
    --porcelain` returns empty output at exit 0 for a nonexistent path exactly as it does for a
    clean tracked one, so git alone cannot answer existence.

    WR-08: `path` is refused, with zero git calls, if it is empty, not a `str`, absolute, or
    escapes the repository root via a `..` segment (`PATH_NOT_REPOSITORY_RELATIVE`); then the
    repository root itself must be confirmed (`REPOSITORY_CONFINEMENT_FAILED`) before any other
    call -- this function previously ran three git calls with no confinement check at all, so a
    root that was actually a non-repository directory inside another repository silently read the
    enclosing repository. WR-07: once `exists` is measured, a directory path is refused
    (`PATH_IS_DIRECTORY`) rather than read as a single tracked/modified/ignored unit -- `ls-files
    --error-unmatch` succeeds for a directory if any file beneath it is tracked, so a
    partially-tracked directory has no single git state to report.

    GC-WR-02 prerequisite: `"path"` echoes the exact `path` argument on every return, refusals
    included, so a caller can bind this git state to the path it was measured for -- the result
    previously carried no field naming what it described."""
    result: dict = {
        "path": path,
        "exists": None,
        "tracked": None,
        "modified": None,
        "ignored": None,
        "provider_error": None,
    }
    if not _path_is_repository_relative(path):
        result["provider_error"] = PATH_NOT_REPOSITORY_RELATIVE
        return result

    if not repository_root_confirmed(repository_root):
        result["provider_error"] = REPOSITORY_CONFINEMENT_FAILED
        return result

    result["exists"] = (Path(repository_root) / path).exists()
    if (Path(repository_root) / path).is_dir():
        result["provider_error"] = PATH_IS_DIRECTORY
        return result

    tracked_rc, _tracked_out, _tracked_err = _run_git(
        "ls-files", "--error-unmatch", "--", path, repository_root=repository_root
    )
    if tracked_rc >= 2:
        result["provider_error"] = PATH_STATE_READ_FAILED
        return result
    result["tracked"] = tracked_rc == 0

    status_rc, status_out, _status_err = _run_git(
        "status", "--porcelain", "--", path, repository_root=repository_root
    )
    if status_rc != 0:
        result["provider_error"] = STATUS_RESOLUTION_FAILED
        return result
    result["modified"] = bool(status_out.decode("utf-8", errors="replace").strip())

    ignore_state = _check_ignore_state(path, repository_root=repository_root)
    if ignore_state == "read_failed":
        result["provider_error"] = PATH_STATE_READ_FAILED
        return result
    result["ignored"] = ignore_state == "ignored"

    return result


def read_blob_bytes_at(commit: str, path: str, *, repository_root: Path) -> bytes | None:
    """Read the raw bytes of the blob committed at `<commit>:<path>`, or `None` when absent or
    unreadable. Copied exactly from `stream_git_object_provider.py:307`'s body: `commit` is
    validated by `_require_object_name` before it reaches `_run_git`'s argv, and the whole
    `<commit>:<path>` argument is placed after a `--` separator so a path beginning with `-`
    cannot be read as an option either. Reuses the already-allowlisted `cat-file blob --` shape;
    no new `show` verb is added."""
    try:
        _require_object_name(commit)
    except MalformedObjectNameError:
        return None

    if not repository_root_confirmed(repository_root):
        return None

    spec = f"{commit}:{path}"
    exists_rc, _exists_out, _exists_err = _run_git(
        "cat-file", "-e", "--", spec, repository_root=repository_root
    )
    if exists_rc != 0:
        return None

    blob_rc, blob_out, _blob_err = _run_git(
        "cat-file", "blob", "--", spec, repository_root=repository_root
    )
    if blob_rc != 0:
        return None

    return blob_out


def resolve_repository_identity(*, repository_root: Path, recorded_pin: str | None = None) -> dict:
    """Compose the whole-repository identity AUTH-01 requires: the confinement check first --
    returning `REPOSITORY_CONFINEMENT_FAILED` before any other call if it fails -- then the four
    resolvers above, plus `recorded_pin` and `commit_drift_from_pin`.

    `commit_drift_from_pin` is computed from the two live values every call -- never a literal --
    and is `None`, not `False`, whenever either side is unmeasured (WR-05): a `False` there would
    read as "confirmed no drift" rather than "drift was never checked". D15-04: EMS commit drift
    is resolved, recorded, and flagged, never refused and never silently substituted.

    WR-05: every sub-resolver's `provider_error` is collected, in resolver order, and joined with
    `"; "` -- not only the first, which would mask every later failure."""
    result: dict = {
        "commit": None,
        "branch": None,
        "latest_tag": None,
        "tag_command": _TAG_COMMAND,
        "dirty_paths": (),
        "dirty_path_count_raw": None,
        "dirty_path_count_filtered": None,
        "dirty_path_count_unit": DIRTY_PATH_COUNT_UNIT,
        "filtered_path_patterns": SCRATCH_PATH_PATTERNS,
        "authoritative_dirty_path_count_field": "dirty_path_count_raw",
        "recorded_pin": recorded_pin,
        "commit_drift_from_pin": None,
        "provider_error": None,
    }

    if not repository_root_confirmed(repository_root):
        result["provider_error"] = REPOSITORY_CONFINEMENT_FAILED
        return result

    commit_resolution = resolve_head_commit(repository_root=repository_root)
    branch_resolution = resolve_branch(repository_root=repository_root)
    tag_resolution = resolve_latest_tag(repository_root=repository_root)
    dirty_resolution = resolve_dirty_paths(repository_root=repository_root)

    result["commit"] = commit_resolution["commit"]
    result["branch"] = branch_resolution["branch"]
    result["latest_tag"] = tag_resolution["latest_tag"]
    result["tag_command"] = tag_resolution["tag_command"]
    result["dirty_paths"] = dirty_resolution["dirty_paths"]
    result["dirty_path_count_raw"] = dirty_resolution["dirty_path_count_raw"]
    result["dirty_path_count_filtered"] = dirty_resolution["dirty_path_count_filtered"]
    result["filtered_path_patterns"] = dirty_resolution["filtered_path_patterns"]
    result["authoritative_dirty_path_count_field"] = dirty_resolution[
        "authoritative_dirty_path_count_field"
    ]

    resolved_commit = commit_resolution["commit"]
    if resolved_commit is not None and recorded_pin is not None:
        result["commit_drift_from_pin"] = resolved_commit != recorded_pin

    all_sub_resolutions = (commit_resolution, branch_resolution, tag_resolution, dirty_resolution)
    sub_resolver_errors = [
        sub_resolution["provider_error"]
        for sub_resolution in all_sub_resolutions
        if sub_resolution["provider_error"] is not None
    ]
    if sub_resolver_errors:
        result["provider_error"] = "; ".join(sub_resolver_errors)

    return result
