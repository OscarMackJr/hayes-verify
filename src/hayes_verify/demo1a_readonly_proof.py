"""Three independent evidence layers that this branch never incorporated `origin/main` (RECON-02).

Phase 20 classifies public `origin/main` (`ee9aa25545`) by reading committed objects. RECON-02 is
the named check that the read really was read-only and that this branch's history holds no
`origin/main`-only commit. D20-15 fixes the shape: three layers of different strength, each saying
what it covers, beside a written disclosure of what none of them can prove.

**Layer 1, STRONG -- the merge base and reachability.** The merge base of HEAD and the pinned
origin commit is still the pinned merge base, and none of the origin-only commits is an ancestor of
HEAD. The origin-only set is walked from committed commit objects through `demo1a_git_reader`, and
a test cross-checks it against `git rev-list` run from test code. Covers a merge of an origin-only
commit and a fast-forward onto one. It does **not** cover cherry-pick: a cherry-picked change
arrives as a new commit with a new object id, so reachability says nothing about it.

**Layer 2, REF -- the ref and its newest reflog entry (D20-13).** `refs/remotes/origin/main` still
resolves to the pinned commit, and the ref's newest reflog entry is still the 2026-08-27 fetch that
put it there. Covers a fetch that moved `origin/main`. Sibling worktrees share this ref, so a fetch
from any of them turns this layer red -- which is the layer doing its job while v4.0 forbids
fetching. A later, legitimately authorised fetch supersedes the pin by a dated record, never by a
silent edit.

**Layer 3, MODERATE -- the HEAD reflog.** No HEAD reflog entry carries the pinned origin commit or
an origin-only commit in its old or new field; no entry's message carries a ten-character
abbreviation of one; no entry's subject equals an origin-only commit's subject; and every movement
entry naming `origin main` ends at or before the merge base. Covers a checkout of an origin-only
commit, a cherry-pick whose subject was not edited, and a pull or merge of `origin main` beyond the
merge base.

**Correction to `20-RESEARCH.md` Pitfall 3.** `git cherry-pick` writes a reflog entry whose message
is `cherry-pick: <subject>` -- the source commit's subject line, not its object id. The moderate
layer therefore compares entry subjects against origin-only subjects, and cherry-pick coverage is
attributed to this layer alone. The strong layer never claims it.

**The five cases these layers cannot prove, disclosed rather than buried:**

    - `FETCH_THAT_MOVED_NO_REF` -- a fetch whose objects arrived but moved no ref leaves no ref
      value and no reflog entry to compare.
    - `OPERATION_PERFORMED_AND_REVERTED_IN_ANOTHER_CLONE` -- every layer here reads this
      repository. Another clone's history is not visible from it.
    - `REFLOG_EXPIRY_OR_DELETION` -- reflogs expire (`gc.reflogExpire`, 90 days by default) and can
      be deleted. Layers 2 and 3 then go red rather than passing vacuously, but an entry that has
      already expired cannot be read back.
    - `PUSH_IS_A_REMOTE_SIDE_FACT` -- whether anything was pushed is a fact about the remote, not
      about any file under this repository's git directory.
    - `CHERRY_PICK_WITH_AN_EDITED_SUBJECT_OR_NO_COMMIT` -- a cherry-pick whose subject was edited,
      or one applied with `--no-commit` and then committed under a fresh message, matches neither
      the sha fields nor the subject comparison.

**Reflogs are read as plain files, never through a git verb (D20-14).** `demo1a_git_reader`'s
allowlist is pinned `==` `{cat-file, rev-parse, for-each-ref, merge-base}`, and this module adds
nothing to it: `read_reflog` opens `<git-dir>/logs/HEAD` and
`<git-common-dir>/logs/refs/remotes/origin/main` with Python file I/O. `resolve_git_dirs` resolves
both directories, so a linked worktree reads its own HEAD reflog and the shared ref's common
reflog.

**This module never writes.** It imports no network module and no `subprocess`; it reaches a
subprocess only through `hayes_verify.demo1a_git_reader`, whose every invocation is a read-only
verb carrying `--no-optional-locks`. No reflog identity -- no name, no email -- is parsed out of a
reflog line or returned by anything here.

**No count of in-bounds movements is ever recorded.** The moderate layer counts only violations.
A count of the conforming `pull --ff-only origin main` entries would move on reflog expiry and turn
a healthy record red for a reason that is not a finding.

Enforcing tests: `tests/test_demo1a_readonly_proof.py`, named layer by layer in
`LAYER_ENFORCING_TESTS`. Reproduction is always `./.venv/Scripts/python.exe` (T-1-28): a sibling
worktree shadows `hayes_verify` on the system interpreter.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path
from typing import Final

from hayes_verify.demo1a_git_reader import (
    GitReadError,
    is_ancestor,
    merge_base,
    read_commit,
    resolve_git_dirs,
    resolve_head_commit,
    resolve_ref,
)

# ---------------------------------------------------------------------------------------------
# A. Pins and vocabulary.
# ---------------------------------------------------------------------------------------------

# The full ref name, never a shorthand: `demo1a_git_reader` refuses anything outside `refs/`.
ORIGIN_MAIN_REF: Final[str] = "refs/remotes/origin/main"

# Measured on 2026-09-15 by walking committed commit objects, and cross-checked against
# `git rev-list c10105fd7f..ee9aa25545` from test code. A measurement, never a target: a build that
# disagrees with it is reporting a defect in the walk or a moved pin, not a reason to edit this.
ORIGIN_ONLY_COMMIT_COUNT: Final[int] = 83

# The reflog entry that put `refs/remotes/origin/main` where it is (D20-13). Read verbatim from
# `.git/logs/refs/remotes/origin/main`'s last line; `1787850572 -0400` is 2026-08-27 13:09:32 -0400.
# No identity field is pinned, because no identity field is ever parsed.
PINNED_ORIGIN_MAIN_NEWEST_REFLOG: Final[dict[str, str]] = {
    "old": "19e7188c12dd888fa7646d6032abdf4e2bd20620",
    "new": "ee9aa255451591e1e64c611b2ffbcb6e60e43ede",
    "timestamp": "1787850572 -0400",
    "message": "fetch origin main: fast-forward",
}

# A reflog message's first word, for entries that move HEAD from one commit to another. A `commit:`
# entry is not a movement: it records work done here, and three of this repository's own commit
# subjects mention `origin/main` without any of them being a movement onto it.
HISTORY_MOVEMENT_KINDS: Final[tuple[str, ...]] = (
    "checkout",
    "merge",
    "pull",
    "rebase",
    "reset",
    "cherry-pick",
    "switch",
)

# How git spells the remote branch in a reflog message: `pull origin main: ...` from the command
# line, `origin/main` from a checkout or a merge.
ORIGIN_MAIN_NAMES: Final[tuple[str, ...]] = ("origin/main", "origin main")

# git's default `core.abbrev` output width for a modern repository of this size. The message scan
# looks for an abbreviation of this length; the old/new field scan compares full ids.
ABBREVIATION_LENGTH: Final[int] = 10

LAYERS: Final[tuple[str, ...]] = ("STRONG", "REF", "MODERATE")

# What each layer covers, stated as codes so a test can assert that the strong layer never claims
# cherry-pick coverage rather than reading prose for it.
LAYER_COVERAGE: Final[dict[str, tuple[str, ...]]] = {
    "STRONG": (
        "MERGE_OF_AN_ORIGIN_ONLY_COMMIT",
        "FAST_FORWARD_TO_AN_ORIGIN_ONLY_COMMIT",
    ),
    "REF": ("FETCH_THAT_MOVED_ORIGIN_MAIN",),
    "MODERATE": (
        "CHECKOUT_OF_AN_ORIGIN_ONLY_COMMIT",
        "CHERRY_PICK_WITH_AN_UNEDITED_SUBJECT",
        "PULL_OR_MERGE_OF_ORIGIN_MAIN_BEYOND_THE_MERGE_BASE",
    ),
}

# The five cases no layer above covers, in the order the module docstring argues them.
UNPROVABLE_BY_THESE_LAYERS: Final[tuple[str, ...]] = (
    "FETCH_THAT_MOVED_NO_REF",
    "OPERATION_PERFORMED_AND_REVERTED_IN_ANOTHER_CLONE",
    "REFLOG_EXPIRY_OR_DELETION",
    "PUSH_IS_A_REMOTE_SIDE_FACT",
    "CHERRY_PICK_WITH_AN_EDITED_SUBJECT_OR_NO_COMMIT",
)

_TEST_FILE: Final[str] = "tests/test_demo1a_readonly_proof.py"

_STRONG_TESTS: Final[tuple[str, ...]] = (
    "test_the_merge_base_with_origin_main_is_still_the_pinned_commit",
    "test_no_origin_main_only_commit_is_reachable_from_head",
    "test_the_origin_only_walk_agrees_with_git_rev_list",
    # Shortened from the plan's spelling of this name: the plan's form is 103 characters, which
    # puts its own `def` line at 108 columns, and this repository's line-length regression gate
    # pins its exemption classes by exact identity (16 single-token carve-outs, 3 irreducible
    # signatures). Widening a pinned exemption set to admit a test name is the wrong trade.
    "test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge",
)

_REF_TESTS: Final[tuple[str, ...]] = (
    "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
    "test_the_ref_layer_goes_red_when_the_ref_moves",
    "test_the_ref_layer_goes_red_when_its_reflog_is_missing",
)

_MODERATE_TESTS: Final[tuple[str, ...]] = (
    "test_no_head_reflog_entry_names_origin_main_or_an_origin_only_commit",
    "test_every_head_reflog_movement_naming_origin_main_ends_at_or_before_the_merge_base",
    "test_the_moderate_layer_goes_red_on_a_checkout_of_an_origin_only_commit",
    "test_the_moderate_layer_goes_red_on_a_cherry_pick_with_an_unedited_subject",
    "test_the_moderate_layer_goes_red_on_a_pull_of_origin_main_beyond_the_merge_base",
    "test_a_pull_ending_exactly_at_the_merge_base_holds",
    "test_the_moderate_layer_goes_red_when_the_head_reflog_is_missing",
)

# Every string here must name a top-level test function actually defined in `_TEST_FILE`. Plan
# 20-03 Task 2's `test_every_layer_names_only_defined_enforcing_tests` checks that with `ast`, so a
# renamed or deleted test cannot leave a dangling citation behind in the committed record.
LAYER_ENFORCING_TESTS: Final[dict[str, tuple[str, ...]]] = {
    "STRONG": tuple(f"{_TEST_FILE}::{name}" for name in _STRONG_TESTS),
    "REF": tuple(f"{_TEST_FILE}::{name}" for name in _REF_TESTS),
    "MODERATE": tuple(f"{_TEST_FILE}::{name}" for name in _MODERATE_TESTS),
}

# The one non-null `reason` any layer can carry. Absence of a reflog is a red, never a pass.
REFLOG_UNAVAILABLE: Final[str] = "REFLOG_UNAVAILABLE"

_OBJECT_NAME_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-f]{40}$")
_TIMEZONE_RE: Final[re.Pattern[str]] = re.compile(r"^[+-][0-9]{4}$")

# `<old> SP <new> SP <name> SP <<email>> SP <epoch> SP <tz>` -- six fields at minimum, and the name
# may itself contain spaces, which is why the timestamp is taken from the end rather than by index.
_MINIMUM_HEAD_FIELDS: Final[int] = 6


class ReflogUnavailableError(RuntimeError):
    """Raised when a reflog file a layer needs is missing or unreadable.

    Never swallowed into a pass: the layer that catches it reports `holds` False with reason
    `REFLOG_UNAVAILABLE`. A deleted reflog is exactly the state an operation-then-cleanup would
    leave behind, so treating absence as evidence of innocence would invert the check.
    """


class ReadOnlyProofRefusedError(ValueError):
    """Raised when a reflog line cannot be parsed at all.

    A partially parsed reflog would silently drop entries from the moderate layer's scan while
    every count stayed at zero -- a green result measured over fewer lines than the file holds.
    """


# ---------------------------------------------------------------------------------------------
# B. Reflog parsing. Pure: no git verb, no subprocess, no identity field.
# ---------------------------------------------------------------------------------------------


def parse_reflog_line(line: str) -> dict:
    """Parse one reflog line into `{"old", "new", "timestamp", "message"}`.

    The identity fields between the two object names and the timestamp are deliberately not
    returned: no reflog name or email may enter the tracked record (T-20-30), and the simplest
    guarantee of that is a parser that never produces one.

    **A line carrying no tab is a valid entry whose message is empty, not a malformed line.** git's
    own `log_ref_write_fd` appends the tab separator only when the message is non-empty, so any ref
    update made without a reason -- an `update-ref` or a `symbolic-ref` with no `-m`, a fetch that
    records none -- writes a line that ends at the timezone. Refusing that shape made every caller
    reading this repository's real reflog raise the moment the first such entry appeared, which is
    what deferred item 4 of Phase 24 records. The three other refusals below are unchanged: a
    header short of `_MINIMUM_HEAD_FIELDS`, an object name that is not 40 hex, and a trailing pair
    that is not an epoch and a timezone each still raise, and no refusal code was added or removed.

    Enforced by, in `tests/test_demo1a_readonly_proof.py`:
    `::test_a_message_less_ref_update_writes_a_tab_less_line`, built from a real message-less
    `update-ref` in a throwaway repository rather than from a typed string, so the fixture cannot
    drift from what git writes; its companion `::test_a_ref_update_with_a_reason_writes_the_tab`;
    and the refusal leg `::test_a_malformed_reflog_line_is_refused`, which drives each of the
    three surviving refusals separately.
    """
    # No `if not tab` refusal: an empty message is git's own encoding of "no reason given", and
    # `partition` already yields `""` for it. Everything the parser returns is taken from `head`.
    head, _tab, message = line.partition("\t")
    fields = head.split(" ")
    if len(fields) < _MINIMUM_HEAD_FIELDS:
        raise ReadOnlyProofRefusedError(
            f"REFLOG_LINE_MALFORMED: {len(fields)} header fields, "
            f"{_MINIMUM_HEAD_FIELDS} required: {line!r}"
        )
    old, new = fields[0], fields[1]
    for candidate in (old, new):
        if not _OBJECT_NAME_RE.fullmatch(candidate):
            raise ReadOnlyProofRefusedError(
                f"REFLOG_LINE_MALFORMED: {candidate!r} is not a 40-hex object name: {line!r}"
            )
    epoch, timezone = fields[-2], fields[-1]
    if not epoch.isdigit() or not _TIMEZONE_RE.fullmatch(timezone):
        raise ReadOnlyProofRefusedError(
            f"REFLOG_LINE_MALFORMED: {epoch!r} {timezone!r} is not a timestamp: {line!r}"
        )
    return {"old": old, "new": new, "timestamp": f"{epoch} {timezone}", "message": message}


def read_reflog(path: Path) -> tuple[dict, ...]:
    """Read a reflog file and parse every non-empty line, in file order.

    Raw bytes decoded with replacement, because a reflog message carries whatever the author of the
    commit wrote and a decode error must not be able to hide an entry. A missing file raises
    `ReflogUnavailableError` rather than returning an empty tuple: "no entries" and "no file" are
    different facts and only one of them is a readable reflog.
    """
    path = Path(path)
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise ReflogUnavailableError(f"{REFLOG_UNAVAILABLE}: {path}: {exc}") from exc
    text = raw.decode("utf-8", errors="replace")
    entries: list[dict] = []
    for line in text.split("\n"):
        stripped = line.removesuffix("\r")
        if not stripped:
            continue
        entries.append(parse_reflog_line(stripped))
    return tuple(entries)


def message_kind(message: str) -> str:
    """A reflog message's first word, before the first space or colon.

    `fetch origin main: fast-forward` gives `fetch`; `cherry-pick: <subject>` gives `cherry-pick`;
    `commit (initial): ...` gives `commit`.
    """
    for index, character in enumerate(message):
        if character in " :":
            return message[:index]
    return message


def message_subject(message: str) -> str:
    """The text after a reflog message's first `: `, or the empty string when there is none.

    This is where a cherry-pick puts the source commit's subject line -- the only field in the
    entry that names the cherry-picked commit at all, since the new commit's own object id is
    unrelated to the source's.
    """
    _kind, separator, subject = message.partition(": ")
    return subject if separator else ""


# ---------------------------------------------------------------------------------------------
# C. The origin-only set, walked from committed commit objects.
# ---------------------------------------------------------------------------------------------


def _walk_origin_only(
    *, repository_root: Path, origin_commit: str, merge_base_commit: str
) -> dict[str, str]:
    """Map every commit reachable from `origin_commit` but not an ancestor of `merge_base_commit`
    to its own subject line.

    A visited set, an explicit stack and `merge-base --is-ancestor` as the boundary test: the same
    set `git rev-list <merge-base>..<origin>` reports, computed here from `cat-file commit` parent
    headers so the walk is the reader's four verbs and nothing else. The subject is carried out of
    the same `read_commit` call that supplies the parents, so the moderate layer's subject
    comparison costs no second pass over the history.
    """
    found: dict[str, str] = {}
    seen: set[str] = set()
    stack: list[str] = [origin_commit]
    while stack:
        commit = stack.pop()
        if commit in seen:
            continue
        seen.add(commit)
        if is_ancestor(commit, merge_base_commit, repository_root=repository_root):
            continue
        details = read_commit(commit, repository_root=repository_root)
        found[commit] = details["subject"]
        stack.extend(details["parents"])
    return found


def origin_only_commits(
    *, repository_root: Path, origin_commit: str, merge_base_commit: str
) -> tuple[str, ...]:
    """The origin-only commit ids, sorted, so two runs produce the same tuple."""
    return tuple(
        sorted(
            _walk_origin_only(
                repository_root=repository_root,
                origin_commit=origin_commit,
                merge_base_commit=merge_base_commit,
            )
        )
    )


# ---------------------------------------------------------------------------------------------
# D. The three layers.
# ---------------------------------------------------------------------------------------------


def _layer(name: str, *, holds: bool, reason: str | None, facts: dict) -> dict:
    return {
        "layer": name,
        "holds": holds,
        "reason": reason,
        "covers": list(LAYER_COVERAGE[name]),
        "facts": facts,
        "enforcing_tests": list(LAYER_ENFORCING_TESTS[name]),
    }


def strong_layer(
    *,
    repository_root: Path,
    head_commit: str,
    origin_commit: str,
    merge_base_commit: str,
    origin_only: tuple[str, ...],
) -> dict:
    """The merge base is still the pinned one, and no origin-only commit is an ancestor of HEAD.

    Both facts are measured, not one derived from the other. Merge-base equality does imply the
    reachability count is zero, but a record that stated only the implication would be a
    restatement of one measurement rather than two, and the second is what a future reader can
    check independently.
    """
    measured_base = merge_base(head_commit, origin_commit, repository_root=repository_root)
    reachable = sum(
        1
        for commit in origin_only
        if is_ancestor(commit, head_commit, repository_root=repository_root)
    )
    holds = measured_base == merge_base_commit and reachable == 0
    return _layer(
        "STRONG",
        holds=holds,
        reason=None,
        facts={
            "merge_base_of_head_and_origin": measured_base,
            "origin_only_commits_reachable_from_head": reachable,
        },
    )


def ref_layer(
    *,
    repository_root: Path,
    reflog_path: Path,
    origin_ref: str,
    origin_commit: str,
    pinned_newest: dict,
) -> dict:
    """The ref still resolves to the pinned commit, and its newest reflog entry is the pinned fetch.

    The newest entry is the file's **last line**, not the entry with the largest timestamp. git
    appends, and a clock that stepped backwards between two operations would otherwise let an older
    operation present itself as the most recent one.
    """
    ref_value = resolve_ref(origin_ref, repository_root=repository_root)
    try:
        entries = read_reflog(reflog_path)
    except ReflogUnavailableError:
        entries = ()
        unavailable = True
    else:
        unavailable = not entries
    if unavailable:
        return _layer(
            "REF",
            holds=False,
            reason=REFLOG_UNAVAILABLE,
            facts={"ref_value": ref_value, "newest_reflog_entry": None},
        )
    newest = entries[-1]
    holds = ref_value == origin_commit and all(
        newest.get(key) == value for key, value in pinned_newest.items()
    )
    return _layer(
        "REF",
        holds=holds,
        reason=None,
        facts={"ref_value": ref_value, "newest_reflog_entry": dict(newest)},
    )


def moderate_layer(
    *,
    head_reflog_path: Path,
    origin_commit: str,
    origin_only: tuple[str, ...],
    origin_only_subjects: frozenset[str],
    ends_at_or_before_merge_base: Callable[[str], bool],
) -> dict:
    """No HEAD reflog entry names the origin commits, and no movement onto `origin main` goes past
    the merge base.

    Four counted facts, all of which must be zero, and the reflog must have been readable. Only
    violations are counted: a count of the conforming movements would drop when reflog entries
    expire, turning a healthy record red for a reason that is not a finding.
    """
    try:
        entries = read_reflog(head_reflog_path)
    except ReflogUnavailableError:
        return _layer(
            "MODERATE",
            holds=False,
            reason=REFLOG_UNAVAILABLE,
            facts={
                "sha_field_hits": 0,
                "message_abbreviation_hits": 0,
                "subject_hits": 0,
                "origin_main_movements_beyond_merge_base": 0,
            },
        )
    watched = frozenset({origin_commit, *origin_only})
    abbreviations = frozenset(commit[:ABBREVIATION_LENGTH] for commit in watched)
    sha_field_hits = 0
    message_abbreviation_hits = 0
    subject_hits = 0
    movements_beyond = 0
    for entry in entries:
        message = entry["message"]
        if entry["old"] in watched or entry["new"] in watched:
            sha_field_hits += 1
        if any(abbreviation in message for abbreviation in abbreviations):
            message_abbreviation_hits += 1
        if message_subject(message) in origin_only_subjects:
            subject_hits += 1
        # The ancestry call is last on purpose: `and` short-circuits, so the only entries that
        # cost a git invocation are the movement entries that actually name `origin main`.
        if (
            message_kind(message) in HISTORY_MOVEMENT_KINDS
            and any(name in message for name in ORIGIN_MAIN_NAMES)
            and not ends_at_or_before_merge_base(entry["new"])
        ):
            movements_beyond += 1
    facts = {
        "sha_field_hits": sha_field_hits,
        "message_abbreviation_hits": message_abbreviation_hits,
        "subject_hits": subject_hits,
        "origin_main_movements_beyond_merge_base": movements_beyond,
    }
    return _layer(
        "MODERATE",
        holds=not any(facts.values()),
        reason=None,
        facts=facts,
    )


# ---------------------------------------------------------------------------------------------
# E. The proof block.
# ---------------------------------------------------------------------------------------------


def build_read_only_proof(
    *, repository_root: Path, origin_commit: str, merge_base_commit: str
) -> dict:
    """Assemble the three layers, in `LAYERS` order, with the unprovable list beside them.

    Every input is resolved here rather than passed in, so the block in the record describes the
    repository it was built against and not an argument a caller chose.
    """
    repository_root = Path(repository_root)
    head_commit = resolve_head_commit(repository_root=repository_root)
    dirs = resolve_git_dirs(repository_root=repository_root)
    # HEAD's reflog is per-worktree; the shared ref's reflog lives in the common directory.
    head_reflog_path = Path(dirs["git_dir"]) / "logs" / "HEAD"
    origin_reflog_path = Path(dirs["git_common_dir"]) / "logs" / ORIGIN_MAIN_REF

    walked = _walk_origin_only(
        repository_root=repository_root,
        origin_commit=origin_commit,
        merge_base_commit=merge_base_commit,
    )
    origin_only = tuple(sorted(walked))
    origin_only_subjects = frozenset(
        subject for subject in walked.values() if subject
    )

    def _ends_at_or_before_merge_base(commit: str) -> bool:
        """Fail closed: an object name that cannot be resolved counts as beyond the merge base.

        A movement entry whose target has been garbage collected is not evidence that the movement
        stayed in bounds, and treating an unreadable target as in-bounds would let exactly the
        operation this layer looks for disappear behind a `gc`.
        """
        if commit == merge_base_commit:
            return True
        try:
            return is_ancestor(commit, merge_base_commit, repository_root=repository_root)
        except GitReadError:
            return False

    layers = [
        strong_layer(
            repository_root=repository_root,
            head_commit=head_commit,
            origin_commit=origin_commit,
            merge_base_commit=merge_base_commit,
            origin_only=origin_only,
        ),
        ref_layer(
            repository_root=repository_root,
            reflog_path=origin_reflog_path,
            origin_ref=ORIGIN_MAIN_REF,
            origin_commit=origin_commit,
            pinned_newest=PINNED_ORIGIN_MAIN_NEWEST_REFLOG,
        ),
        moderate_layer(
            head_reflog_path=head_reflog_path,
            origin_commit=origin_commit,
            origin_only=origin_only,
            origin_only_subjects=origin_only_subjects,
            ends_at_or_before_merge_base=_ends_at_or_before_merge_base,
        ),
    ]
    return {
        "layers": layers,
        "all_layers_hold": all(layer["holds"] for layer in layers),
        "origin_only_commit_count": len(origin_only),
        "unprovable": list(UNPROVABLE_BY_THESE_LAYERS),
    }
