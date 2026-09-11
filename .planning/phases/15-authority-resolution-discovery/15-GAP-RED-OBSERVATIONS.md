# Phase 15 Gap-Closure RED Observations

## Why this document exists

Following `15-RED-OBSERVATIONS.md`'s precedent (Phase 15 Plan 03's RED-first capture for
`eligibility_authority_admission`), this document records the verbatim, observed-failing output of
every regression test written across the gap-closure plans `15-10`..`15-17`. Repository override 7
requires that "every regression test is observed FAILING against the unfixed code before the fix,
recorded verbatim with its command," and that a selector must be verified to actually select the
intended test -- an exit code alone, without a matching "N failed" line, is not evidence. Each
plan appends its own numbered heading below; no plan edits another plan's section.

---

## Plan 15-10

### Task 1 — CR-01 / WR-13 / WR-07 (pathspec) / WR-14 (locale) / IN-05

**Command** (the plan's literal `-k` selector, confirmed to select exactly the six intended tests
— `6 failed, 10 deselected`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py --basetemp=.pytest-temp -k "writes_the_index or optional_locks or fenced_behind or pathspec or c_locale or timeout_or_missing"
```

**A measurement note on `test_no_reader_call_writes_the_index_of_the_repository_it_reads`, taken
before this RED capture:** the first version of this test (scratch repository with no explicit
`core.autocrlf`) passed *unexpectedly* against the unfixed reader on this machine — a fail-fast
signal under this project's plan-level TDD gate, investigated rather than proceeding on an
unobserved RED. Isolated by bisection (see `15-10-SUMMARY.md` § Deviations for the full derivation):
this machine's `--system` gitconfig sets `core.autocrlf=true`, and the reader's own
`GIT_CONFIG_NOSYSTEM=1` (a pre-existing, correct hardening control, unrelated to CR-01) closes that
system config off, which incidentally also suppressed the racy-index-refresh symptom CR-01 exists to
catch — making the original test vacuous specifically on this machine. The fixture
(`_scratch_repository`) now sets `core.autocrlf=true` at the *repository* level, which
`GIT_CONFIG_NOSYSTEM` never suppresses, reproducing the symptom deterministically regardless of the
host's system config. The RED capture below is the corrected, deterministic version.

**The RED output, verbatim:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py --basetemp=.pytest-temp -k "writes_the_index or optional_locks or fenced_behind or pathspec or c_locale or timeout_or_missing"
FFFFFF                                                                   [100%]
================================== FAILURES ===================================
________ test_every_path_argument_is_fenced_behind_a_bare_double_dash _________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001B81329AA50>

    def test_every_path_argument_is_fenced_behind_a_bare_double_dash(monkeypatch):
        """WR-13: the plain (non-`toplevel`) recorder leaves `repository_root_confirmed` reading an
        empty stdout as False, so `read_blob_bytes_at` returns before either `cat-file` call is built.
        This test therefore uses `_argv_recorder(captured, toplevel=_EMS_ROOT)` -- only then do the
        `cat-file -e` and `cat-file blob` argvs actually get captured and are provable as fenced."""
        captured: list[list[str]] = []
        monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

        path_git_state("registry/control_catalog.yaml", repository_root=_EMS_ROOT)
        read_blob_bytes_at(
            RECORDED_EMS_PIN, "registry/control_catalog.yaml", repository_root=_EMS_ROOT
        )

        path_calls = _calls_carrying(captured, "registry/control_catalog.yaml")
        assert path_calls, "no path-bearing subprocess call was recorded"
        for argv in path_calls:
            assert argv[-2] == "--", (
                f"path-shaped argument is not immediately fenced by a bare '--': {argv}"
            )

        cat_file_calls = [argv for argv in path_calls if "cat-file" in argv]
        cat_file_exists_calls = [argv for argv in cat_file_calls if "-e" in argv]
        cat_file_blob_calls = [argv for argv in cat_file_calls if "blob" in argv]
>       assert cat_file_exists_calls, "read_blob_bytes_at's 'cat-file -e' argv was never captured"
E       AssertionError: read_blob_bytes_at's 'cat-file -e' argv was never captured
E       assert []

tests\test_demo0_git_reader.py:247: AssertionError
_______ test_no_reader_call_writes_the_index_of_the_repository_it_reads _______

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_no_reader_call_writes_the0')

    def test_no_reader_call_writes_the_index_of_the_repository_it_reads(tmp_path):
        """CR-01: by default `git status` refreshes and rewrites `.git/index` when it finds stale stat
        data against unchanged content -- exactly what moving a tracked file's mtime forward without
        touching its bytes produces. Runs only against a scratch repository created under pytest's own
        `tmp_path`; never against `../ems` or this repository."""
        root = _scratch_repository(tmp_path)
        tracked_file = root / "f.txt"
        future = time.time() + 120
        os.utime(tracked_file, (future, future))

        index_path = root / ".git" / "index"
        before = index_path.read_bytes()

        resolve_dirty_paths(repository_root=root)
        path_git_state("f.txt", repository_root=root)

        after = index_path.read_bytes()
>       assert after == before, "a reader call rewrote .git/index of the repository it reads"
E       AssertionError: a reader call rewrote .git/index of the repository it reads
E       assert b'DIRC\x00\x0...f\x00\x17\x1d' == b'DIRC\x00\x0...f\x06\x13\xc5'
E
E         At index 22 diff: b'\xdc' != b'\xdb'
E         Use -v to get more diff

tests\test_demo0_git_reader.py:301: AssertionError
________ test_every_invocation_disables_optional_locks_before_the_verb ________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001B814BD0770>

    def test_every_invocation_disables_optional_locks_before_the_verb(monkeypatch):
        """CR-01's argv-level and env-level control: `--no-optional-locks` must precede the verb in
        every argv `_run_git` builds, and `_git_env()` must force `GIT_OPTIONAL_LOCKS=0`."""
        captured: list[list[str]] = []
        monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

        _run_git("status", "--porcelain", repository_root=_HAYES_ROOT)

        assert captured, "no subprocess call was recorded"
        argv = captured[0]
>       lock_index = argv.index("--no-optional-locks")
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       ValueError: '--no-optional-locks' is not in list

tests\test_demo0_git_reader.py:314: ValueError
____________ test_a_glob_or_magic_pathspec_never_reads_as_tracked _____________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_a_glob_or_magic_pathspec_0')

    def test_a_glob_or_magic_pathspec_never_reads_as_tracked(tmp_path):
        """After a bare `--`, `ls-files` still interprets glob and `:(magic)` pathspecs unless
        `GIT_LITERAL_PATHSPECS=1` is set. Neither `*.txt` nor `:(glob)**/f.txt` is a literal file that
        exists in the scratch repository, so neither may read as tracked."""
        root = _scratch_repository(tmp_path)

        glob_state = path_git_state("*.txt", repository_root=root)
>       assert glob_state["tracked"] is False, (
            f"glob pathspec read as tracked despite no literal file named '*.txt': {glob_state}"
        )
E       AssertionError: glob pathspec read as tracked despite no literal file named '*.txt': {'exists': False, 'tracked': True, 'modified': False, 'ignored': False, 'provider_error': None}
E       assert True is False

tests\test_demo0_git_reader.py:333: AssertionError
________ test_git_runs_under_the_c_locale_regardless_of_ambient_locale ________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001B814BE6150>

    def test_git_runs_under_the_c_locale_regardless_of_ambient_locale(monkeypatch):
        """Localized git stderr defeats `_NO_TAG_STDERR_MARKERS`'s English-language substring match,
        turning a legitimately tagless repository into a false `TAG_RESOLUTION_FAILED`."""
        monkeypatch.setenv("LC_ALL", "de_DE.UTF-8")
        monkeypatch.setenv("LANG", "de_DE.UTF-8")

        env = _git_env()

>       assert env["LC_ALL"] == "C"
E       AssertionError: assert 'de_DE.UTF-8' == 'C'
E
E         - C
E         + de_DE.UTF-8

tests\test_demo0_git_reader.py:356: AssertionError
________ test_a_timeout_or_missing_git_becomes_a_named_provider_error _________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001B814BE4140>

    def test_a_timeout_or_missing_git_becomes_a_named_provider_error(monkeypatch):
        def _raise_timeout(argv, **kwargs):
            raise subprocess.TimeoutExpired(cmd=argv, timeout=reader.GIT_SUBPROCESS_TIMEOUT_SECONDS)

        monkeypatch.setattr(reader.subprocess, "run", _raise_timeout)
>       rc, _out, _err = _run_git("rev-parse", "HEAD", repository_root=_HAYES_ROOT)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\test_demo0_git_reader.py:369:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\hayes_verify\demo0_git_reader.py:210: in _run_git
    cp = subprocess.run(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

argv = ['git', '-C', '.', '-c', 'core.fsmonitor=false', '-c', ...]
kwargs = {'capture_output': True, 'check': False, 'env': {'APPDATA': 'C:\\Users\\OMack\\AppData\\Roaming', 'COMSPEC': 'C:\\Windows\\system32\\cmd.exe', 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_TERMINAL_PROMPT': '0', ...}, 'timeout': 30}

    def _raise_timeout(argv, **kwargs):
>       raise subprocess.TimeoutExpired(cmd=argv, timeout=reader.GIT_SUBPROCESS_TIMEOUT_SECONDS)
E       subprocess.TimeoutExpired: Command '['git', '-C', '.', '-c', 'core.fsmonitor=false', '-c', 'core.hooksPath=hayes-verify-hooks-intentionally-absent', '-c', 'core.pager=cat', '-c', 'core.askPass=', '-c', 'core.sshCommand=false', '-c', 'credential.helper=', '-c', 'protocol.ext.allow=never', 'rev-parse', 'HEAD']' timed out after 30 seconds

tests\test_demo0_git_reader.py:366: TimeoutExpired
=========================== short test summary info ===========================
FAILED tests/test_demo0_git_reader.py::test_every_path_argument_is_fenced_behind_a_bare_double_dash
FAILED tests/test_demo0_git_reader.py::test_no_reader_call_writes_the_index_of_the_repository_it_reads
FAILED tests/test_demo0_git_reader.py::test_every_invocation_disables_optional_locks_before_the_verb
FAILED tests/test_demo0_git_reader.py::test_a_glob_or_magic_pathspec_never_reads_as_tracked
FAILED tests/test_demo0_git_reader.py::test_git_runs_under_the_c_locale_regardless_of_ambient_locale
FAILED tests/test_demo0_git_reader.py::test_a_timeout_or_missing_git_becomes_a_named_provider_error
6 failed, 10 deselected in 1.38s
```

Each of the six fails for the reason `<behavior>` names: a real `AssertionError` on the measured
value, or (for the timeout/missing-binary test) the escaping `subprocess.TimeoutExpired` itself
propagating out of `_run_git` uncaught. None is a collection or import error.

Fact taken from the orchestrator's own `stat` of the sibling repository, disclosed per the plan's
objective: `../ems/.git/index` was last written **2026-08-17**, before this phase began, and this
plan's CR-01 RED capture above ran only against a scratch repository under `tmp_path` — never
against `../ems`.

### Task 2 — WR-05 / WR-06 / WR-07 (directories) / WR-08 / IN-03

**Command.** Task 2's own literal `-k` selector deselects every test in the file if driven by the
substring pattern the plan text implies (`"empty over" or ...` was not usable verbatim -- the six
`<behavior>` test names plus the Step E update to
`test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named` are instead selected
by name-substring directly, confirmed to select exactly the seven intended tests before running --
`7/22 tests collected (15 deselected)`, `7 failed, 15 deselected`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py --basetemp=.pytest-temp -k "measured_default or sub_resolver_error or untracked_file_configuration or refused_before_any_git_call or unconfirmed_root or leading_pytest_segment or both_dirty_path_counts"
```

**Procedure note:** by the time these seven tests were written, Task 1's fix had already landed
and been committed (`test(15-10)` / `feat(15-10)`), and this task's own source fix had already been
drafted in the working tree before the RED run below -- discovered mid-task, per repository
override 7 ("never proceed to a fix on a RED that was not observed"). Corrected before capturing:
the already-fixed `src/hayes_verify/demo0_git_reader.py` was temporarily replaced with the exact
Task-1-HEAD committed version (`git show HEAD:src/hayes_verify/demo0_git_reader.py`, verified
byte-identical to the working tree via `git diff --stat` showing no change) for the duration of
this RED run only, then restored to the Task 2 fix immediately afterward. The RED output below is
therefore observed against the genuinely unfixed (Task-1-only) code, not against a partially-fixed
intermediate state.

**The RED output, verbatim:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py --basetemp=.pytest-temp -k "measured_default or sub_resolver_error or untracked_file_configuration or refused_before_any_git_call or unconfirmed_root or leading_pytest_segment or both_dirty_path_counts"
FFFFFFF                                                                  [100%]
================================== FAILURES ===================================
_ test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named __

    def test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named():
        """Do not assert any absolute count for `../ems` -- it is a live sibling worktree whose dirty
        count changes without notice."""
        result = resolve_dirty_paths(repository_root=_EMS_ROOT)

        assert isinstance(result["dirty_path_count_raw"], int)
        assert isinstance(result["dirty_path_count_filtered"], int)
        assert result["dirty_path_count_filtered"] <= result["dirty_path_count_raw"]
        assert result["filtered_path_patterns"]
        assert result["authoritative_dirty_path_count_field"] == "dirty_path_count_raw"

>       recomputed = tuple(
            line for line in result["dirty_paths"] if not reader.is_scratch_porcelain_entry(line)
        )

tests\test_demo0_git_reader.py:500:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

.0 = <tuple_iterator object at 0x0000020A3C69A3E0>

    recomputed = tuple(
>       line for line in result["dirty_paths"] if not reader.is_scratch_porcelain_entry(line)
                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
E   AttributeError: module 'hayes_verify.demo0_git_reader' has no attribute 'is_scratch_porcelain_entry'

tests\test_demo0_git_reader.py:501: AttributeError
_________ test_a_failed_resolution_emits_none_not_a_measured_default __________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020A3C6DAB40>

    def test_a_failed_resolution_emits_none_not_a_measured_default(monkeypatch):
        """A `0` dirty-path count or a `False` drift flag reads as "measured clean" / "measured no
        drift" -- indistinguishable from an actual clean, no-drift result. Both must instead read
        `None` ("never measured") whenever the underlying resolution failed."""

        def _fail_run_git(verb, *args, repository_root):
            return 1, b"", "boom"

        monkeypatch.setattr(reader, "_run_git", _fail_run_git)
        dirty = resolve_dirty_paths(repository_root=_HAYES_ROOT)
>       assert dirty["dirty_path_count_raw"] is None
E       assert 0 is None

tests\test_demo0_git_reader.py:522: AssertionError
__________________ test_every_sub_resolver_error_is_recorded __________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020A3E037B00>

    def test_every_sub_resolver_error_is_recorded(monkeypatch):
        """`resolve_repository_identity` previously kept only the FIRST sub-resolver's
        `provider_error`, masking every later failure. Both the branch and the tag resolver are
        monkeypatched to fail here so a single-error implementation is caught."""

        def _failing_branch(*, repository_root):
            return {"branch": None, "provider_error": reader.BRANCH_RESOLUTION_FAILED}

        def _failing_tag(*, repository_root):
            return {
                "latest_tag": None,
                "tag_command": reader._TAG_COMMAND,
                "provider_error": reader.TAG_RESOLUTION_FAILED,
            }

        monkeypatch.setattr(reader, "resolve_branch", _failing_branch)
        monkeypatch.setattr(reader, "resolve_latest_tag", _failing_tag)

        identity = resolve_repository_identity(
            repository_root=_HAYES_ROOT, recorded_pin=RECORDED_EMS_PIN
        )
        assert reader.BRANCH_RESOLUTION_FAILED in identity["provider_error"]
>       assert reader.TAG_RESOLUTION_FAILED in identity["provider_error"]
E       AssertionError: assert 'TAG_RESOLUTION_FAILED' in 'BRANCH_RESOLUTION_FAILED'
E        +  where 'TAG_RESOLUTION_FAILED' = reader.TAG_RESOLUTION_FAILED

tests\test_demo0_git_reader.py:559: AssertionError
____ test_the_dirty_count_ignores_repository_untracked_file_configuration _____

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_dirty_count_ignores_r0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020A3E0371D0>

    def test_the_dirty_count_ignores_repository_untracked_file_configuration(tmp_path, monkeypatch):
        root = _scratch_repository(tmp_path)
        subprocess.run(
            ["git", "-C", str(root), "config", "status.showUntrackedFiles", "no"],
            check=True,
            capture_output=True,
        )
        (root / "untracked.txt").write_text("new\n", encoding="utf-8")

        captured: list[list[str]] = []
        real_run = subprocess.run

        def _spy(argv, **kwargs):
            captured.append(list(argv))
            return real_run(argv, **kwargs)

        monkeypatch.setattr(reader.subprocess, "run", _spy)

        result = resolve_dirty_paths(repository_root=root)

>       assert result["dirty_path_count_raw"] == 1, (
            f"status.showUntrackedFiles=no suppressed the untracked entry: {result}"
        )
E       AssertionError: status.showUntrackedFiles=no suppressed the untracked entry: {'dirty_paths': (), 'dirty_path_count_raw': 0, 'dirty_path_count_filtered': 0, 'filtered_path_patterns': ('.pytest',), 'authoritative_dirty_path_count_field': 'dirty_path_count_raw', 'provider_error': None}
E       assert 0 == 1

tests\test_demo0_git_reader.py:587: AssertionError
____________ test_a_directory_path_is_refused_before_any_git_call _____________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020A3E037AD0>
tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_a_directory_path_is_refus0')

    def test_a_directory_path_is_refused_before_any_git_call(monkeypatch, tmp_path):
        root = _scratch_repository(tmp_path)
        (root / "subdir").mkdir()

        captured: list[list[str]] = []
        monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured, toplevel=root))

        result = path_git_state("subdir", repository_root=root)

>       assert result["provider_error"] == reader.PATH_IS_DIRECTORY
                                           ^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'hayes_verify.demo0_git_reader' has no attribute 'PATH_IS_DIRECTORY'

tests\test_demo0_git_reader.py:613: AttributeError
___ test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path ____

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020A3E0A5640>
tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_path_git_state_refuses_an0')

    def test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path(monkeypatch, tmp_path):
        other_root = tmp_path / "elsewhere"
        other_root.mkdir()
        captured: list[list[str]] = []
        monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured, toplevel=other_root))

        result = path_git_state("f.txt", repository_root=_HAYES_ROOT)
>       assert result["provider_error"] == reader.REPOSITORY_CONFINEMENT_FAILED
E       AssertionError: assert None == 'REPOSITORY_CONFINEMENT_FAILED'
E        +  where 'REPOSITORY_CONFINEMENT_FAILED' = reader.REPOSITORY_CONFINEMENT_FAILED

tests\test_demo0_git_reader.py:630: AssertionError
________ test_the_scratch_filter_matches_only_a_leading_pytest_segment ________

    def test_the_scratch_filter_matches_only_a_leading_pytest_segment():
>       assert reader.is_scratch_porcelain_entry("?? .pytest-temp/") is True
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'hayes_verify.demo0_git_reader' has no attribute 'is_scratch_porcelain_entry'

tests\test_demo0_git_reader.py:654: AttributeError
=========================== short test summary info ===========================
FAILED tests/test_demo0_git_reader.py::test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named
FAILED tests/test_demo0_git_reader.py::test_a_failed_resolution_emits_none_not_a_measured_default
FAILED tests/test_demo0_git_reader.py::test_every_sub_resolver_error_is_recorded
FAILED tests/test_demo0_git_reader.py::test_the_dirty_count_ignores_repository_untracked_file_configuration
FAILED tests/test_demo0_git_reader.py::test_a_directory_path_is_refused_before_any_git_call
FAILED tests/test_demo0_git_reader.py::test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path
FAILED tests/test_demo0_git_reader.py::test_the_scratch_filter_matches_only_a_leading_pytest_segment
7 failed, 15 deselected in 0.67s
```

Each of the seven fails for the reason `<behavior>`/Step E names: a real `AssertionError` on the
measured default (`0` instead of `None`, single-error masking, the suppressed untracked count), or
an `AttributeError` naming a symbol (`is_scratch_porcelain_entry`, `PATH_IS_DIRECTORY`) that did not
exist yet at the time of this capture. None is a collection or import error.

---

## Plan 15-11

### Task 2 — CR-06: bind the activation record to its path, derive its publication from git, place it per D15-19

**Command** (the four new tests' names as a `-k` selector, confirmed to select exactly the four
intended tests — `4 failed, 15 deselected`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "test_an_activation_record_for_another_path_never_activates_this_one or test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record or test_a_self_attested_activation_record_is_not_published_authority or test_activation_precedence_matches_the_recorded_d15_19_ruling" --basetemp=.pytest-temp
```

**Output, verbatim, observed against the unfixed module (before Step C's implementation edit):**

```
FFFF                                                                     [100%]
================================== FAILURES ===================================
_____ test_an_activation_record_for_another_path_never_activates_this_one _____

    def test_an_activation_record_for_another_path_never_activates_this_one():
        """T-15-121. A published activation record naming a path other than the one being classified
        must never activate this one -- path binding, not mere presence of a valid-shaped record."""
        record_for_another_path = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": "registry/other.json",
        }
    
        published_facts = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        }
>       mismatched = c.classify_source(
            **published_facts,
            activation_record=record_for_another_path,
            source_path="registry/control_catalog.yaml",
            activation_record_git_state=_RECORD_OWN_PUBLISHED_GIT_STATE,
        )
E       TypeError: classify_source() got an unexpected keyword argument 'source_path'

tests\test_demo0_source_classifier.py:477: TypeError
_ test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record _

    def test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record():
        """T-15-123. D15-11: absence and gitignore outrank even a validly-bound, validly-published
        activation record -- an activation record can never resurrect an unresolvable path."""
        record_for_this_path = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": "registry/control_catalog.yaml",
        }
    
>       absent_result = c.classify_source(
            exists=False,
            tracked=False,
            modified=False,
            ignored=False,
            draft_named=False,
            read_failed=False,
            activation_record=record_for_this_path,
            source_path="registry/control_catalog.yaml",
            activation_record_git_state=_RECORD_OWN_PUBLISHED_GIT_STATE,
        )
E       TypeError: classify_source() got an unexpected keyword argument 'source_path'

tests\test_demo0_source_classifier.py:515: TypeError
______ test_a_self_attested_activation_record_is_not_published_authority ______

    def test_a_self_attested_activation_record_is_not_published_authority():
        """T-15-122. D15-06: `PUBLISHED` is a git fact, never a self-declaration. A record whose own
        `record_classification` says `PUBLISHED` but whose own path's *measured* git state is
        untracked, absent, or read-failed must never yield `ACTIVATED` -- and conversely a record
        that never carries `record_classification` at all still activates, given a genuinely
        PUBLISHED own git state, proving the key is not consulted either way."""
        published_facts = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        }
        source_path = "registry/control_catalog.yaml"
    
        self_attested_but_untracked = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        untracked_own_state = {
            "exists": True,
            "tracked": False,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
>       untracked_result = c.classify_source(
            **published_facts,
            activation_record=self_attested_but_untracked,
            source_path=source_path,
            activation_record_git_state=untracked_own_state,
        )
E       TypeError: classify_source() got an unexpected keyword argument 'source_path'

tests\test_demo0_source_classifier.py:572: TypeError
________ test_activation_precedence_matches_the_recorded_d15_19_ruling ________

    def test_activation_precedence_matches_the_recorded_d15_19_ruling():
        """D15-19 (`15-CONTEXT.md`): a published activation record activates only what would
        otherwise classify `PUBLISHED`. None of the three `CANDIDATE` rows -- draft-named,
        untracked, tracked-but-modified -- may ever be raised to `ACTIVATED`, however validly the
        record names and publishes itself."""
        source_path = "registry/control_catalog.yaml"
        bound_record = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
    
        draft_named_facts = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": True,
            "read_failed": False,
        }
>       draft_result = c.classify_source(
            **draft_named_facts,
            activation_record=bound_record,
            source_path=source_path,
            activation_record_git_state=_RECORD_OWN_PUBLISHED_GIT_STATE,
        )
E       TypeError: classify_source() got an unexpected keyword argument 'source_path'

tests\test_demo0_source_classifier.py:648: TypeError
=========================== short test summary info ===========================
FAILED tests/test_demo0_source_classifier.py::test_an_activation_record_for_another_path_never_activates_this_one
FAILED tests/test_demo0_source_classifier.py::test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record
FAILED tests/test_demo0_source_classifier.py::test_a_self_attested_activation_record_is_not_published_authority
FAILED tests/test_demo0_source_classifier.py::test_activation_precedence_matches_the_recorded_d15_19_ruling
4 failed, 15 deselected in 0.10s
```

All four fail with `TypeError: classify_source() got an unexpected keyword argument 'source_path'`
— the unfixed module's `classify_source` does not yet accept the `source_path` or
`activation_record_git_state` keywords Step C adds. This is the "TypeError on the new keyword is an
acceptable observed RED" case the plan's `<behavior>` names for the self-attestation test, and it
generalises to all four here: every new test drives the *intended* post-fix API, and the unfixed
module rejects that API outright rather than silently misclassifying. Recorded as such, not
re-shaped to avoid the new keywords.

### Task 3 — WR-01 / WR-02 / WR-10: unmeasured facts fail closed, unnamed sources refused, hyphenated drafts caught

**Command** (the three new tests' names as a `-k` selector, confirmed to select exactly the three
intended tests — `3 failed, 19 deselected`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "test_an_unmeasured_git_fact_is_a_read_failure_not_published or test_the_admission_gate_refuses_an_unnamed_or_non_string_source or test_the_draft_matcher_catches_hyphenated_draft_forms" --basetemp=.pytest-temp -v
```

**Output, verbatim, observed against the unfixed module (before Steps B-D's edits):**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 22 items / 19 deselected / 3 selected

tests\test_demo0_source_classifier.py FFF                                [100%]

================================== FAILURES ===================================
____________ test_the_draft_matcher_catches_hyphenated_draft_forms ____________

    def test_the_draft_matcher_catches_hyphenated_draft_forms():
        """WR-10: `_DRAFT_NAME_RE` must also catch hyphenated draft forms -- `policy_draft-v2.json`,
        `policy-draft.yaml`, `policy.draft-1.yaml` -- not only the underscore/dot forms the pre-WR-10
        pattern caught. The non-vacuity legs from the two prior tests are repeated here so a matcher
        loosened to a bare substring check still fails on this function alone."""
        for positive in (
            "registry/policy_draft-v2.json",
            "config/policy-draft.yaml",
            "x/policy.draft-1.yaml",
        ):
>           assert c.is_draft_named(positive) is True, (
                f"{positive} incorrectly did not match draft-named (WR-10 hyphenated form)"
            )
E           AssertionError: registry/policy_draft-v2.json incorrectly did not match draft-named (WR-10 hyphenated form)
E           assert False is True
E            +  where False = <function is_draft_named at 0x00000221FB4F79C0>('registry/policy_draft-v2.json')
E            +    where <function is_draft_named at 0x00000221FB4F79C0> = c.is_draft_named

tests\test_demo0_source_classifier.py:243: AssertionError
_________ test_an_unmeasured_git_fact_is_a_read_failure_not_published _________

    def test_an_unmeasured_git_fact_is_a_read_failure_not_published():
        """WR-01: `classify_from_git_state` must treat an absent, `None`, or non-`bool` git fact as a
        read failure, never coerce it into a measured `False` (or, worse, a measured `True`) that could
        read as `PUBLISHED`. Exercises `exists`, `tracked`, `modified`, `ignored` and `provider_error`
        each in turn, plus a full genuinely-published baseline proving the function is not simply
        hard-wired to always return `UNRESOLVED`."""
        baseline = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        baseline_result = c.classify_from_git_state("registry/control_catalog.yaml", baseline)
        assert baseline_result["classification"] == c.PUBLISHED, (
            f"the non-vacuity baseline itself did not classify PUBLISHED: {baseline_result}"
        )
    
        for fact in ("exists", "tracked", "modified", "ignored"):
            # Leg 1 -- the key is entirely absent from the git-state dict.
            absent_key_state = dict(baseline)
            del absent_key_state[fact]
>           absent_result = c.classify_from_git_state("registry/control_catalog.yaml", absent_key_state)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\test_demo0_source_classifier.py:332: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

path = 'registry/control_catalog.yaml'
git_state = {'ignored': False, 'modified': False, 'provider_error': None, 'tracked': True}

    def classify_from_git_state(
        path: str,
        git_state: dict,
        *,
        activation_record: dict | None = None,
        activation_record_git_state: dict | None = None,
    ) -> dict:
        """Thin adapter translating plan `15-01`'s `path_git_state`-shaped dict into
        `classify_source`'s six booleans, deriving `draft_named` from `is_draft_named(path)` and
        `read_failed` from `git_state["provider_error"] is not None`. Kept separate from
        `classify_source` itself so a synthetic test caller can drive the classifier directly without
        constructing a git-state dict at all. Passes `path` through as `classify_source`'s
        `source_path`, so an activation record's `activated_source_path` is always matched against the
        exact path this call is classifying (T-15-121)."""
        return classify_source(
>           exists=bool(git_state["exists"]),
                        ^^^^^^^^^^^^^^^^^^^
            tracked=bool(git_state["tracked"]),
            modified=bool(git_state["modified"]),
            ignored=bool(git_state["ignored"]),
            draft_named=is_draft_named(path),
            read_failed=git_state["provider_error"] is not None,
            activation_record=activation_record,
            source_path=path,
            activation_record_git_state=activation_record_git_state,
        )
E       KeyError: 'exists'

src\hayes_verify\demo0_source_classifier.py:279: KeyError
_______ test_the_admission_gate_refuses_an_unnamed_or_non_string_source _______

    def test_the_admission_gate_refuses_an_unnamed_or_non_string_source():
        """WR-02: an empty, whitespace-only, `None`, or non-`str` `source_path` must be refused with
        `AUTHORITY_REFUSED_UNNAMED_SOURCE` rather than admitted (an empty path is silently admissible
        today) -- and a non-`str` or unhashable `classification` must be refused with
        `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION` rather than raising `TypeError` from `in
        frozenset`."""
        for bogus_path in ("", "   ", None, 5):
            admission = c.eligibility_authority_admission(c.PUBLISHED, source_path=bogus_path)
>           assert admission["admitted"] is False, (
                f"source_path={bogus_path!r} with classification PUBLISHED was admitted: {admission}"
            )
E           AssertionError: source_path='' with classification PUBLISHED was admitted: {'admitted': True, 'refusal_reason': None, 'classification': 'PUBLISHED', 'source_path': ''}
E           assert True is False

tests\test_demo0_source_classifier.py:924: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_source_classifier.py::test_the_draft_matcher_catches_hyphenated_draft_forms
FAILED tests/test_demo0_source_classifier.py::test_an_unmeasured_git_fact_is_a_read_failure_not_published
FAILED tests/test_demo0_source_classifier.py::test_the_admission_gate_refuses_an_unnamed_or_non_string_source
====================== 3 failed, 19 deselected in 0.15s =======================
```

Three distinct failure shapes, each matching `<behavior>`'s prediction exactly: a real
`AssertionError` (the hyphenated form does not match; the empty `source_path` is silently
admitted), and a real `KeyError` (the absent `"exists"` key propagates uncaught rather than being
treated as a read failure). None is a collection or import error.

---

### Task 2 — behavioural RED (added 2026-09-10 after orchestrator spot-check)

The orchestrator's spot-check of this plan found that all four CR-06 REDs originally captured
above were `TypeError: classify_source() got an unexpected keyword argument 'source_path'` --
proof only that the new keyword did not exist yet, not proof that
`test_an_activation_record_for_another_path_never_activates_this_one`,
`test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record`, or
`test_activation_precedence_matches_the_recorded_d15_19_ruling` actually exercise the behaviour
each is named for. The plan's `<behavior>` block sanctioned a TypeError RED for
`test_a_self_attested_activation_record_is_not_published_authority` only ("a TypeError on the new
keyword is an acceptable observed RED; record it as such"); it was not sanctioned for the other
three, and the original SUMMARY's "Deviations: None" did not disclose the extension. This section
supplies the missing behavioural RED for those three tests, each by neutralising exactly the one
control the named test guards -- never by editing the tracked module or test file.

**Method.** A throwaway pytest harness,
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/b7a6fc48-3d83-4a94-aa01-fb070c6d58f9/scratchpad/red_behavioral_cr06.py`
(never committed, lives under the session scratchpad, not under `tests/`), imports the real,
already-fixed `hayes_verify.demo0_source_classifier` module and uses `pytest`'s `monkeypatch`
fixture to replace exactly one module-level attribute per test with a neutralised version --
`published_activation_record` for the path-binding test, `classify_source` itself (a
locally-defined copy with one precedence guard deleted or relaxed) for the other two. Because
`classify_source`'s own body looks up `published_activation_record` by module-global name at call
time, patching the module attribute is sufficient to change what the unmodified, on-disk
`classify_source` calls without touching the file. Each test then reproduces the corresponding
committed test's own facts and its own assertion, verbatim, and is run against the neutralised
control.

**Confirmed before and after:**
`git diff --quiet -- src/hayes_verify/demo0_source_classifier.py tests/test_demo0_source_classifier.py`
exits `0` both before writing the harness and after running it -- neither tracked file was
touched.

**Command:**

```
./.venv/Scripts/python.exe -m pytest -q "<scratchpad>/red_behavioral_cr06.py" -v --basetemp=.pytest-temp
```

**Output, verbatim, observed with the neutralisations active (the real, unmodified module and
tests are otherwise untouched):**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad
collected 3 items

..\..\..\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py F [ 33%]
FF                                                                       [100%]

================================== FAILURES ===================================
____ test_neutralised_path_binding_lets_a_record_for_another_path_activate ____

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000184E0997980>

    def test_neutralised_path_binding_lets_a_record_for_another_path_activate(monkeypatch):
        """Neutralises exactly the control
        test_an_activation_record_for_another_path_never_activates_this_one guards: the exact
        activated_source_path == source_path match inside published_activation_record. Replaces the
        real predicate with one that is identical except it drops that one equality check -- every
        other requirement (record is a dict, activation_record_path non-empty, record_git_state a
        dict, the record's own path reading PUBLISHED via classify_from_git_state) is kept. Monkeypatches
        the module attribute c.published_activation_record, which classify_source calls by looked-up
        module-global name at call time, so classify_source's own committed logic (unmodified on disk)
        is what actually runs against the neutralised predicate."""
    
        def neutralised_predicate(record, *, source_path, record_git_state):
            if not isinstance(record, dict):
                return False
            # Path-binding check DELETED here -- this is the one line CR-06's fix added.
            activation_record_path = record.get("activation_record_path")
            if not isinstance(activation_record_path, str) or activation_record_path == "":
                return False
            if not isinstance(record_git_state, dict):
                return False
            own_state = c.classify_from_git_state(activation_record_path, record_git_state)
            return own_state["classification"] == c.PUBLISHED
    
        monkeypatch.setattr(c, "published_activation_record", neutralised_predicate)
    
        record_for_another_path = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": "registry/other.json",
        }
        published_facts = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": False,
            "read_failed": False,
        }
        mismatched = c.classify_source(
            **published_facts,
            activation_record=record_for_another_path,
            source_path="registry/control_catalog.yaml",
            activation_record_git_state=_RECORD_OWN_PUBLISHED_GIT_STATE,
        )
        # The committed test's own assertion, run against the neutralised predicate.
>       assert mismatched["classification"] != c.ACTIVATED, (
            f"a record naming registry/other.json activated registry/control_catalog.yaml: "
            f"{mismatched}"
        )
E       AssertionError: a record naming registry/other.json activated registry/control_catalog.yaml: {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E       assert 'ACTIVATED' != 'ACTIVATED'
E        +  where 'ACTIVATED' = c.ACTIVATED

C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py:73: AssertionError
_ test_neutralised_precedence_lets_activation_resurrect_an_absent_or_ignored_path _

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000184E1CB89B0>

    def test_neutralised_precedence_lets_activation_resurrect_an_absent_or_ignored_path(monkeypatch):
        """Neutralises exactly the control
        test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record guards: the
        precedence placing `not exists` (row 2) and `ignored` (row 3) above the activation check.
        Provides a from-scratch classify_source whose logic is otherwise byte-identical to the
        committed version, except the activation check is moved back to immediately after read_failed
        -- the exact pre-CR-06-fix position -- so the real (unmodified) published_activation_record
        predicate still runs, but rows 2/3 can no longer outrank it. Monkeypatches c.classify_source
        itself; nothing on disk changes."""
    
        def neutralised_classify_source(
            *,
            exists,
            tracked,
            modified,
            ignored,
            draft_named,
            read_failed,
            activation_record=None,
            source_path=None,
            activation_record_git_state=None,
        ):
            facts = {
                "exists": exists,
                "tracked": tracked,
                "modified": modified,
                "ignored": ignored,
                "draft_named": draft_named,
                "read_failed": read_failed,
            }
            if read_failed:
                return {"classification": c.UNRESOLVED, "reason": c.SOURCE_READ_FAILED, "facts": facts}
    
            # Precedence guard DELETED here -- activation checked before not-exists/ignored, the
            # pre-CR-06-fix ordering CR-06 itself measured as the defect.
            if (
                activation_record is not None
                and source_path is not None
                and activation_record_git_state is not None
                and c.published_activation_record(
                    activation_record,
                    source_path=source_path,
                    record_git_state=activation_record_git_state,
                )
            ):
                return {
                    "classification": c.ACTIVATED,
                    "reason": c.SOURCE_ACTIVATED_BY_PUBLISHED_RECORD,
                    "facts": facts,
                }
            if not exists:
                return {"classification": c.UNRESOLVED, "reason": c.SOURCE_PATH_ABSENT, "facts": facts}
            if ignored:
                return {
                    "classification": c.UNRESOLVED,
                    "reason": c.SOURCE_PATH_GITIGNORED,
                    "facts": facts,
                }
            if draft_named:
                return {"classification": c.CANDIDATE, "reason": c.SOURCE_DRAFT_NAMED, "facts": facts}
            if not tracked:
                return {"classification": c.CANDIDATE, "reason": c.SOURCE_UNTRACKED, "facts": facts}
            if modified:
                return {
                    "classification": c.CANDIDATE,
                    "reason": c.SOURCE_TRACKED_BUT_MODIFIED,
                    "facts": facts,
                }
            return {
                "classification": c.PUBLISHED,
                "reason": c.SOURCE_COMMITTED_AND_CLEAN,
                "facts": facts,
            }
    
        monkeypatch.setattr(c, "classify_source", neutralised_classify_source)
    
        record_for_this_path = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": "registry/control_catalog.yaml",
        }
    
        absent_result = c.classify_source(
            exists=False,
            tracked=False,
            modified=False,
            ignored=False,
            draft_named=False,
            read_failed=False,
            activation_record=record_for_this_path,
            source_path="registry/control_catalog.yaml",
            activation_record_git_state=_RECORD_OWN_PUBLISHED_GIT_STATE,
        )
        # The committed test's own assertion, run against the neutralised precedence.
>       assert absent_result["classification"] == c.UNRESOLVED, (
            f"expected UNRESOLVED for an absent path even with a valid bound activation record, got "
            f"{absent_result}"
        )
E       AssertionError: expected UNRESOLVED for an absent path even with a valid bound activation record, got {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': False, 'tracked': False, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E       assert 'ACTIVATED' == 'UNRESOLVED'
E         
E         - UNRESOLVED
E         + ACTIVATED

C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py:173: AssertionError
_____ test_neutralised_d15_19_gate_lets_activation_reach_a_candidate_row ______

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000184E1CA9910>

    def test_neutralised_d15_19_gate_lets_activation_reach_a_candidate_row(monkeypatch):
        """Neutralises exactly the control
        test_activation_precedence_matches_the_recorded_d15_19_ruling guards: D15-19's own ruling that
        the activation check applies *only* at the point the table would return PUBLISHED. Relaxes the
        gate to option A's placement (the reviewer's original CR-06 proposal, explicitly rejected by
        the developer's D15-19 ruling) -- immediately after `ignored`, so a draft-named, untracked, or
        tracked-but-modified source can be raised to ACTIVATED by a valid bound record. Monkeypatches
        c.classify_source; nothing on disk changes."""
    
        def neutralised_classify_source(
            *,
            exists,
            tracked,
            modified,
            ignored,
            draft_named,
            read_failed,
            activation_record=None,
            source_path=None,
            activation_record_git_state=None,
        ):
            facts = {
                "exists": exists,
                "tracked": tracked,
                "modified": modified,
                "ignored": ignored,
                "draft_named": draft_named,
                "read_failed": read_failed,
            }
            if read_failed:
                return {"classification": c.UNRESOLVED, "reason": c.SOURCE_READ_FAILED, "facts": facts}
            if not exists:
                return {"classification": c.UNRESOLVED, "reason": c.SOURCE_PATH_ABSENT, "facts": facts}
            if ignored:
                return {
                    "classification": c.UNRESOLVED,
                    "reason": c.SOURCE_PATH_GITIGNORED,
                    "facts": facts,
                }
    
            # D15-19 gate RELAXED here -- option A's placement (rejected by the developer's ruling):
            # activation checked immediately after ignored, so it can outrank draft_named/not
            # tracked/modified below instead of being confined to the PUBLISHED point only.
            if (
                activation_record is not None
                and source_path is not None
                and activation_record_git_state is not None
                and c.published_activation_record(
                    activation_record,
                    source_path=source_path,
                    record_git_state=activation_record_git_state,
                )
            ):
                return {
                    "classification": c.ACTIVATED,
                    "reason": c.SOURCE_ACTIVATED_BY_PUBLISHED_RECORD,
                    "facts": facts,
                }
    
            if draft_named:
                return {"classification": c.CANDIDATE, "reason": c.SOURCE_DRAFT_NAMED, "facts": facts}
            if not tracked:
                return {"classification": c.CANDIDATE, "reason": c.SOURCE_UNTRACKED, "facts": facts}
            if modified:
                return {
                    "classification": c.CANDIDATE,
                    "reason": c.SOURCE_TRACKED_BUT_MODIFIED,
                    "facts": facts,
                }
            return {
                "classification": c.PUBLISHED,
                "reason": c.SOURCE_COMMITTED_AND_CLEAN,
                "facts": facts,
            }
    
        monkeypatch.setattr(c, "classify_source", neutralised_classify_source)
    
        source_path = "registry/control_catalog.yaml"
        bound_record = {
            "activation_record_path": "generated/demo/activation_record.json",
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        draft_named_facts = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "draft_named": True,
            "read_failed": False,
        }
        draft_result = c.classify_source(
            **draft_named_facts,
            activation_record=bound_record,
            source_path=source_path,
            activation_record_git_state=_RECORD_OWN_PUBLISHED_GIT_STATE,
        )
        # The committed test's own assertion, run against the neutralised (D15-19-violating) gate.
>       assert draft_result["classification"] == c.CANDIDATE, (
            f"D15-19: a draft-named source must never be raised to ACTIVATED by an activation record, "
            f"got {draft_result}"
        )
E       AssertionError: D15-19: a draft-named source must never be raised to ACTIVATED by an activation record, got {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': True, 'read_failed': False}}
E       assert 'ACTIVATED' == 'CANDIDATE'
E         
E         - CANDIDATE
E         + ACTIVATED

C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py:278: AssertionError
=========================== short test summary info ===========================
FAILED ..\..\..\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py::test_neutralised_path_binding_lets_a_record_for_another_path_activate
FAILED ..\..\..\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py::test_neutralised_precedence_lets_activation_resurrect_an_absent_or_ignored_path
FAILED ..\..\..\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b7a6fc48-3d83-4a94-aa01-fb070c6d58f9\scratchpad\red_behavioral_cr06.py::test_neutralised_d15_19_gate_lets_activation_reach_a_candidate_row
============================== 3 failed in 0.09s ==============================
```

Three genuine behavioural failures, one per neutralised control, each an `AssertionError` comparing
the observed `classification` against the expected one -- never a `TypeError` or `ImportError`:

| Committed test | Control neutralised | Observed assertion failure |
|---|---|---|
| `test_an_activation_record_for_another_path_never_activates_this_one` | `published_activation_record`'s `activated_source_path == source_path` check, deleted | `assert 'ACTIVATED' != 'ACTIVATED'` |
| `test_a_missing_or_ignored_path_is_unresolved_even_with_an_activation_record` | precedence: activation moved back to immediately after `read_failed`, above `not exists`/`ignored` (the pre-fix ordering) | `assert 'ACTIVATED' == 'UNRESOLVED'` |
| `test_activation_precedence_matches_the_recorded_d15_19_ruling` | D15-19's PUBLISHED-only gate relaxed to option A's placement (immediately after `ignored`, admitting `CANDIDATE` rows) | `assert 'ACTIVATED' == 'CANDIDATE'` |

Confirmed after this run: `git diff --quiet -- src/hayes_verify/demo0_source_classifier.py
tests/test_demo0_source_classifier.py` still exits `0`. The harness script itself is not committed
and was not added to the repository at any point.

---

## Plan 15-12

### Task 1 — CR-02 / CR-03: membership refusal and invalid-entry refusal

**Command** (the plan's literal `-k` selector, confirmed to select exactly the three intended
tests — `3 failed, 6 deselected`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k "substituted or usable_control_id or distinct_codes"
```

**The RED output, verbatim, observed against the unfixed code:**

```
FFF                                                                      [100%]
================================== FAILURES ===================================
__________ test_the_blocking_reasons_are_distinct_codes_one_per_arm ___________

    def test_the_blocking_reasons_are_distinct_codes_one_per_arm():
        """`len(POPULATION_BLOCKING_REASONS) == 9` and all nine are distinct, and each member is also
        importable as its own module-level constant of the same name. Two arms sharing a code would
        satisfy AUTH-03's "each produces BLOCKED" while violating "its own exact BLOCKING_REASON".
        Renamed from `test_the_eight_blocking_reasons_are_eight_distinct_codes` (CR-02 grew the arm
        count to nine); `POPULATION_ID_SET_MISMATCH` must sit immediately after `POPULATION_LONG` and
        immediately before `POPULATION_CORROBORATOR_DISAGREEMENT` -- PM-01 must stay SHORT, and
        membership is AUTH-03's own requirement rather than a corroboration check."""
>       assert len(g.POPULATION_BLOCKING_REASONS) == 9
E       AssertionError: assert 8 == 9
E        +  where 8 = len(('POPULATION_CATALOG_MALFORMED', 'POPULATION_CONTROLS_KEY_ABSENT', 'POPULATION_CONTROLS_LIST_EMPTY', 'POPULATION_DUPLICATE_IDS', 'POPULATION_ENDPOINT_MISSING', 'POPULATION_SHORT', ...))
E        +    where ('POPULATION_CATALOG_MALFORMED', 'POPULATION_CONTROLS_KEY_ABSENT', 'POPULATION_CONTROLS_LIST_EMPTY', 'POPULATION_DUPLICATE_IDS', 'POPULATION_ENDPOINT_MISSING', 'POPULATION_SHORT', ...) = g.POPULATION_BLOCKING_REASONS

tests\test_demo0_population_gate.py:113: AssertionError
___________ test_a_substituted_id_is_refused_even_at_eighty_unique ____________

    def test_a_substituted_id_is_refused_even_at_eighty_unique():
        """CR-02: a substituted or non-canonical ID that keeps the unique count at 80 must still be
        refused. SHORT/LONG alone cannot catch it (the count never moves), and a corroborator built
        from the same substituted ID set agrees with the catalog exactly, so the corroborator-
        disagreement arm alone cannot catch it either -- only a direct membership check against
        `EXPECTED_CONTROL_IDS` can."""
        base_ids = list(g.EXPECTED_CONTROL_IDS)
        missing_index = base_ids.index("EMS-CTRL-050")
    
        for substitute in ("EMS-CTRL-081", "ems-ctrl-050 ", "EMS-CTRL-50"):
            substituted_ids = list(base_ids)
            substituted_ids[missing_index] = substitute
            assert len(substituted_ids) == 80
            assert len(set(substituted_ids)) == 80
    
            catalog = _synthetic_catalog(substituted_ids)
            corroborator = _synthetic_corroborator(substituted_ids)
            result = g.evaluate_population(catalog, corroborator)
    
>           assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
                substitute,
                result["DEMO_0_STATUS"],
                result["BLOCKING_REASON"],
                result["MISSING_CONTROL_IDS"],
            )
E           AssertionError: ('EMS-CTRL-081', 'READY_FOR_SPECIFICATION', None, ['EMS-CTRL-050'])
E           assert 'READY_FOR_SPECIFICATION' == 'BLOCKED'
E             
E             - BLOCKED
E             + READY_FOR_SPECIFICATION

tests\test_demo0_population_gate.py:162: AssertionError
______ test_an_entry_without_a_usable_control_id_is_refused_as_malformed ______

    def test_an_entry_without_a_usable_control_id_is_refused_as_malformed():
        """CR-03: an entry without a usable string `control_id` must not be silently dropped --
        `extract_control_ids` already collected such entries into `invalid_entry_indices`, but the
        only caller discarded that result. Each malformed shape is appended as an 81st entry (index
        80) and, separately, one shape replaces entry 49 in place, so both an appended and an
        in-place unusable entry are proved refused."""
        base_ids = list(g.EXPECTED_CONTROL_IDS)
    
        malformed_entries = (
            {"name": "no id"},  # key absent
            {"control_id": None},
            {"control_id": 81},
            {"control_id": ""},  # empty
            {"control_id": "   "},  # whitespace-only
            None,  # bare None entry
        )
    
        for malformed_entry in malformed_entries:
            catalog = _synthetic_catalog(base_ids)
            catalog["controls"].append(malformed_entry)
            assert len(catalog["controls"]) == 81
            corroborator = _synthetic_corroborator(base_ids)
    
            result = g.evaluate_population(catalog, corroborator)
>           assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (malformed_entry, result)
E           AssertionError: ({'name': 'no id'}, {'BLOCKING_REASON': None, 'CORROBORATOR_DECLARED_COUNT': 80, 'DEMO_0_STATUS': 'READY_FOR_SPECIFICATION', 'DISCOVERED_CONTROL_COUNT': 80, ...})
E           assert 'READY_FOR_SPECIFICATION' == 'BLOCKED'
E             
E             - BLOCKED
E             + READY_FOR_SPECIFICATION

tests\test_demo0_population_gate.py:202: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_the_blocking_reasons_are_distinct_codes_one_per_arm
FAILED tests/test_demo0_population_gate.py::test_a_substituted_id_is_refused_even_at_eighty_unique
FAILED tests/test_demo0_population_gate.py::test_an_entry_without_a_usable_control_id_is_refused_as_malformed
3 failed, 6 deselected in 0.24s
```

All three fail with a real `AssertionError` on the measured value -- never an `AttributeError` or
`TypeError` on a not-yet-existing symbol, because each test's own first assertion compares
`DEMO_0_STATUS` (an existing constant) before any reference to the not-yet-declared
`POPULATION_ID_SET_MISMATCH`. Case (i) of the substitution test (`EMS-CTRL-081` substituted for
`EMS-CTRL-050`) shows exactly the orchestrator's own CR-02 reproduction: `READY_FOR_SPECIFICATION`
with `MISSING_CONTROL_IDS: ['EMS-CTRL-050']`. The malformed-entry test shows
`READY_FOR_SPECIFICATION` with `DISCOVERED_CONTROL_COUNT: 80` -- the review's own measured result.
The distinct-codes test shows the real count, 8, not yet 9.

### Task 2 — WR-03 / IN-07: unreadable scope_count disagrees; positive path on the blob

**Command** (`-k` selector, confirmed to select exactly the two intended tests — `2 failed, 8
deselected`, no collection error). Captured with `test_the_real_catalog_passes_the_population_gate`
in its RED-step-marker state (Step A of `<behavior>`): the assertion `sources["read_mode"] ==
"BLOB"` was added first, with the load call still `g.load_population_sources(ems_repository_root=
_EMS_ROOT)` (no `commit=`, i.e. still `CANDIDATE` mode) -- observing the marker fail before the
load call itself was changed, per the plan's own RED-first ordering for this test.

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k "unreadable_scope_count or real_catalog_passes"
```

**The RED output, verbatim, observed against the unfixed code:**

```
FF                                                                       [100%]
================================== FAILURES ===================================
______________ test_the_real_catalog_passes_the_population_gate _______________

    def test_the_real_catalog_passes_the_population_gate():
        """The positive path AUTH-03 and CTRL-01 name. Nine separate assertions, not one dict
        equality -- a dict equality produces one uninformative failure message where nine produce a
        diagnosis."""
        sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
>       assert sources["read_mode"] == "BLOB", sources  # IN-07: RED-step marker, corrected below
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AssertionError: {'catalog': {'controls': [{'classification_status': 'PROVISIONAL', 'control_id': 'EMS-CTRL-001', 'control_name': 'Engi...rol_count': 0, 'implicit_carry_forward_performed': False, ...}, 'corroborator_path': 'registry/wave2d/scope.json', ...}
E       assert 'CANDIDATE' == 'BLOB'
E         
E         - BLOB
E         + CANDIDATE

tests\test_demo0_population_gate.py:40: AssertionError
________ test_an_unreadable_scope_count_is_a_corroborator_disagreement ________

    def test_an_unreadable_scope_count_is_a_corroborator_disagreement():
        """WR-03: an absent, `None`, empty-string, numeric-string, `float`, or `bool` `scope_count`
        must disagree, never silently disable the declared-count leg of arm 9. The plain `int` `80`
        must still agree, proving the leg is not simply hard-wired to always refuse."""
        ids = list(g.EXPECTED_CONTROL_IDS)
        catalog = _synthetic_catalog(ids)
    
        unreadable_scope_counts = (
            _UNREADABLE_SCOPE_COUNT_ABSENT,  # key deleted entirely
            None,
            "",  # empty
            "80",
            "79",
            80.0,
            True,
        )
    
        for scope_count in unreadable_scope_counts:
            corroborator: dict = {"controls": [{"control_id": control_id} for control_id in ids]}
            if scope_count is not _UNREADABLE_SCOPE_COUNT_ABSENT:
                corroborator["scope_count"] = scope_count
    
            result = g.evaluate_population(catalog, corroborator)
>           assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
                scope_count,
                result["DEMO_0_STATUS"],
                result["CORROBORATOR_DECLARED_COUNT"],
            )
E           AssertionError: (<object object at 0x0000019BB8F59C20>, 'READY_FOR_SPECIFICATION', None)
E           assert 'READY_FOR_SPECIFICATION' == 'BLOCKED'
E             
E             - BLOCKED
E             + READY_FOR_SPECIFICATION

tests\test_demo0_population_gate.py:249: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_the_real_catalog_passes_the_population_gate
FAILED tests/test_demo0_population_gate.py::test_an_unreadable_scope_count_is_a_corroborator_disagreement
2 failed, 8 deselected in 0.17s
```

Both fail with a real `AssertionError` on the measured value, never an `AttributeError` or
`TypeError`. The positive-path test shows exactly the review's own measurement: `read_mode` is
`CANDIDATE`, not `BLOB`. The scope_count test shows exactly the review's own measurement for the
first case tried (the absent-key sentinel): `READY_FOR_SPECIFICATION` with
`CORROBORATOR_DECLARED_COUNT: None`. After this capture, the positive-path test's load call was
changed to resolve the commit live via `resolve_head_commit` and pass `commit=` to
`load_population_sources` (Step C of `<action>`), and the RED-step marker assertion was folded
into the strengthened assertion block -- the test file diff for this task therefore includes both
the RED-step marker's addition and its own correction, neither committed standalone.

---

## Plan 15-13

### Task 1 — CR-04 / WR-11 / OF-1: the neutralised-gate meta-test and the identity-mutant leg

**Step A first:** `test_every_declared_mutant_is_killed_by_its_named_control`'s body was extracted
into `_sweep_problems(mutants) -> list[str]`, behaviour-preserving. Confirmed exactly as green as
before the refactor:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp -k "not cannot_refuse"
..............                                                           [100%]
14 passed, 1 deselected in 1.22s
```

**1. The meta-test's RED** (the plan's literal `-k` selector, confirmed to select exactly the one
intended test — `1 failed, 14 deselected`, no collection error):

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp -k "cannot_refuse"
F                                                                        [100%]
================================== FAILURES ===================================
__ test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse __

    def test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse() -> None:
        """CR-04's own probe made executable. With the gate's refusal machinery neutralised
        (`POPULATION_BLOCKING_REASONS = ()`), `evaluate_population` can never select a fired arm, so
        `DEMO_0_STATUS` is `READY_FOR_SPECIFICATION` for every mutated input -- a harness whose
        killers genuinely observe refusal must therefore report every declared target as surviving.
        `_sweep_problems(_MUTANTS)` must return exactly one problem per declared target (ten today:
        nine mutants, PM-09 carrying two), each naming its own mutant ID.

        Before this plan's Task 2 fix, this is the RED the reviewer measured directly: most killers
        check derived fields (`MISSING_CONTROL_IDS`, `UNIQUE_CONTROL_IDS`, ...) that are computed
        identically whether or not any arm fires, so they keep "killing" with the gate off; only
        PM-05 and PM-06 inspect `BLOCKING_REASON` and so are the only ones reported surviving --
        2 problems, not 10.
        """
        with apply_mutant(g, "POPULATION_BLOCKING_REASONS", ()):
            problems = _sweep_problems(_MUTANTS)

        total_targets = sum(len(mutant.targets) for mutant in _MUTANTS)
>       assert len(problems) == total_targets, (
            f"expected all {total_targets} declared targets to be reported surviving with the gate's "
            f"refusal machinery disabled, got {len(problems)}: {problems}"
        )
E       AssertionError: expected all 10 declared targets to be reported surviving with the gate's refusal machinery disabled, got 2: ["PM-05 (controls_list_emptied) survived: named killer 'test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals' did not fail", "PM-06 (controls_key_absent) survived: named killer 'test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals' did not fail"]
E       assert 2 == 10
E        +  where 2 = len(["PM-05 (controls_list_emptied) survived: named killer 'test_an_emptied_controls_list_and_an_absent_controls_key_are_t...ived: named killer 'test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals' did not fail"])

tests\test_demo0_population_gate_mutation_kills.py:672: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate_mutation_kills.py::test_the_sweep_reports_every_target_surviving_when_the_gate_cannot_refuse
1 failed, 14 deselected in 0.38s
```

This reproduces the reviewer's own CR-04 measurement exactly: with the gate disabled, only PM-05
and PM-06 are reported surviving (2 of 10 targets), not all 10 -- a real `AssertionError` on the
measured count and content, never an `AttributeError`/`TypeError` on a not-yet-existing symbol
(`_sweep_problems`, `apply_mutant`, and `g.POPULATION_BLOCKING_REASONS` all already exist; only
the *expected* count is wrong against the unfixed sweep logic).

**2. The reviewer's probe itself, run in process** (the venv interpreter's `-c` form, with `tests`
inserted onto `sys.path` so the test module imports; calls the just-extracted, still-unfixed
`_sweep_problems(_MUTANTS)` directly, matching Task 1's Step A instruction verbatim):

```
$ ./.venv/Scripts/python.exe -c "
import sys
sys.path.insert(0, 'tests')
import test_demo0_population_gate_mutation_kills as m
from hayes_verify import demo0_population_gate as g

with m.apply_mutant(g, 'POPULATION_BLOCKING_REASONS', ()):
    problems = m._sweep_problems(m._MUTANTS)

total_targets = sum(len(mutant.targets) for mutant in m._MUTANTS)
print('total_targets', total_targets)
print('problems reported (surviving):', len(problems))
for p in problems:
    print(' -', p)
"
total_targets 10
problems reported (surviving): 2
 - PM-05 (controls_list_emptied) survived: named killer 'test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals' did not fail
 - PM-06 (controls_key_absent) survived: named killer 'test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals' did not fail
```

Direct evidence that with `POPULATION_BLOCKING_REASONS = ()` (the gate can never refuse), the old
harness's sweep logic reports 8 of the 10 declared targets as still "killed" -- PM-01..04, 07, 08,
and both PM-09 legs keep passing their killers even though the gate never refused anything.

**3. The identity leg's non-vacuity probe** (temporarily replaces one killer, in process only,
never committed, with a callable that always raises, and shows
`test_an_identity_mutant_fails_no_killer`'s own body failing under it -- proving that leg is not
vacuous, i.e. it would itself catch an unconditionally-failing harness):

```
$ ./.venv/Scripts/python.exe -c "
import sys
sys.path.insert(0, 'tests')
import test_demo0_population_gate_mutation_kills as m
from hayes_verify import demo0_population_gate as g

original = m.test_a_dropped_id_is_refused_as_a_short_population

def always_fails():
    raise AssertionError('vacuous-harness probe: this killer always fails, regardless of input')

m.test_a_dropped_id_is_refused_as_a_short_population = always_fails
try:
    with m.apply_mutant(g, 'load_population_sources', g.load_population_sources):
        fails = {}
        fails.update(m.run_module_tests(sys.modules['test_demo0_population_gate_mutation_kills']))
        fails.update(m.run_module_tests(m.base_gate_tests))
    try:
        assert fails == {}, f'identity mutant (a no-op) unexpectedly made a killer fail: {fails}'
        print('UNEXPECTED: identity-leg body did NOT fail under the always-failing killer')
    except AssertionError as exc:
        print('EXPECTED: identity-leg body DID fail under the always-failing killer')
        print('AssertionError:', exc)
finally:
    m.test_a_dropped_id_is_refused_as_a_short_population = original
"
EXPECTED: identity-leg body DID fail under the always-failing killer
AssertionError: identity mutant (a no-op) unexpectedly made a killer fail: {'test_a_dropped_id_is_refused_as_a_short_population': 'vacuous-harness probe: this killer always fails, regardless of input'}
```

`test_an_identity_mutant_fails_no_killer` itself passes against the real, unmutated killers
(`14 passed, 1 deselected` above includes it) -- it is not a regression test in the RED-first
sense (nothing changed in `demo0_population_gate.py` that it observes failing), it is the guard
WR-11/OF-1 asked for, and this probe is its own non-vacuity demonstration per the plan's Step C
item 3.

### Task 2 — CR-04 GREEN: gate-observing killers, reason-code-checked sweep, new mutants

**Step G — the proof that the harness now goes RED against a disabled gate, recorded verbatim.**
After every killer was rewritten to fail on the gate's own `DEMO_0_STATUS`/`BLOCKING_REASON`, and
`_sweep_problems` was rewritten to check each target's `expected_reason_code` and
`message_substring` independently against the gate's own `BLOCKING_REASON` (never a killer's own
message), the reviewer's same probe was re-run in process:

```
$ ./.venv/Scripts/python.exe -c "
import sys
sys.path.insert(0, 'tests')
import test_demo0_population_gate_mutation_kills as m
from hayes_verify import demo0_population_gate as g

with m.apply_mutant(g, 'POPULATION_BLOCKING_REASONS', ()):
    problems = m._sweep_problems(m._MUTANTS)

total_targets = sum(len(mutant.targets) for mutant in m._MUTANTS)
print('total_targets', total_targets)
print('problems reported (surviving):', len(problems))
for p in problems:
    print(' -', p)
"
total_targets 15
problems reported (surviving): 15
 - PM-01 (id_dropped) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-02 (id_duplicated) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-03 (endpoint_001_missing) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-04 (endpoint_080_missing) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-05 (controls_list_emptied) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-06 (controls_key_absent) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-07 (population_too_long) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-08 (malformed_shape) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-09 (corroborator_disagrees) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-09 (corroborator_disagrees) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-09 (corroborator_disagrees) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-09 (corroborator_disagrees) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-10 (id_substituted) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-11 (control_id_unusable) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-11 (control_id_unusable) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
```

Now every one of the 15 declared targets (9 mutants, PM-09 carrying 4, PM-11 carrying 2) is
reported surviving with the gate's refusal machinery disabled -- CR-04 closed: a disabled gate can
no longer hide behind a killer that only checked a derived field.

**The post-fix green run of the meta-test itself:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp -k "cannot_refuse"
.                                                                        [100%]
1 passed, 17 deselected in 0.64s
```

**The full file, except the ledger pin (Task 3's own scope), green:**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp -k "not ledger_matches"
.................                                                        [100%]
17 passed, 1 deselected in 4.41s
```

**The nine `PM-NN -> BLOCKING_REASON` transcripts used to set every target's `expected_reason_code`
and `message_substring` in the registry (never predicted), captured in process before the
registry was written, one line per target (15 total):**

```
PM-01 -> BLOCKED | POPULATION_SHORT: observed unique count 79 is short of 80
PM-02 -> BLOCKED | POPULATION_DUPLICATE_IDS: duplicate control IDs: ['EMS-CTRL-017']
PM-03 -> BLOCKED | POPULATION_ENDPOINT_MISSING: missing endpoint ID(s): ['EMS-CTRL-001']
PM-04 -> BLOCKED | POPULATION_ENDPOINT_MISSING: missing endpoint ID(s): ['EMS-CTRL-080']
PM-05 -> BLOCKED | POPULATION_CONTROLS_LIST_EMPTY: the 'controls' list is present but has length 0
PM-06 -> BLOCKED | POPULATION_CONTROLS_KEY_ABSENT: the 'controls' key is missing entirely from the parsed catalog
PM-07 -> BLOCKED | POPULATION_LONG: observed unique count 81 exceeds 80
PM-08 -> BLOCKED | POPULATION_CATALOG_MALFORMED: the parsed catalog is not a dict, or its 'controls' value is present but not a list
PM-09a -> BLOCKED | POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- ID sets differ, symmetric difference: ['EMS-CTRL-055', 'EMS-CTRL-999']
PM-09b -> BLOCKED | POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- declared scope_count 79 disagrees with derived unique count 80
PM-09c -> BLOCKED | POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator declares no readable scope_count (observed: key absent)
PM-09d -> BLOCKED | POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator declares no readable scope_count (observed: '')
PM-10 -> BLOCKED | POPULATION_ID_SET_MISMATCH: missing: ['EMS-CTRL-050']; unexpected: ['EMS-CTRL-081']
PM-11a -> BLOCKED | POPULATION_CATALOG_MALFORMED: catalog entries without a usable string control_id at indices [49]
PM-11b -> BLOCKED | POPULATION_CATALOG_MALFORMED: catalog entries without a usable string control_id at indices [49]
```

`tests/test_demo0_population_gate.py` (10 tests) and `tests/test_portfolio_enforced_claim_gate.py`
(14 tests) both remain green after these changes, confirmed separately.

## Plan 15-14

### Task 1

Command run against the unfixed `src/hayes_verify/demo0_component_discovery.py`:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py --basetemp=.pytest-temp -k "unreadable_symbol or non_utf8 or unreadable_folded_sibling or empty_search_space_is_unresolved"
```

All four new tests failed, each on the behavioural assertion (not on a missing name/attribute):

```
FFFF                                                                     [100%]
================================== FAILURES ===================================
___________ test_an_unreadable_symbol_file_is_unresolved_not_absent ___________
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
>   assert result["status"] == demo0_component_discovery.UNRESOLVED
E   AssertionError: assert 'absent' == 'unresolved'
E
E     - unresolved
E     + absent
tests\test_demo0_component_discovery.py:233: AssertionError
_______________ test_a_non_utf8_file_is_unresolved_not_a_crash ________________
    monkeypatch.setitem(demo0_component_discovery._RESOLVERS, "schema_id", _raise)
    ...
>   result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
src\hayes_verify\demo0_component_discovery.py:760: in discover_component
    paths, search_error, search_commands = resolver(declaration.signature, repository_root)
    def _raise(_signature, _repository_root):
>       raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "synthetic invalid byte for WR-09")
E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: synthetic invalid byte for WR-09
tests\test_demo0_component_discovery.py:247: UnicodeDecodeError
_________ test_an_unreadable_folded_sibling_is_unresolved_not_absent __________
    result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
>   assert result["status"] == demo0_component_discovery.UNRESOLVED
E   AssertionError: assert 'absent' == 'unresolved'
E
E     - unresolved
E     + absent
tests\test_demo0_component_discovery.py:306: AssertionError
______ test_an_empty_search_space_is_unresolved_even_without_assertions _______
    monkeypatch.setattr(demo0_component_discovery, "_python_files", lambda base: ())
    ...
>   result = demo0_component_discovery.discover_component(declaration, repository_root=_REPO_ROOT)
src\hayes_verify\demo0_component_discovery.py:760: in discover_component
    paths, search_error, search_commands = resolver(declaration.signature, repository_root)
    def _resolve_module_symbol(...):
        files = _python_files(base)
>       assert files, "module-symbol search space empty under src/hayes_verify -- vacuous derivation"
               ^^^^^
E   AssertionError: module-symbol search space empty under src/hayes_verify -- vacuous derivation
src\hayes_verify\demo0_component_discovery.py:506: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_component_discovery.py::test_an_unreadable_symbol_file_is_unresolved_not_absent
FAILED tests/test_demo0_component_discovery.py::test_a_non_utf8_file_is_unresolved_not_a_crash
FAILED tests/test_demo0_component_discovery.py::test_an_unreadable_folded_sibling_is_unresolved_not_absent
FAILED tests/test_demo0_component_discovery.py::test_an_empty_search_space_is_unresolved_even_without_assertions
4 failed, 7 deselected in 0.22s
```

Each failure is a genuine behavioural mismatch (`absent` recorded instead of `unresolved`, or an
uncaught `UnicodeDecodeError`/`AssertionError` escaping `discover_component`), not a
missing-name/`TypeError`/`ImportError` shape failure.

### Task 2

Command run against the unfixed `tests/test_demo0_phase_governance.py`:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp -k "option_flags or binds_only or reached_by"
```

The flags test failed on its first behavioural assertion (pytest stops at the first `assert` in
the loop), naming the unflagged interpreter-plus-option-flags form; the reach test and the
false-positive control both passed unchanged, as expected -- the reach test's new summaries leg
does not change behaviour on the current tree, and the control's bound/prose forms were never at
risk:

```
.F.                                                                      [100%]
================================== FAILURES ===================================
_ test_the_detector_flags_option_flags_the_py_launcher_and_foreign_interpreters _
    for line in offending_lines:
        offenders = _bare_python_invocations(line)
>       assert offenders, f"expected an offender for: {line!r}"
E       AssertionError: expected an offender for: 'python -u -m pytest tests/'
E       assert ()
tests\test_demo0_phase_governance.py:181: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_phase_governance.py::test_the_detector_flags_option_flags_the_py_launcher_and_foreign_interpreters
1 failed, 2 passed, 3 deselected in 0.10s
```

A supplementary in-process probe (recorded here, not committed as test code) drove every one of
the seven offender forms individually against the unfixed `_bare_python_invocations` to confirm
none is a coincidental single-assertion artifact -- all seven are unflagged on current code:

```
'python -u -m pytest tests/' -> ()
'py -m pytest tests/' -> ()
'py -3 scripts/x.py' -> ()
'python -X utf8 scripts/x.py' -> ()
'../hayes-aa4-runtime-promotion/.venv/Scripts/python.exe -m pytest tests/' -> ()
'C:/Python312/Scripts/python -m pytest' -> ()
'../.venv/Scripts/python.exe -m x' -> ()
```

The reach-test non-vacuity probe -- `_scanned_files` monkeypatched in-process to omit summaries,
confirming `test_every_phase_fifteen_plan_is_reached_by_the_scanner`'s new independent-summaries
leg would actually fail if the scanner silently dropped `_SUMMARY_GLOB` (recorded here, not
committed as test code):

```
AssertionError: summary files not reached by the scanner: ['15-01-SUMMARY.md', '15-02-SUMMARY.md', '15-03-SUMMARY.md', '15-04-SUMMARY.md', '15-05-SUMMARY.md', '15-06-SUMMARY.md', '15-07-SUMMARY.md', '15-08-SUMMARY.md', '15-09-SUMMARY.md', '15-10-SUMMARY.md', '15-11-SUMMARY.md', '15-12-SUMMARY.md', '15-13-SUMMARY.md']
```

## Plan 15-15

### Task 1

Eleven negative controls plus the committed-record positive control were written against the
widened fixture (`_minimal_valid_record()` now carries 11 source-ledger rows and 80 canonical
`VALIDATED_CONTROL_IDS`, both confirmed to keep the pre-existing 19 tests green against the
**unfixed** schema first). The schema was then reverted to its exact last-committed state (`git
diff --quiet` confirmed clean) before this run, so every observation below is against the
genuinely unfixed schema, not a partially-tightened one.

Command run against the unfixed `schemas/demo0_authority_record.schema.json`:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py --basetemp=.pytest-temp -k "test_a_ready_record_with_a_blocking_reason_is_rejected or test_a_ready_record_without_eighty_validated_ids_is_rejected or test_a_ready_record_with_missing_or_duplicate_ids_is_rejected or test_a_ready_record_with_a_count_other_than_eighty_is_rejected or test_a_blocked_record_carrying_validated_ids_is_rejected or test_a_non_canonical_validated_control_id_is_rejected or test_an_empty_or_short_source_ledger_is_rejected or test_an_admitted_candidate_or_unresolved_row_is_rejected or test_a_non_null_provider_error_is_rejected or test_two_component_rows_with_the_same_spec_item_are_rejected or test_a_null_latest_tag_validates_and_an_empty_one_is_rejected or test_the_committed_record_still_validates_under_the_tightened_schema"
```

All twelve rejection cases (eleven named tests, one parametrized into two) failed with `DID NOT
RAISE` -- the unfixed schema validates every one of these internally contradictory records -- and
the thirteenth (the committed record still validating) passed unchanged, as expected. The
null-`latest_tag` case failed in the opposite direction: the unfixed schema currently *rejects*
`None` (WR-14's own defect), so its RED is an unexpected raise rather than a missing one:

```
FFFFFFFFFFFF.                                                            [100%]
================================== FAILURES ===================================
___________ test_a_ready_record_with_a_blocking_reason_is_rejected ____________

    def test_a_ready_record_with_a_blocking_reason_is_rejected():
        record = copy.deepcopy(_minimal_valid_record())
        record["population_gate_result"]["BLOCKING_REASON"] = "POPULATION_CATALOG_UNREADABLE"
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:342: Failed
________ test_a_ready_record_without_eighty_validated_ids_is_rejected _________

    def test_a_ready_record_without_eighty_validated_ids_is_rejected():
        canonical = list(EXPECTED_CONTROL_IDS)

        empty_record = copy.deepcopy(_minimal_valid_record())
        empty_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = []
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:351: Failed
________ test_a_ready_record_with_missing_or_duplicate_ids_is_rejected ________

    def test_a_ready_record_with_missing_or_duplicate_ids_is_rejected():
        missing_record = copy.deepcopy(_minimal_valid_record())
        missing_record["population_gate_result"]["MISSING_CONTROL_IDS"] = ["EMS-CTRL-081"]
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:371: Failed
_______ test_a_ready_record_with_a_count_other_than_eighty_is_rejected ________

    def test_a_ready_record_with_a_count_other_than_eighty_is_rejected():
        discovered_record = copy.deepcopy(_minimal_valid_record())
        discovered_record["population_gate_result"]["DISCOVERED_CONTROL_COUNT"] = 0
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:383: Failed
__________ test_a_blocked_record_carrying_validated_ids_is_rejected ___________

    def test_a_blocked_record_carrying_validated_ids_is_rejected():
        validated_record = _blocked_record()
        validated_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ["EMS-CTRL-001"]
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:400: Failed
_ test_a_non_canonical_validated_control_id_is_rejected[lowercase-trailing-space] _

bad_id = 'ems-ctrl-050 '

    @pytest.mark.parametrize(
        "bad_id",
        ["ems-ctrl-050 ", "EMS-CTRL-50"],
        ids=["lowercase-trailing-space", "two-digit"],
    )
    def test_a_non_canonical_validated_control_id_is_rejected(bad_id):
        record = copy.deepcopy(_minimal_valid_record())
        ids = list(record["population_gate_result"]["VALIDATED_CONTROL_IDS"])
        ids[49] = bad_id
        assert len(ids) == 80
        record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ids
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:425: Failed
______ test_a_non_canonical_validated_control_id_is_rejected[two-digit] _______

bad_id = 'EMS-CTRL-50'

    @pytest.mark.parametrize(
        "bad_id",
        ["ems-ctrl-050 ", "EMS-CTRL-50"],
        ids=["lowercase-trailing-space", "two-digit"],
    )
    def test_a_non_canonical_validated_control_id_is_rejected(bad_id):
        record = copy.deepcopy(_minimal_valid_record())
        ids = list(record["population_gate_result"]["VALIDATED_CONTROL_IDS"])
        ids[49] = bad_id
        assert len(ids) == 80
        record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ids
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:425: Failed
______________ test_an_empty_or_short_source_ledger_is_rejected _______________

    def test_an_empty_or_short_source_ledger_is_rejected():
        empty_record = copy.deepcopy(_minimal_valid_record())
        empty_record["source_ledger"] = []
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:432: Failed
__________ test_an_admitted_candidate_or_unresolved_row_is_rejected ___________

    def test_an_admitted_candidate_or_unresolved_row_is_rejected():
        admitted_candidate = copy.deepcopy(_minimal_valid_record())
        admitted_candidate["source_ledger"][0]["classification"] = "CANDIDATE"
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:445: Failed
_________________ test_a_non_null_provider_error_is_rejected __________________

    def test_a_non_null_provider_error_is_rejected():
        hayes_verify_record = copy.deepcopy(_minimal_valid_record())
        hayes_verify_record["hayes_verify"]["provider_error"] = "COMMIT_RESOLUTION_FAILED"
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:470: Failed
________ test_two_component_rows_with_the_same_spec_item_are_rejected _________

    def test_two_component_rows_with_the_same_spec_item_are_rejected():
        duplicated_record = copy.deepcopy(_minimal_valid_record())
        duplicated_record["component_inventory"][1]["spec_item"] = 1
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:482: Failed
________ test_a_null_latest_tag_validates_and_an_empty_one_is_rejected ________

    def test_a_null_latest_tag_validates_and_an_empty_one_is_rejected():
        """The RED runs in the opposite direction from every other test in this file: today's schema
        *rejects* the legitimate tagless answer (WR-14). After the fix, `None` must validate and only
        the empty string must be rejected."""
        null_record = copy.deepcopy(_minimal_valid_record())
        null_record["ems"]["latest_tag"] = None
>       assert list(Draft202012Validator(_schema()).iter_errors(null_record)) == []
E       assert [<ValidationE...pe 'string'">] == []
E
E         Left contains one more item: <ValidationError: "None is not of type 'string'">
E         Use -v to get more diff

tests\test_demo0_authority_record_schema.py:498: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_ready_record_with_a_blocking_reason_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_ready_record_without_eighty_validated_ids_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_ready_record_with_missing_or_duplicate_ids_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_ready_record_with_a_count_other_than_eighty_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_blocked_record_carrying_validated_ids_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_non_canonical_validated_control_id_is_rejected[lowercase-trailing-space]
FAILED tests/test_demo0_authority_record_schema.py::test_a_non_canonical_validated_control_id_is_rejected[two-digit]
FAILED tests/test_demo0_authority_record_schema.py::test_an_empty_or_short_source_ledger_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_an_admitted_candidate_or_unresolved_row_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_non_null_provider_error_is_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_two_component_rows_with_the_same_spec_item_are_rejected
FAILED tests/test_demo0_authority_record_schema.py::test_a_null_latest_tag_validates_and_an_empty_one_is_rejected
12 failed, 1 passed, 19 deselected in 0.26s
```

After tightening the schema (Step C) and reapplying it, the full file -- `./.venv/Scripts/python.exe
-m pytest -q tests/test_demo0_authority_record_schema.py --basetemp=.pytest-temp` -- reports `32
passed, 0 failed` (19 pre-existing + 13 new). The committed record's own positive control
(`test_the_committed_record_still_validates_under_the_tightened_schema`) and the pre-existing
`tests/test_demo0_authority_record.py::test_the_committed_record_validates_against_the_committed_schema`
both pass unchanged, confirming the currently committed `generated/demo/demo_0_authority_record.json`
still validates under the tightened schema -- measured, not assumed.

### Task 2

`test_no_required_field_is_a_placeholder`'s inline body was extracted into `_placeholder_offences`
with **identical** logic first (Step A), and the pre-existing test confirmed green against it
unchanged -- the refactor alone changed nothing observable. The new non-vacuity test was then
written and run against this still-unfixed helper (before Step C's tightening):

Command run against the unfixed `_placeholder_offences`:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes"
```

pytest stops at the first failing assertion in the sequence (the same convention prior plans in
this document recorded), so the RED is the first sub-case -- a populated
`hayes_verify.provider_error` is not flagged, because the unfixed helper never inspects
`provider_error` at all:

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 10 items / 9 deselected / 1 selected

tests\test_demo0_authority_record.py F                                   [100%]

================================== FAILURES ===================================
_ test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes _

    def test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes() -> None:
        """IN-06 / WR-04: `_placeholder_offences` must flag (a) a populated
        `hayes_verify.provider_error`, (b) a populated `ems.provider_error`, (c) a component whose OWN
        declaration ships non-empty `notes` but whose record carries an exact-empty string, and (d)
        the declared-empty component's `notes` written as whitespace-only -- each mutation of the
        committed record yields at least one offence naming its path, and the unmutated committed
        record yields none. Every declared-empty/non-empty component is read from `DECLARED_COMPONENTS`
        itself, never hard-coded."""
        baseline = _record()
        assert _placeholder_offences(baseline) == []

        populated_hayes_verify_error = copy.deepcopy(baseline)
        populated_hayes_verify_error["hayes_verify"]["provider_error"] = "COMMIT_RESOLUTION_FAILED"
>       assert _placeholder_offences(populated_hayes_verify_error), (
            "a populated hayes_verify.provider_error must be flagged"
        )
E       AssertionError: a populated hayes_verify.provider_error must be flagged
E       assert []
E        +  where [] = _placeholder_offences({'component_inventory': [{'declared_paths': ['src/hayes_verify/cli.py'], 'discovered_paths': ['src/hayes_verify/cli.py...8-milestone', 'commit': 'bf1491e47faca1e842103645509d8893012d3ec6', 'provider_error': 'COMMIT_RESOLUTION_FAILED'}, ...})

tests\test_demo0_authority_record.py:168: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_the_placeholder_sweep_rejects_a_populated_provider_error_and_whitespace_notes
======================= 1 failed, 9 deselected in 0.20s =======================
```

A supplementary in-process probe (recorded here, not committed as test code) reconstructed the
unfixed helper verbatim in a scratch script and drove all four sub-cases over the committed record
directly, isolating each from the others, to confirm none is a coincidental single-assertion
artifact -- baseline and all four mutations are unflagged (`[]`) on the unfixed logic. The
declaration lookups resolved to spec_item 1 (`CLI`, the first `DECLARED_COMPONENTS` entry whose
own `notes` is non-empty) and spec_item 6 (`generic collectors`, the first whose own `notes` is
`""`), never hard-coded:

```
baseline -> []
hayes_verify.provider_error populated -> []
ems.provider_error populated -> []
non-empty-declaration (spec_item=1) component emptied to "" -> []
declared-empty (spec_item=6) component set to whitespace-only "   " -> []
```

After tightening `_placeholder_offences` (Step C) -- restricting the `.notes` exemption to
`value == ""` exactly, gated on the row's own `DECLARED_COMPONENTS` entry also carrying `notes ==
""`, and adding the two `provider_error` checks -- the full file --
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-- reports `10 passed, 0 failed` (9 pre-existing + 1 new). `grep -n "def _placeholder_offences"`
returns exactly one line; `grep -n "value.strip().upper()"` still appears (general placeholder
normalization for non-`.notes` leaves) but no longer feeds the notes exemption, which now reads
`if notes == "" and declared_notes == "":`.

---

## Plan 15-16

### Task 1 — CR-05 / WR-15 / IN-02: blob-only population authority, and the record says where it came from

**Command** (the two record-level tests, run directly by name -- `2 failed`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "unresolved_ems_commit or load_failure" -v
```

**The RED output, verbatim, observed against the unfixed `build_authority_record` (before Steps
B/C's edits) -- both tests already written per Step A, no other change made yet:**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 12 items / 10 deselected / 2 selected

tests\test_demo0_authority_record.py FF                                  [100%]

================================== FAILURES ===================================
__________ test_an_unresolved_ems_commit_blocks_the_population_gate ___________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001FA93746BA0>

    def test_an_unresolved_ems_commit_blocks_the_population_gate(monkeypatch) -> None:
        ...
        record = demo0_authority_record.build_authority_record(
            hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
        )
        gate = record["population_gate_result"]
>       assert gate["DEMO_0_STATUS"] == "BLOCKED", (provider_error, gate)
E       AssertionError: ('COMMIT_RESOLUTION_FAILED', {'BLOCKING_REASON': None, 'CORROBORATOR_DECLARED_COUNT': 80, 'DEMO_0_STATUS': 'READY_FOR_SPECIFICATION', 'DISCOVERED_CONTROL_COUNT': 80, ...})
E       assert 'READY_FOR_SPECIFICATION' == 'BLOCKED'
E
E         - BLOCKED
E         + READY_FOR_SPECIFICATION

tests\test_demo0_authority_record.py:371: AssertionError
_____ test_a_population_load_failure_is_recorded_under_its_own_load_error _____

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001FA937EE870>

    def test_a_population_load_failure_is_recorded_under_its_own_load_error(monkeypatch) -> None:
        ...
        record = demo0_authority_record.build_authority_record(
            hayes_repository_root=REPO_ROOT, ems_repository_root=REPO_ROOT.parent / "ems"
        )
        gate = record["population_gate_result"]
        assert gate["DEMO_0_STATUS"] == "BLOCKED", gate
        assert gate["BLOCKING_REASON"] is not None
>       assert gate["BLOCKING_REASON"].startswith(load_error), gate["BLOCKING_REASON"]
E       AssertionError: POPULATION_CATALOG_MALFORMED: the parsed catalog is not a dict, or its 'controls' value is present but not a list
E       assert False
E        +  where False = <built-in method startswith of str object at 0x000001FA93804C10>('LOAD_CATALOG_PARSE_FAILED: synthetic')
E        +    where <built-in method startswith of str object at 0x000001FA93804C10> = "POPULATION_CATALOG_MALFORMED: the parsed catalog is not a dict, or its 'controls' value is present but not a list".startswith

tests\test_demo0_authority_record.py:411: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_an_unresolved_ems_commit_blocks_the_population_gate
FAILED tests/test_demo0_authority_record.py::test_a_population_load_failure_is_recorded_under_its_own_load_error
====================== 2 failed, 10 deselected in 0.51s =======================
```

Both fail on behaviour exactly as `<behavior>` predicts: the unresolved-commit capture shows
`READY_FOR_SPECIFICATION` computed from the working-tree read of `../ems`'s real registry files
(the exact CR-05 fail-open), and the load-failure capture shows `BLOCKING_REASON` starting
`POPULATION_CATALOG_MALFORMED` instead of the named `load_error` (the exact WR-15 collapse).
Neither is a collection or import error.

**Command** (the gate-level pure test, run by name -- `1 failed`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k "non_blob_population_read" -v
```

**The RED output, verbatim, observed against the unfixed gate module (`evaluate_authoritative_
population` does not exist yet):**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 11 items / 10 deselected / 1 selected

tests\test_demo0_population_gate.py F                                    [100%]

================================== FAILURES ===================================
_____________ test_a_non_blob_population_read_is_never_authority ______________

    def test_a_non_blob_population_read_is_never_authority():
        ...
        working_tree_sources = g.load_population_sources(ems_repository_root=_EMS_ROOT, commit=None)
        assert working_tree_sources["load_error"] is None, working_tree_sources
        assert working_tree_sources["catalog"] is not None

>       working_tree_result = g.evaluate_authoritative_population(
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            working_tree_sources, commit="0" * 40
        )
E       AttributeError: module 'hayes_verify.demo0_population_gate' has no attribute 'evaluate_authoritative_population'

tests\test_demo0_population_gate.py:340: AttributeError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority
====================== 1 failed, 10 deselected in 0.16s =======================
```

Sanctioned by `<behavior>`: "RED on current code (function absent -- record as observed)" -- the
new public function this task adds does not exist yet, so an `AttributeError` naming exactly that
symbol is the correct RED shape, proving the API surface rather than misclassifying content.

**Schema negative control, RED impossible against the tracked schema -- neutralised instead
(repository override 7's sanctioned method).** `test_a_ready_record_with_a_load_error_or_a_non_blob_
read_is_rejected` mutates `population_gate_result.load_error`/`read_mode`, both of which are new
fields this task adds to the schema (Step D) *and* to `_minimal_valid_record()`'s own fixture in the
same step. A genuine pre-fix RED against the tracked `schemas/demo0_authority_record.schema.json`
is therefore impossible without also reverting the fixture to omit the two new keys -- and doing
that would make the mutation fail for the unrelated reason "unknown key rejected by
`additionalProperties: false`", not for the semantic reason this test names. Instead, after Step D's
schema edit landed, a throwaway scratch script (never committed, lives under the session
scratchpad, not under `tests/`) --
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/b7a6fc48-3d83-4a94-aa01-fb070c6d58f9/scratchpad/red_neutralized_cr05_schema.py`
-- takes the FINAL (already-fixed) schema, deep-copies it, and neutralises exactly the one
constraint each leg guards (deletes the READY `if`/`then`'s own `load_error: {"const": null}` for
leg 1; replaces `read_mode`'s `const: "blob"` with a permissive `type` for leg 2), then re-runs the
exact mutation the committed test performs against each neutralised copy. Neither
`schemas/demo0_authority_record.schema.json` nor
`tests/test_demo0_authority_record_schema.py` is written to by this script -- confirmed by
`git diff --quiet -- schemas/demo0_authority_record.schema.json
tests/test_demo0_authority_record_schema.py` before and after running it (both times the only
diff present is this task's own intentional implementation edit, not anything the script wrote).

**Command:**

```
./.venv/Scripts/python.exe "<scratchpad>/red_neutralized_cr05_schema.py"
```

**Output, verbatim:**

```
=== Leg 1: load_error neutralised (READY if/then's load_error const removed) ===
READY record with load_error set, against neutralised schema: 0 errors
CONFIRMED VACUOUS WITHOUT THE FIX: a READY record carrying a non-null load_error VALIDATES when the READY if/then's own load_error const is absent.

=== Leg 2: read_mode neutralised (const 'blob' replaced by permissive type) ===
record with read_mode='working_tree', against neutralised schema: 0 errors
CONFIRMED VACUOUS WITHOUT THE FIX: a record carrying read_mode='working_tree' VALIDATES when read_mode's own const 'blob' is absent.
record with read_mode=None, against neutralised schema: 0 errors
CONFIRMED VACUOUS WITHOUT THE FIX: a record carrying read_mode=None (never measured) VALIDATES when read_mode's own const 'blob' is absent.

=== Sanity: the SAME three mutations against the REAL (unneutralised) schema ===
load_error set: REJECTED (correct)
read_mode='working_tree': REJECTED (correct)
read_mode=None: REJECTED (correct)
```

Each neutralised leg validates with zero errors (proving the specific control, when absent, lets
the invalid record through), and the sanity check at the bottom confirms the same three mutations
are correctly rejected by the real, unneutralised, already-committed-to-tree schema -- so the
committed test genuinely exercises a control that fires, not a vacuous `pytest.raises` that would
pass regardless.

**Deviation (Rule 1, out-of-plan file, disclosed here rather than only in the SUMMARY):**
`tests/test_demo0_population_gate_mutation_kills.py` is not in this plan's `files_modified`, but its
module-scope assertion `assert _REAL_SOURCES["read_mode"] == "BLOB"` (line 222) executes at
collection time and would fail every test in the file the moment `load_population_sources` stopped
emitting the literal `"BLOB"` -- a direct, mechanical consequence of the IN-02 vocabulary rename,
not a new behaviour. Updated to `assert _REAL_SOURCES["read_mode"] == g.READ_MODE_BLOB` so the file
reads the renamed constant rather than the retired literal; no other line in that file changed.

### Task 2 — IN-01 / IN-04 / WR-06 / WR-07: validating writer, named entry point, structured path classifications, named count unit

**Command** (the four new tests, run by name -- `4 failed`, no collection error):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "writer_refuses or reproducible_from_its_named_entry_point or structured_path_classifications or dirty_count_unit_is_named" -v
```

**The RED output, verbatim, observed against the unfixed module (before any of Steps B-D's edits):**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 16 items / 12 deselected / 4 selected

tests\test_demo0_authority_record.py FFFF                                [100%]

================================== FAILURES ===================================
_______________ test_the_writer_refuses_a_schema_invalid_record _______________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_writer_refuses_a_sche0')

    def test_the_writer_refuses_a_schema_invalid_record(tmp_path) -> None:
        ...
>       with pytest.raises(demo0_authority_record.AuthorityRecordInvalidError):
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: module 'hayes_verify.demo0_authority_record' has no attribute 'AuthorityRecordInvalidError'

tests\test_demo0_authority_record.py:444: AttributeError
_________ test_the_record_is_reproducible_from_its_named_entry_point __________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_record_is_reproducibl0')

    def test_the_record_is_reproducible_from_its_named_entry_point(tmp_path) -> None:
        ...
>       assert demo0_authority_record.DEFAULT_OUTPUT_PATH.as_posix().endswith(
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            "generated/demo/demo_0_authority_record.json"
        ), demo0_authority_record.DEFAULT_OUTPUT_PATH
E       AttributeError: module 'hayes_verify.demo0_authority_record' has no attribute 'DEFAULT_OUTPUT_PATH'

tests\test_demo0_authority_record.py:454: AttributeError
________ test_every_component_carries_structured_path_classifications _________

    def test_every_component_carries_structured_path_classifications() -> None:
        ...
        for component in components:
>           classifications = component["discovered_path_classifications"]
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           KeyError: 'discovered_path_classifications'

tests\test_demo0_authority_record.py:480: KeyError
_____________________ test_the_dirty_count_unit_is_named ______________________

    def test_the_dirty_count_unit_is_named() -> None:
        ...
>       assert fresh["ems"]["dirty_path_count_unit"] == DIRTY_PATH_COUNT_UNIT
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       KeyError: 'dirty_path_count_unit'

tests\test_demo0_authority_record.py:510: KeyError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_the_writer_refuses_a_schema_invalid_record
FAILED tests/test_demo0_authority_record.py::test_the_record_is_reproducible_from_its_named_entry_point
FAILED tests/test_demo0_authority_record.py::test_every_component_carries_structured_path_classifications
FAILED tests/test_demo0_authority_record.py::test_the_dirty_count_unit_is_named
====================== 4 failed, 12 deselected in 7.09s =======================
```

All four fail exactly as `<behavior>` predicts: two `AttributeError`s naming the not-yet-existing
symbols (`AuthorityRecordInvalidError`, `DEFAULT_OUTPUT_PATH` -- sanctioned "function/symbol absent"
shape), and two `KeyError`s naming the not-yet-existing composed keys
(`discovered_path_classifications`, `dirty_path_count_unit` -- sanctioned "key absent" shape). None
is a collection or import error.

**Schema negative control, genuine RED via a two-phase structural-then-semantic edit (no
neutralisation needed this time).** Unlike Task 1's `read_mode`/`load_error` negative control,
`test_a_component_path_classification_outside_the_vocabulary_is_rejected` was made genuinely
RED-observable by splitting Step E into two edits: first, `discovered_path_classifications` was
added to the schema and to `_minimal_valid_record()`'s fixture as a **permissive** field
(`classification`/`reason` typed as plain `{"type": "string"}`, no `enum` yet) -- confirmed the full
schema test file still passes 34/34 (1 deselected) at this intermediate state, so the addition is
purely structural. Only then was the new test written and run, genuinely RED against the permissive
schema (no chicken-and-egg fixture problem, because the fixture already carries the field by this
point):

**Command:**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py --basetemp=.pytest-temp -k "dirty_count_unit_schema_const or component_path_classification_outside_the_vocabulary" -v
```

**Output, verbatim, observed against the permissive (structural-only) schema:**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 37 items / 35 deselected / 2 selected

tests\test_demo0_authority_record_schema.py .F                           [100%]

================================== FAILURES ===================================
___ test_a_component_path_classification_outside_the_vocabulary_is_rejected ___

    def test_a_component_path_classification_outside_the_vocabulary_is_rejected():
        ...
        classification_record["component_inventory"][0]["discovered_path_classifications"][0][
            "classification"
        ] = "NOT_A_REAL_CLASSIFICATION"
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:556: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_component_path_classification_outside_the_vocabulary_is_rejected
================= 1 failed, 1 passed, 35 deselected in 0.18s ==================
```

A genuine behavioural RED -- the permissive `{"type": "string"}` field accepts
`"NOT_A_REAL_CLASSIFICATION"` with zero schema errors, so `pytest.raises(ValidationError)` finds
nothing to catch. `test_the_dirty_count_unit_schema_const_matches_the_reader_constant` passed
immediately (`.` in the dot line above) -- it is a value-equality sanity assertion comparing two
already-correct constants, not itself a control under test, so no RED capture applies to it. After
tightening `classification`/`reason` to their closed enums (the second half of Step E), the same
command reports `2 passed, 35 deselected`.

---

## Plan 15-17

### Task 1 -- `tests/test_demo0_review_dispositions.py`'s four gates over the disposition record

**Command** (the whole new file, no `-k`; all four tests collected):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp -v
```

**The RED output, verbatim, observed against the tree before
`15-REVIEW-DISPOSITIONS.md` existed** (Step A already wrote all four tests and every parser
helper -- `_review_ids`, `_disposition_rows`, `_citations`, `_defines_test`, `_id_gap`,
`_synthetic_table` -- in one pass, per the plan's own Step A instruction):

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 4 items

tests\test_demo0_review_dispositions.py::test_every_review_finding_is_dispositioned_exactly_once FAILED [ 25%]
tests\test_demo0_review_dispositions.py::test_every_closed_disposition_names_a_test_that_exists FAILED [ 50%]
tests\test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit PASSED [ 75%]
tests\test_demo0_review_dispositions.py::test_the_disposition_parser_reports_a_missing_and_an_undeclared_row PASSED [100%]

================================== FAILURES ===================================
___________ test_every_review_finding_is_dispositioned_exactly_once ___________
...
>       disposition_text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
E       FileNotFoundError: [Errno 2] No such file or directory:
'C:\\temp\\standars\\hayes-verify\\.planning\\phases\\15-authority-resolution-discovery\\15-REVIEW-DISPOSITIONS.md'
___________ test_every_closed_disposition_names_a_test_that_exists ____________
>       disposition_text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
E       FileNotFoundError: [Errno 2] No such file or directory:
'C:\\temp\\standars\\hayes-verify\\.planning\\phases\\15-authority-resolution-discovery\\15-REVIEW-DISPOSITIONS.md'
=========================== short test summary info ===========================
FAILED tests/test_demo0_review_dispositions.py::test_every_review_finding_is_dispositioned_exactly_once
FAILED tests/test_demo0_review_dispositions.py::test_every_closed_disposition_names_a_test_that_exists
2 failed, 2 passed in 0.16s
```

**Correction against the plan's own narrative, disclosed rather than silently matched.** The
plan's Step B text reads "the three document tests fail because the document is absent." Only
**two** fail here, not three -- `test_the_original_review_is_byte_unchanged_since_its_commit`
passes today (as the plan's own Step B parenthetical separately and correctly states: "Passes
today; its non-vacuity is shown by the in-process probe in Step C"), and
`test_the_disposition_parser_reports_a_missing_and_an_undeclared_row` is **self-contained** --
it drives `_disposition_rows`/`_id_gap` against two synthetic in-test strings and never reads
`15-REVIEW-DISPOSITIONS.md` at all, so the document's absence cannot fail it. Both `_id_gap` and
`_disposition_rows` were already written correctly in Step A (the plan's own instruction --
"write the test file with the four tests and small parsers" -- puts the parsers in the same
pass as the tests), so this test passed the first time it was ever run, not after a later fix.
Measured, not assumed: re-run in isolation below, confirming it is not accidentally skipped or
vacuously collected.

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp -k "reports_a_missing_and_an_undeclared_row" -v
```

```
collected 4 items / 3 deselected / 1 selected
tests\test_demo0_review_dispositions.py::test_the_disposition_parser_reports_a_missing_and_an_undeclared_row PASSED [100%]
1 passed, 3 deselected in 0.15s
```

### Task 1 -- Step C: immutability test non-vacuity probe (in-process, never committed)

A one-byte-mutated copy of `15-REVIEW.md`, written to a throwaway temp file (the tracked file
itself was never touched -- `git diff --quiet -- .planning/phases/15-authority-resolution-discovery/15-REVIEW.md`
held throughout), hashed with the same read-only `git hash-object --no-optional-locks` call the
test itself uses, and compared against the real committed blob:

```
committed_hash cb4c19741a961020c5b6928010633014a8ce52a2
mutated_hash 379f5f783a4b2c5656a588a54fd7f770889934b9
ASSERTION would fail (mutated != committed)? True
```

The two hashes differ, so `test_the_original_review_is_byte_unchanged_since_its_commit` would
genuinely fail (not pass vacuously) against a mutated file -- its green result against the real,
unmutated working tree is not a vacuous pass.

### Task 1 -- IN-01 neutralised-control probe (repository override 7's sanctioned fallback,
never committed)

`15-REVIEW-DISPOSITIONS.md`'s IN-01 row closes on `write_authority_record`'s validating refusal.
The orchestrator's OF-11 lead observed that plan 15-16's *original* RED capture for IN-01 was
API-shape only (`AttributeError: ... has no attribute ...`, proving the symbol didn't exist yet,
not that the check itself refuses on behaviour) and asked this plan to either add a
neutralised-control RED or disposition the gap explicitly. A throwaway harness (never committed;
`git diff --quiet -- src/hayes_verify/demo0_authority_record.py tests/test_demo0_authority_record.py`
held both before and after) built a real, currently-valid authority record, invalidated it exactly
as `tests/test_demo0_authority_record.py::test_the_writer_refuses_a_schema_invalid_record` does
(`ems.provider_error` populated), then ran it through both the real `write_authority_record` and a
local re-implementation with the validation step removed:

```
REAL CODE: raised AuthorityRecordInvalidError: $.ems.provider_error: None was expected
REAL CODE: file written? False
NEUTRALISED CODE: file written? True
NEUTRALISED CODE: written record schema-valid? False errors: 1
PROBE PASSED: real write_authority_record's AuthorityRecordInvalidError raise is not vacuous
```

Without the check (the neutralised re-implementation), the schema-invalid record reaches disk.
With the real, unmodified `write_authority_record`, it does not. This closes OF-11's gap for
IN-01 by the neutralised-control route rather than the "disposition it as open" route -- the
committed test (`test_the_writer_refuses_a_schema_invalid_record`) is confirmed non-vacuous by
this probe, and IN-01's `closed` row in `15-REVIEW-DISPOSITIONS.md` cites it and this probe by
reference.

## Plan 15-18

### Task 1 -- GC-WR-01 RED on the current contract

Two verbatim RED runs, both against the unmodified `src/hayes_verify/demo0_population_gate.py`
at the plan's start commit, both driving the temporarily-rewritten
`tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority` with
`-k non_blob_population_read` (confirmed selecting exactly this one test each time --
`10 deselected` both runs, never a bare `deselected` with no `N failed` line).

**Run 1 -- relabelled-legs shape (`AssertionError` with `READY_FOR_SPECIFICATION`).** The test
body's relabel loop asserted `BLOCKED` for `commit` in `("0"*40, "not-a-commit", "", "deadbeef")`
against working-tree content relabelled `read_mode = g.READ_MODE_BLOB` -- the exact shape
`15-REVIEW-GAPCLOSURE.md` § GC-WR-01 measured as the enshrined bypass.

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k non_blob_population_read
```

```
F                                                                        [100%]
================================== FAILURES ===================================
_____________ test_a_non_blob_population_read_is_never_authority ______________
    blob_sources = dict(working_tree_sources)
    blob_sources["read_mode"] = g.READ_MODE_BLOB
    for commit in ("0" * 40, "not-a-commit", "", "deadbeef"):
        relabelled_result = g.evaluate_authoritative_population(blob_sources, commit=commit)
>           assert relabelled_result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (
                commit,
                relabelled_result,
            )
E           AssertionError: ('0000000000000000000000000000000000000000', {'BLOCKING_REASON': None, 'CORROBORATOR_DECLARED_COUNT': 80, 'DEMO_0_STATUS': 'READY_FOR_SPECIFICATION', 'DISCOVERED_CONTROL_COUNT': 80, ...})
E           assert 'READY_FOR_SPECIFICATION' == 'BLOCKED'
E
E             - BLOCKED
E             + READY_FOR_SPECIFICATION

tests\test_demo0_population_gate.py:352: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority
1 failed, 10 deselected in 0.17s
```

Behavioural: the gate computed a real `READY_FOR_SPECIFICATION` result from relabelled
working-tree content at a commit that is either well-formed-but-nonexistent (`"0"*40`) or
malformed (`"not-a-commit"`, `""`, `"deadbeef"`) -- the first commit in the loop already trips
the assertion, so the run stops there, exactly the bypass the reviewer measured directly.

**Run 2 -- missing-key legs shape (`KeyError` raised inside `demo0_population_gate.py`, not the
test).** The test body was edited a second time (still touching no production code) to replace
the relabel loop with two legs: a `blob_sources` copy with `load_error` deleted, and one with
`catalog` deleted, each expected to come back `BLOCKED`.

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k non_blob_population_read
```

```
F                                                                        [100%]
================================== FAILURES ===================================
_____________ test_a_non_blob_population_read_is_never_authority ______________
    blob_sources = dict(working_tree_sources)
    blob_sources["read_mode"] = g.READ_MODE_BLOB

    missing_load_error = dict(blob_sources)
    del missing_load_error["load_error"]
>       missing_load_error_result = g.evaluate_authoritative_population(
        missing_load_error, commit="0" * 40
    )

tests\test_demo0_population_gate.py:353:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

sources = {'catalog': {'controls': [{'classification_status': 'PROVISIONAL', 'control_id': 'EMS-CTRL-001', ...}, 'corroborator_path': 'registry/wave2d/scope.json', ...}

    def evaluate_authoritative_population(sources: dict | None, *, commit: str | None) -> dict:
        ...
>       if sources["load_error"] is not None:
           ^^^^^^^^^^^^^^^^^^^^^
E       KeyError: 'load_error'

src\hayes_verify\demo0_population_gate.py:461: KeyError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority
1 failed, 10 deselected in 0.14s
```

Behavioural, not API-shape: the traceback's last frame is `src\hayes_verify\demo0_population_gate.py:461`, inside `evaluate_authoritative_population`'s own body -- the crash on an absent field is the defect itself (OF-11 precedent for the WR-06/WR-07 shape), not a `TypeError`/`ImportError`/`AttributeError` proving an unimplemented API. The `catalog`-absent leg was not reached because the `load_error`-absent leg already raised; both are the same defect class (unchecked subscript on a caller-controlled dict) and Task 1's GREEN step replaces every subscript in this path with `.get`.

Both runs were reverted by continuing to edit the same test body forward into Task 1's GREEN
shape (never by `git checkout --` or any restore-from-git -- the file was edited directly to its
next state, per repository override 3 and CLAUDE.md's Bash-cwd-persistence entry, which does not
apply here but the same "never restore a tracked file from git" discipline does).

### Task 2 -- neutralised-control REDs (never committed)

A throwaway pytest-free harness,
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/b7a6fc48-3d83-4a94-aa01-fb070c6d58f9/scratchpad/red_neutralised_gcwr01.py`
(never committed; lives under the session scratchpad, not under `tests/`), imports the real,
already-fixed `hayes_verify.demo0_population_gate` module and the real, already-fixed
`tests.test_demo0_population_gate` test module, and neutralises exactly one guard per leg by
monkeypatching a module attribute (`_pytest.monkeypatch.MonkeyPatch`, the real fixture class, used
directly since this harness runs outside a pytest session) -- never by editing either tracked
file. Each leg runs the NAMED committed test function (unmodified on disk) against the
neutralised control; a scratch copy of `evaluate_authoritative_population` with exactly one arm
removed is swapped in via `g.evaluate_authoritative_population = <scratch copy>` for legs 2-4,
since `test_a_non_blob_population_read_is_never_authority`,
`test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised`, and
`test_the_authority_gate_accepts_no_population_content_from_its_caller` all call
`g.evaluate_authoritative_population(...)` by looked-up module-global name at call time, so
patching the module attribute is sufficient to change what the unmodified, on-disk test calls
without touching either tracked file.

**Confirmed unchanged, by content hash, not merely `git diff --quiet` (Step A's own signature-pin
test is a legitimate uncommitted edit to `tests/test_demo0_population_gate.py` at this point in
the plan, so `git diff --quiet` alone would report `False` regardless of the harness):**
`sha256(src/hayes_verify/demo0_population_gate.py)` and
`sha256(tests/test_demo0_population_gate.py)` were measured identical before the harness ran and
after a full re-run of it --
`cd4f37e6aa19d3e40ef1ffe656f69df0ce8295959485aed25fa9ffcb8646f4ee` and
`974a3b9af2576f0204553e9e2ac497b73c2dc667acc28dd96347ae7110fda0f0` respectively, unchanged in both
measurements. `git diff --quiet -- <both paths>` was also run after every leg, inside the
harness itself, and reported the same (pre-existing, Step-A-caused) dirty state at every
checkpoint -- never a NEW diff introduced by a leg.

**Command:**

```
./.venv/Scripts/python.exe "<scratchpad>/red_neutralised_gcwr01.py"
```

**Output, verbatim (git's CRLF-conversion warnings from the harness's own `git diff --quiet`
subprocess calls omitted -- they are Windows line-ending noise, not part of any test result):**

```
=== proof: tracked files unchanged BEFORE any leg ===
git diff --quiet exit 0 (unchanged)? False

=== Leg 1: _FULL_COMMIT_RE neutralised to match anything ===
LEG 1 FAILED with AssertionError: ('', 'LOAD_CATALOG_UNREADABLE: :registry/control_catalog.yaml')
git diff --quiet exit 0 (unchanged) after leg 1? False

=== Leg 2: read-mode backstop (arm 4) neutralised ===
LEG 2 FAILED with AssertionError: {'DEMO_0_STATUS': 'READY_FOR_SPECIFICATION', 'BLOCKING_REASON': None, 'EXPECTED_CONTROL_COUNT': 80, 'DISCOVERED_CONTROL_COUNT': 80, 'UNIQUE_CONTROL_IDS': 80, 'EMS_CTRL_001_PRESENT': True, 'EMS_CTRL_080_PRESENT': True, 'MISSING_CONTROL_IDS': [], 'DUPLICATE_CONTROL_IDS': [], 'CORROBORATOR_DECLARED_COUNT': 80, 'VALIDATED_CONTROL_IDS': (... 80 sorted EMS-CTRL-NNN ids ...), 'read_mode': 'working_tree', 'load_error': None}
git diff --quiet exit 0 (unchanged) after leg 2? False

=== Leg 3: missing-key check (arm 3, missing-key half) neutralised ===
LEG 3 FAILED with KeyError: 'catalog'
git diff --quiet exit 0 (unchanged) after leg 3? False

=== Leg 4: evaluate_authoritative_population given an extra sources=None keyword ===
LEG 4 FAILED with AssertionError: {'sources', 'ems_repository_root', 'commit'}
git diff --quiet exit 0 (unchanged) after leg 4? False
```

(Leg 2's `VALIDATED_CONTROL_IDS` tuple was 80 entries, `EMS-CTRL-001`..`EMS-CTRL-080`, sorted;
elided here for length -- the full dict was printed verbatim by the harness and re-derivable by
re-running it.)

**Reading the four legs:**

- **Leg 1** (`_FULL_COMMIT_RE` neutralised to match anything): the malformed-commit test's spy
  wrapped loader was reached for `commit=""` (the neutralised pattern's `fullmatch("")` now
  succeeds), so the real loader attempted a blob read at the empty commit, failed with a named
  `LOAD_CATALOG_UNREADABLE` load error, and the test's own assertion that `BLOCKING_REASON`
  starts with `POPULATION_AUTHORITY_UNRESOLVED:` failed -- an `AssertionError`, never a
  `TypeError` on the gate's signature.
- **Leg 2** (read-mode backstop / arm 4 removed): leg (e)'s working-tree-labelled content, run
  through the neutralised copy at a well-formed commit, computed all the way through to
  `READY_FOR_SPECIFICATION` with `read_mode: 'working_tree'` -- exactly the GC-WR-01 bypass shape,
  reopened by removing the one arm that closes it. `AssertionError`, showing READY.
  Non-vacuity for Task 1's own T-15-301/T-15-306 mitigation.
- **Leg 3** (missing-key check removed, not-a-dict guard kept): the non-dict leg of the named
  test still passed (the retained guard caught it), but the first missing-key leg
  (`catalog` deleted) reached the unchecked `sources["catalog"]` subscript inside the delegate
  call and raised `KeyError: 'catalog'` -- the exact pre-fix defect class GC-WR-01 named, proving
  the real fix's `.get`-based missing-key check is what stops it, not accident.
- **Leg 4** (extra `sources=None` keyword): the signature pin test's own parameter-name-set
  assertion failed with the widened set `{'sources', 'ems_repository_root', 'commit'}` --
  `AssertionError`, proving `test_the_authority_gate_accepts_no_population_content_from_its_caller`
  is not vacuous.

None of the four legs failed with a `TypeError` on the gate's own call signature -- each fails on
the guard it neutralises, exactly as Task 2's `<action>` requires.

## Plan 15-19

### Task 1 -- GC-WR-05 RED

**Step A precondition measurement (real corroborator at the resolved EMS commit, before any
change).** Run via a throwaway scratchpad script, never committed:

```
provider_error None
load_error None
read_mode blob
controls length 80
usable count 80
unique usable count 80
dupes []
scope_count 80
```

All four figures are 80 with no repeats, as the plan's Step A requires -- the fix does not risk
moving the real population to BLOCKED. Proceeding.

**RED 1 -- new unit test, against the unmodified `src/hayes_verify/demo0_population_gate.py`.**
`test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` builds the real
80 IDs as both catalog and corroborator, then adds four unusable/duplicate legs to the
corroborator one at a time (each with `scope_count` pinned at 80), asserting each is `BLOCKED`.
On current code, `_corroborator_control_ids` silently skips the unusable entries and `frozenset`
collapses the duplicate, so the corroborator ID set still equals the catalog's, and every leg
reads `READY_FOR_SPECIFICATION` -- the loop's first iteration (the `{"name": "no id"}` leg) is
the one that fails first.

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py -k "test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused" --basetemp=.pytest-temp
```

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused _

    def test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused():
        """GC-WR-05 (CR-03's sibling on the corroborator side): `_corroborator_control_ids` must not
        silently skip a corroborator entry that is not a dict or carries no usable string
        `control_id`, and duplicate corroborator IDs must not collapse through `frozenset` into
        apparent agreement. Four legs are added to the real 80-ID corroborator one at a time, each
        with `scope_count` pinned at 80 so the declared-count leg cannot be what fires: two unusable
        shapes and a bare `None` entry (named by index), and a second `EMS-CTRL-050` entry (named by
        ID). A fifth leg reproduces the reviewer's own measured 84-entry shape (all four additions at
        once, `scope_count: 80`) and must also refuse. On current (pre-fix) code every leg reads
        READY_FOR_SPECIFICATION, because the unusable entries are silently dropped and the duplicate
        collapses via `frozenset` -- so this test fails with `AssertionError` showing READY."""
        base_ids = list(g.EXPECTED_CONTROL_IDS)
        catalog = _synthetic_catalog(base_ids)
        duplicate_index = base_ids.index("EMS-CTRL-050")
        duplicate_entry = {"control_id": base_ids[duplicate_index]}

        unusable_legs = (
            {"name": "no id"},
            {"control_id": 81},
            None,
        )
        for unusable_entry in unusable_legs:
            corroborator = _synthetic_corroborator(base_ids)
            corroborator["controls"].append(unusable_entry)
            corroborator["scope_count"] = 80
            result = g.evaluate_population(catalog, corroborator)
>           assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_BLOCKED, (unusable_entry, result)
E           AssertionError: ({'name': 'no id'}, {'BLOCKING_REASON': None, 'CORROBORATOR_DECLARED_COUNT': 80, 'DEMO_0_STATUS': 'READY_FOR_SPECIFICATION', 'DISCOVERED_CONTROL_COUNT': 80, ...})
E           assert 'READY_FOR_SPECIFICATION' == 'BLOCKED'
E
E             - BLOCKED
E             + READY_FOR_SPECIFICATION

tests\test_demo0_population_gate.py:259: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused
1 failed, 14 deselected in 0.11s
```

Behavioural: `AssertionError` showing a real, computed `READY_FOR_SPECIFICATION` result, never a
`TypeError`/`AttributeError` on a not-yet-existing symbol.

**RED 2 -- the two new PM-09 legs (e, f), in-process `_sweep_problems` over a tuple holding only
those two targets.** Per the plan's own note, GC-WR-05's suggested mutant ("delete one
corroborator entry's `control_id`") already refuses on current code (the ID sets then differ, 79
against 80) so it cannot produce a RED; this plan uses the two shapes the gate actually admits
today instead: leg e appends an unusable entry while all 80 real IDs stay intact, and leg f
appends a duplicate `EMS-CTRL-055` entry. Both factories, the two `MutantTarget`s (with
placeholder `message_substring` values, per the plan's own Step B.2 instruction, replaced by the
real transcription in Step D), and the new killer test
(`test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm`) were added
to `tests/test_demo0_population_gate_mutation_kills.py` before running this sweep, so the
registry genuinely carries both new targets when the sweep runs.

```
./.venv/Scripts/python.exe "<scratchpad>/red_task1_sweep.py"
```

```
2 problem(s) reported:
 - PM-09 (corroborator_disagrees) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
 - PM-09 (corroborator_disagrees) survived: the gate's own evaluate_population did not refuse -- DEMO_0_STATUS='READY_FOR_SPECIFICATION'
```

Both new legs report `survived` -- the real, unmutated `evaluate_population` computed
`READY_FOR_SPECIFICATION` for each mutated corroborator, exactly the behavioural RED Step B.3
requires (never a harness-internal exception; the sweep's own step-2 `DEMO_0_STATUS != BLOCKED`
branch is what fired for both).

### Task 2 -- GC-IN-03 RED

Four legs gain `assert sources[...]["read_mode"] == g.READ_MODE_BLOB` immediately after their
load, per the plan's own `<behavior>`. On current code, each of the four calls loads at
`commit=None` (the working-tree/CANDIDATE read), so `read_mode` reads `'working_tree'`, never
`'blob'` -- a real, computed value diverging from the asserted one, never a `TypeError`/
`AttributeError` on a not-yet-existing symbol.

**Legs 1-2 -- `tests/test_demo0_population_gate.py`.**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k "derived_count_agrees or two_population_sources_agree"
```

```
FF                                                                       [100%]
================================== FAILURES ===================================
_ test_the_derived_count_agrees_with_an_independent_corroborator_declaration __

    def test_the_derived_count_agrees_with_an_independent_corroborator_declaration():
        """The non-vacuity guard against the WR-01 shape (plan `13-13`). The left side is derived
        from `control_catalog.yaml`'s parsed rows; the right side is read from `wave2d/scope.json`'s
        own `scope_count` field -- two different files, two different derivations. The second leg
        mutates a copy of the corroborator dict's `scope_count` to `79` and asserts the gate refuses,
        proving the comparison can fail -- a comparison that re-read the same file on both sides could
        not fail this leg. GC-IN-03: reads the blob at the resolved EMS HEAD commit, never the working
        tree -- a CANDIDATE read must never be what proves this AUTH-03 requirement."""
        sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
>       assert sources["read_mode"] == g.READ_MODE_BLOB, sources
E       AssertionError: {'catalog': {'controls': [{'classification_status': 'PROVISIONAL', 'control_id': 'EMS-CTRL-001', 'control_name': 'Engi...rol_count': 0, 'implicit_carry_forward_performed': False, ...}, 'corroborator_path': 'registry/wave2d/scope.json', ...}
E       assert 'working_tree' == 'blob'
E
E         - blob
E         + working_tree

tests\test_demo0_population_gate.py:73: AssertionError
__________ test_the_two_population_sources_agree_on_the_exact_id_set __________

    def test_the_two_population_sources_agree_on_the_exact_id_set():
        """D15-05's own requirement. The catalog-derived ID set equals the corroborator-derived ID
        set, and both equal `EXPECTED_CONTROL_IDS` -- reported by symmetric difference on failure, not
        a bare `assert a == b`. GC-IN-03: reads the blob at the resolved EMS HEAD commit, never the
        working tree."""
        sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
>       assert sources["read_mode"] == g.READ_MODE_BLOB, sources
E       AssertionError: {'catalog': {'controls': [{'classification_status': 'PROVISIONAL', 'control_id': 'EMS-CTRL-001', 'control_name': 'Engi...rol_count': 0, 'implicit_carry_forward_performed': False, ...}, 'corroborator_path': 'registry/wave2d/scope.json', ...}
E       assert 'working_tree' == 'blob'
E
E         - blob
E         + working_tree

tests\test_demo0_population_gate.py:98: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate.py::test_the_derived_count_agrees_with_an_independent_corroborator_declaration
FAILED tests/test_demo0_population_gate.py::test_the_two_population_sources_agree_on_the_exact_id_set
2 failed, 13 deselected in 0.18s
```

**Legs 3-4 -- `tests/test_demo0_population_gate_mutation_kills.py`'s own harness baseline
(`sources_before`; `sources_after` is the same code shape and was not re-run separately since
`sources_before`'s failure aborts the test before `sources_after` is ever reached -- both legs are
identical `g.load_population_sources(ems_repository_root=_EMS_ROOT)` calls, so the fix to one is
the fix to both, and both are proven fixed together by the GREEN run in Step D).**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp -k "not_vacuous_and_restores"
```

```
F                                                                        [100%]
================================== FAILURES ===================================
_____ test_the_mutation_harness_is_not_vacuous_and_restores_every_module ______

    def test_the_mutation_harness_is_not_vacuous_and_restores_every_module() -> None:
        """Asserts the unmutated real catalog evaluates to `READY_FOR_SPECIFICATION` before the full
        sweep, runs the full sweep, asserts it still does after, and asserts every swapped attribute is
        restored `is`-identical to the object captured before the sweep began -- so a mutant can never
        leak past its own `apply_mutant` context into a later test in this same session.

        This test does NOT, by itself, guard against a harness that reports failure unconditionally
        (WR-11 / OF-1): a killer that always raises would still leave every swapped attribute restored
        and the before/after baseline green, and would pass this test. That guard is
        `test_an_identity_mutant_fails_no_killer`, which runs the killers under a no-op mutation and
        requires zero failures -- an unconditionally-failing harness fails there instead.
        """
        sources_before = g.load_population_sources(ems_repository_root=_EMS_ROOT)
>       assert sources_before["read_mode"] == g.READ_MODE_BLOB, sources_before
E       AssertionError: {'catalog': {'controls': [{'classification_status': 'PROVISIONAL', 'control_id': 'EMS-CTRL-001', 'control_name': 'Engi...rol_count': 0, 'implicit_carry_forward_performed': False, ...}, 'corroborator_path': 'registry/wave2d/scope.json', ...}
E       assert 'working_tree' == 'blob'
E
E         - blob
E         + working_tree

tests\test_demo0_population_gate_mutation_kills.py:979: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
1 failed, 18 deselected in 0.33s
```

All three runs' `N deselected` lines confirm the `-k` selectors picked exactly the intended
tests. None failed with a `TypeError`/`AttributeError` on a not-yet-existing symbol -- each
computed a real `sources` dict and failed comparing its own `read_mode` field, which is the
defect GC-IN-03 names.

## Plan 15-20

### Task 1 -- GC-WR-09 RED

Command: `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py -k
roots_resolve_from_this_file --basetemp=.pytest-temp`

```
F                                                                        [100%]
================================== FAILURES ===================================
____ test_the_repository_roots_resolve_from_this_file_not_the_process_cwd _____

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001780D002450>
tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_repository_roots_reso0')

    def test_the_repository_roots_resolve_from_this_file_not_the_process_cwd(monkeypatch, tmp_path):
        """GC-WR-09: `_HAYES_ROOT`/`_EMS_ROOT` predate `diff_base` and were still `Path(".")` /
        `Path("../ems")` -- resolved against whatever directory pytest happened to be launched from,
        exactly the anti-pattern `test_demo0_source_classifier.py`'s own module docstring names.
        `monkeypatch.chdir(tmp_path)` proves the defect directly: on the unfixed module, `Path(".")`
        resolves to `tmp_path`, not this repository, so the first assertion below fails with a real
        `AssertionError` computed from the mismatched roots -- not a missing symbol."""
        monkeypatch.chdir(tmp_path)
        repository_root = Path(__file__).resolve().parents[1]

>       assert _HAYES_ROOT.resolve() == repository_root
E       AssertionError: assert WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_repository_roots_reso0') == WindowsPath('C:/temp/standars/hayes-verify')
E        +  where WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_repository_roots_reso0') = resolve()
E        +    where resolve = WindowsPath('.').resolve

C:\temp\standars\hayes-verify\tests\test_demo0_git_reader.py:159: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_git_reader.py::test_the_repository_roots_resolve_from_this_file_not_the_process_cwd
1 failed, 22 deselected in 0.16s
```

`1 failed, 22 deselected` confirms the `-k roots_resolve_from_this_file` selector picked exactly
the one intended test. The failure is a real `AssertionError` comparing two computed `WindowsPath`
values -- `_HAYES_ROOT.resolve()` under the chdir'd cwd (`.pytest-temp/...`) against this file's
own resolved parent (the real repository root) -- never a `TypeError`/`AttributeError` on a
missing symbol. This is the cwd-dependence defect GC-WR-09 names: proof by demonstrating a
different resolution from a different cwd, not merely that a constant changed.

### Task 2 -- GC-IN-01 / path echo RED

**Leg 1 -- `ValueError` escaping `_run_git` (synthetic, monkeypatched).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py -k
value_error_from_the_subprocess_layer --basetemp=.pytest-temp`

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error _

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020619436630>

    def test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error(monkeypatch):
        """GC-IN-01: `_run_git`'s except tuple caught only `(TimeoutExpired, OSError)` -- a
        `ValueError` (measured: `path_git_state` raised `ValueError: embedded null character` on a
        NUL byte) escaped both `_run_git` and every resolver built on it. `subprocess.run` is
        monkeypatched to raise `ValueError` directly here, proving the containment at `_run_git`'s
        own boundary independent of what triggers it."""
    
        def _raise_value_error(argv, **kwargs):
            raise ValueError("synthetic")
    
        monkeypatch.setattr(reader.subprocess, "run", _raise_value_error)
>       rc, _out, err = _run_git("rev-parse", "HEAD", repository_root=_HAYES_ROOT)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\test_demo0_git_reader.py:430: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\hayes_verify\demo0_git_reader.py:301: in _run_git
    cp = subprocess.run(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

argv = ['git', '--no-optional-locks', '-C', 'C:\\temp\\standars\\hayes-verify', '-c', 'core.fsmonitor=false', ...]
kwargs = {'capture_output': True, 'check': False, 'env': {'APPDATA': 'C:\\Users\\OMack\\AppData\\Roaming', 'COMSPEC': 'C:\\Windows\\system32\\cmd.exe', 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_LITERAL_PATHSPECS': '1', ...}, 'timeout': 30}

    def _raise_value_error(argv, **kwargs):
>       raise ValueError("synthetic")
E       ValueError: synthetic

tests\test_demo0_git_reader.py:427: ValueError
=========================== short test summary info ===========================
FAILED tests/test_demo0_git_reader.py::test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error
1 failed, 25 deselected in 0.09s
```

The raise originates at `src\hayes_verify\demo0_git_reader.py:301` (`_run_git`'s own
`subprocess.run` call), never contained by the `(TimeoutExpired, OSError)` except tuple. A real
`ValueError` escapes the reader's own call frame -- not a `TypeError`/`AttributeError` on a
not-yet-existing symbol.

**Leg 2 -- the real-world trigger: a NUL byte in a path, against a scratch repository.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py -k nul_byte_in_a_path
--basetemp=.pytest-temp`

```
F                                                                        [100%]
================================== FAILURES ===================================
________ test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception ________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_a_nul_byte_in_a_path_is_a0')

    def test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception(tmp_path):
        """GC-IN-01: `_path_is_repository_relative` did not reject control characters, so a NUL byte
        reached the git subprocess layer, which raises `ValueError: embedded null character` before
        the child process is even spawned (measured). Both `path_git_state` and `read_blob_bytes_at`
        must contain that raise, never let it escape."""
        root = _scratch_repository(tmp_path)
        head = resolve_head_commit(repository_root=root)["commit"]
        assert head is not None
    
>       state = path_git_state("a\x00b", repository_root=root)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\test_demo0_git_reader.py:707: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src\hayes_verify\demo0_git_reader.py:483: in path_git_state
    tracked_rc, _tracked_out, _tracked_err = _run_git(
src\hayes_verify\demo0_git_reader.py:301: in _run_git
    cp = subprocess.run(
C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\subprocess.py:548: in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\subprocess.py:1026: in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    ...
    try:
>           hp, ht, pid, tid = _winapi.CreateProcess(executable, args,
                                     # no special security
                                     None, None,
                                     int(not close_fds),
                                     creationflags,
                                     env,
                                     cwd,
                                     startupinfo)
E                                    ValueError: embedded null character

C:\Users\OMack\AppData\Local\Programs\Python\Python312\Lib\subprocess.py:1538: ValueError
=========================== short test summary info ===========================
FAILED tests/test_demo0_git_reader.py::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception
1 failed, 25 deselected in 0.35s
```

The traceback's own frames name `path_git_state` at `demo0_git_reader.py:483` calling `_run_git`
at `demo0_git_reader.py:301`, which then reaches CPython's own `subprocess.py`/`_winapi` NUL
check -- exactly the GC-IN-01 escape as it occurs from a real caller-supplied path, not only from
the synthetic Leg 1 trigger.

**Leg 3 -- the path echo, a missing-field RED.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py -k
echoes_the_path_it_measured --basetemp=.pytest-temp`

```
F                                                                        [100%]
================================== FAILURES ===================================
_______________ test_path_git_state_echoes_the_path_it_measured _______________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_path_git_state_echoes_the0')

    def test_path_git_state_echoes_the_path_it_measured(tmp_path):
        """GC-WR-02 prerequisite: the future classifier-binding fix needs a git state that names the
        path it describes, so a consumer can bind a git state to its path. Every return -- a clean
        tracked read, a refused non-relative path, and a refused directory -- must echo the exact
        argument given."""
        root = _scratch_repository(tmp_path)
        (root / "subdir").mkdir()
    
        tracked = path_git_state("f.txt", repository_root=root)
>       assert tracked.get("path") == "f.txt"
E       AssertionError: assert None == 'f.txt'
E        +  where None = <built-in method get of dict object at 0x000002314D9A1F00>('path')
E        +    where <built-in method get of dict object at 0x000002314D9A1F00> = {'exists': True, 'ignored': False, 'modified': False, 'provider_error': None, ...}.get

tests\test_demo0_git_reader.py:723: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_git_reader.py::test_path_git_state_echoes_the_path_it_measured
1 failed, 25 deselected in 0.37s
```

`.get("path")` is used deliberately rather than `["path"]`, so the missing field reads as a
computed `AssertionError` (`None == 'f.txt'`) against the real returned dict, not a `KeyError`
that could be mistaken for a not-yet-existing symbol. This is disclosed as a missing-field RED
(OF-11 precedent), not a behavioural RED against a hostile input -- its own behavioural consumer
is plan 15-21's binding test.

**Combined selector confirmation.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py -k
"value_error_from_the_subprocess_layer or nul_byte_in_a_path or echoes_the_path_it_measured"
--basetemp=.pytest-temp` -> `3 failed, 23 deselected` -- the combined `-k` picks exactly the three
intended tests, no more, no fewer.

## Plan 15-21

### Task 1 -- GC-WR-07 / GC-WR-06 RED

**GC-WR-07 leg (extended `test_an_unmeasured_git_fact_is_a_read_failure_not_published`).**
Command: `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k
"test_an_unmeasured_git_fact_is_a_read_failure_not_published or
test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms" --basetemp=.pytest-temp`

```
FF                                                                       [100%]
================================== FAILURES ===================================
______ test_an_unmeasured_git_fact_is_a_read_failure_not_published ______
                assert perturbed_result["reason"] == c.SOURCE_READ_FAILED, (
                    f"classify_source({unmeasured_fact}={bogus_value!r}) carried reason "
                    f"{perturbed_result['reason']!r}, expected SOURCE_READ_FAILED: {perturbed_result}"
                )
E               AssertionError: classify_source(exists=None) carried reason 'SOURCE_PATH_ABSENT', expected SOURCE_READ_FAILED: {'classification': 'UNRESOLVED', 'reason': 'SOURCE_PATH_ABSENT', 'facts': {'exists': None, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E               assert 'SOURCE_PATH_ABSENT' == 'SOURCE_READ_FAILED'
E
E                 - SOURCE_READ_FAILED
E                 + SOURCE_PATH_ABSENT

tests	est_demo0_source_classifier.py:412: AssertionError
______ test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms ______
        assert c.is_draft_named(positive) is True, (
            f"{positive} incorrectly did not match draft-named (GC-WR-06)"
        )
E       AssertionError: registry_v1_8_draft2.json incorrectly did not match draft-named (GC-WR-06)
E       assert False is True
E        +  where False = <function is_draft_named at 0x000001770FC804A0>('registry_v1_8_draft2.json')
E        +    where <function is_draft_named at 0x000001770FC804A0> = c.is_draft_named

tests	est_demo0_source_classifier.py:434: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_source_classifier.py::test_an_unmeasured_git_fact_is_a_read_failure_not_published
FAILED tests/test_demo0_source_classifier.py::test_the_draft_matcher_catches_numbered_plural_and_versioned_draft_forms
2 failed, 21 deselected in 0.09s
```

`2 failed, 21 deselected` confirms the combined `-k` selector picked exactly the two intended
tests. Both failures are real, computed `AssertionError`s against the actual returned dict --
`classify_source(exists=None, ...)` reached row 2 (`not exists` reads `None` as falsy) and
returned `SOURCE_PATH_ABSENT` instead of failing closed on the unmeasured fact itself, and
`is_draft_named("registry_v1_8_draft2.json")` returned `False` because the pre-fix
`_DRAFT_NAME_RE` requires `draft` to be followed immediately by `_`/`.`/`-`/end-of-string, which
`draft2` is not -- never a `TypeError`/`AttributeError` on a not-yet-existing symbol.

### Task 1 -- Step D: draft-matcher collision measurement

Throwaway venv-interpreter script (never committed), comparing
`old_matcher = re.compile(r"(?:^|[_.\-/])draft(?:[_.\-]|$)", re.IGNORECASE)` against
`new_matcher = re.compile(r"(?:^|[_.\-/])drafts?(?:v\d+)?(?![a-z])", re.IGNORECASE)` (matched
against each path's basename only, matching `is_draft_named`'s own basename-only behaviour), over
three sets:

1. `git --no-optional-locks -C /c/temp/standars/hayes-verify ls-files`
2. `git --no-optional-locks -C /c/temp/standars/ems ls-files`
3. every `"path"` value in `generated/demo/demo_0_authority_record.json` (recursive walk of the
   parsed JSON structure, collecting every value keyed `"path"`, 38 values, 37 of them distinct)

Newly-matched paths (old False, new True), by set:

- Set 1 (hayes-verify tracked files): none newly matched (1183 tracked paths measured)
- Set 2 (../ems tracked files): none newly matched (789 tracked paths measured)
- Set 3 (demo_0_authority_record.json `"path"` values): none newly matched (37 distinct path values measured)

`../ems/.git/index` measured immediately before and immediately after this step's `ls-files`
reads: 94516 bytes, sha256 prefix 49f71b301fef23b9 before, 94516 bytes, sha256 prefix 49f71b301fef23b9 after (`--no-optional-locks` forced on
every `_run_git`/`ls-files` invocation this reader and this script both make; `ls-files` alone
never touches the index either way).

No newly-matched path appears in set 3, so the committed `generated/demo/demo_0_authority_record.json`
does not go stale under the widened matcher. The plan did not stop and return.

### Task 2 -- GC-WR-02 pure-layer RED

**Three binding tests, all against `classify_from_git_state`.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k
"test_an_activation_record_naming_itself_never_activates or
test_an_activation_record_path_outside_the_repository_never_activates or
test_an_activation_record_git_state_measured_for_another_path_never_activates"
--basetemp=.pytest-temp`

```
FFF                                                                      [100%]
================================== FAILURES ===================================
___________ test_an_activation_record_naming_itself_never_activates ___________

    def test_an_activation_record_naming_itself_never_activates():
        """T-15-333. A record whose own `activation_record_path` is the exact `source_path` it claims
        to activate must never reach `ACTIVATED` -- a file cannot be its own activation authority. On
        the unfixed predicate, nothing ties the record's own path to anything, so this reaches
        `ACTIVATED`; the row falls back to `PUBLISHED`, which is what the source's own git facts
        already say on their own."""
        source_path = "registry/control_catalog.yaml"
        source_git_state = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        self_naming_record = {
            "activation_record_path": source_path,
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
        result = c.classify_from_git_state(
            source_path,
            source_git_state,
            activation_record=self_naming_record,
            activation_record_git_state=_record_own_published_git_state(source_path),
        )
>       assert result["classification"] != c.ACTIVATED, (
            f"a record naming itself as its own activated source reached ACTIVATED: {result}"
        )
E       AssertionError: a record naming itself as its own activated source reached ACTIVATED: {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E       assert 'ACTIVATED' != 'ACTIVATED'
E        +  where 'ACTIVATED' = c.ACTIVATED

tests\test_demo0_source_classifier.py:965: AssertionError
____ test_an_activation_record_path_outside_the_repository_never_activates ____

    def test_an_activation_record_path_outside_the_repository_never_activates():
        """T-15-334. `activation_record_path` was never checked for repository-relativity
        (`published_activation_record`'s own review-cited residual, GC-WR-02), unlike WR-08's reader.
        A `..`-escaping path, a POSIX-absolute path, a Windows drive anchor, a UNC root, and a NUL byte
        must all be refused -- never reaching `ACTIVATED` -- even when the record is otherwise validly
        bound and its self-reported git state is PUBLISHED-shaped."""
        source_path = "registry/control_catalog.yaml"
        source_git_state = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        for escaping_path in (
            "../../outside.json",
            "/abs/record.json",
            "C:/record.json",
            "\\\\server\\share\\r.json",
            "a\x00b.json",
        ):
            record = {
                "activation_record_path": escaping_path,
                "record_classification": c.PUBLISHED,
                "activated_source_path": source_path,
            }
            result = c.classify_from_git_state(
                source_path,
                source_git_state,
                activation_record=record,
                activation_record_git_state=_record_own_published_git_state(escaping_path),
            )
>           assert result["classification"] != c.ACTIVATED, (
                f"escaping record path {escaping_path!r} reached ACTIVATED: {result}"
            )
E           AssertionError: escaping record path '../../outside.json' reached ACTIVATED: {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E           assert 'ACTIVATED' != 'ACTIVATED'
E            +  where 'ACTIVATED' = c.ACTIVATED

tests\test_demo0_source_classifier.py:1004: AssertionError
_ test_an_activation_record_git_state_measured_for_another_path_never_activates _

    def test_an_activation_record_git_state_measured_for_another_path_never_activates():
        """T-15-335. A git state that is not measured for the record's own `activation_record_path` --
        either carrying no `"path"` key at all (the reviewer's original CR-06 probe shape,
        `gc_probe_a.py`) or carrying a different path's -- is not that record's own git fact, and must
        never activate the source it claims to bind."""
        source_path = "registry/control_catalog.yaml"
        source_git_state = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        record_path = "no/such/record.json"
        record = {
            "activation_record_path": record_path,
            "record_classification": c.PUBLISHED,
            "activated_source_path": source_path,
        }
    
        no_path_key_state = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        no_path_result = c.classify_from_git_state(
            source_path,
            source_git_state,
            activation_record=record,
            activation_record_git_state=no_path_key_state,
        )
>       assert no_path_result["classification"] != c.ACTIVATED, (
            f"a record git state carrying no 'path' key at all reached ACTIVATED: {no_path_result}"
        )
E       AssertionError: a record git state carrying no 'path' key at all reached ACTIVATED: {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E       assert 'ACTIVATED' != 'ACTIVATED'
E        +  where 'ACTIVATED' = c.ACTIVATED

tests\test_demo0_source_classifier.py:1045: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates
FAILED tests/test_demo0_source_classifier.py::test_an_activation_record_path_outside_the_repository_never_activates
FAILED tests/test_demo0_source_classifier.py::test_an_activation_record_git_state_measured_for_another_path_never_activates
3 failed, 24 deselected in 0.10s
```

`3 failed, 24 deselected` confirms the combined `-k` selector picked exactly the three intended
tests, no more, no fewer. All three failures are real, computed `AssertionError`s asserting
`classification != ACTIVATED` against the actual returned dict -- every one observed
`classification == 'ACTIVATED'`, `reason == 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD'` on the unfixed
predicate, never a `TypeError`/`AttributeError` on a not-yet-existing symbol. The self-naming leg
(a record naming itself as the source it activates), the path-escaping leg (five escaping forms:
`../../outside.json`, a POSIX-absolute path, a Windows drive anchor, a UNC root, a NUL-carrying
path), and the borrowed-git-state leg (no `"path"` key at all, and a different path's `"path"`)
each reached `ACTIVATED` before this task's fix.

At RED time, `is_repository_relative_path` does not exist yet on the module; the fourth behaviour
named in this plan's own `<behavior>` block,
`test_the_classifier_and_reader_agree_on_repository_relative_paths`, is written alongside these
three (it needs no new production symbol to be collected, only to be *called*), but a pre-fix run
of it would fail with `AttributeError: module 'hayes_verify.demo0_source_classifier' has no
attribute 'is_repository_relative_path'` -- a missing-symbol failure, not a behavioural one
(override rule 7). Its own RED is therefore deferred to the neutralised control recorded after
this task's fix, below.

### Task 2 -- neutralised-control REDs (never committed)

`test_the_classifier_and_reader_agree_on_repository_relative_paths` is a drift guard over
`is_repository_relative_path`, a function new to this plan -- a pre-fix RED against it would be an
`AttributeError` on a missing symbol, not a behavioural failure, so its RED is instead the
neutralised control below, run once the function exists. A scratchpad harness
(`step_d_neutralised.py`, never committed, run via `./.venv/Scripts/python.exe`) imported the real
`hayes_verify.demo0_source_classifier` module and the real `tests/test_demo0_source_classifier`
module, monkeypatched one module attribute at a time (plain attribute assignment on the imported
module, restored in a `finally` block), and called the named test function directly.

**(i) `is_repository_relative_path` forced to always return `True`.** Runs
`test_the_classifier_and_reader_agree_on_repository_relative_paths` with
`c.is_repository_relative_path = lambda path: True`.

```
RESULT: test FAILED under neutralisation (AssertionError): '../outside.json' disagreed between
classifier (True) and reader (False)
```

Non-vacuous: the agreement test fails the moment the classifier's copy is forced to disagree with
the reader's own `_path_is_repository_relative`, on the very first `..`-escaping table entry.

**(ii) `published_activation_record` replaced with a copy lacking the
`record_git_state.get("path") == activation_record_path` binding.** Runs
`test_an_activation_record_git_state_measured_for_another_path_never_activates` against the
neutralised copy (every other refusal -- dict checks, `activated_source_path` match,
`is_repository_relative_path`, self-naming -- left intact; only the new binding check removed).

```
RESULT: test FAILED under neutralisation (AssertionError): a record git state carrying no 'path'
key at all reached ACTIVATED: {'classification': 'ACTIVATED', 'reason':
'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified':
False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
```

Non-vacuous: with the path-binding refusal removed but every other refusal intact, the
no-`"path"`-key record git state is credited as the record's own, and the source reaches
`ACTIVATED` -- proving this test is not passing for some other, coincidental reason. This also
backs plan `15-20`'s `path_git_state` `"path"` echo behaviourally: the echo is what the real,
un-neutralised predicate now reads.

**`git diff --quiet` proof the tracked files were untouched by the harness.** The harness never
writes to any tracked path -- it only imports and monkeypatches in-process module attributes,
restored in a `finally` block. Proven by sha256, measured immediately before and immediately after
the harness ran: `src/hayes_verify/demo0_source_classifier.py` was `30849 bytes, sha256 prefix
40e43e1b7a878dfd` both times; `tests/test_demo0_source_classifier.py` was `53164 bytes, sha256
prefix d96706cc41bdfebc` both times -- a byte-exact before/after comparison, strictly stronger
than `git diff --quiet` alone (which detects a change in tracked content the same way, without
needing a pre-existing clean-against-HEAD baseline to compare from, since both files already
carried this plan's own uncommitted edits at the time the harness ran).

### Task 2 -- D15-19 re-verification (Step E)

Command: `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k
"d15_19 or missing_or_ignored or naming_itself or outside_the_repository or another_path"
--basetemp=.pytest-temp` -> `6 passed, 21 deselected`.

`classify_source`'s only call to `published_activation_record` remains inside row 7, after the
`if modified:` return (row 6) -- quoted from `src/hayes_verify/demo0_source_classifier.py`:

```
    # Row 7 -- tracked, clean, exists, not ignored, not draft-named: the baseline positive case,
    ...
    if tracked and not modified:
        if (
            activation_record is not None
            and source_path is not None
            and activation_record_git_state is not None
            and published_activation_record(
```

D15-19 (option C) is unchanged: an activation record is consulted only on the row that would
otherwise be `PUBLISHED`, never on the draft-named, untracked, or tracked-but-modified `CANDIDATE`
rows above it.

## Plan 15-22

### Task 1 -- GC-WR-02 reader-backed layer

**The resolver is a new API (`classify_source_with_activation_record` does not exist before this
plan), so a pre-fix behavioural RED is impossible here -- override rule 7's own exception.** Step A
(the contract) and Step B (the three behavioural tests, run green) were built together, exactly as
the plan's own action block orders them; Step C below is where the genuine REDs live, captured by
neutralising the resolver's own controls one at a time against a scratchpad harness, never against
the tracked module.

**Step B: the three behavioural tests, green.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "reader_backed_resolver"`

```
...                                                                      [100%]
3 passed, 16 deselected in 5.47s
```

`3 passed, 16 deselected` confirms the selector picked exactly
`test_the_reader_backed_resolver_activates_only_a_committed_record_bound_to_the_source`,
`test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path`, and
`test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19` -- no more, no fewer, at
this point in the plan (before Task 2's `test_only_the_reader_backed_resolver_supplies_activation_
facts` exists; that test's own name also contains the substring `reader_backed_resolver`, so this
same selector reports `4 passed` once Task 2 lands -- recorded as a Rule 10 measurement correction
in `15-22-SUMMARY.md`, not a defect in either test).

**Measurement correction (Rule 10): `core.autocrlf`.** The scratch-repository helper's first draft
left `core.autocrlf` at its ambient value and every leg of
`test_the_reader_backed_resolver_activates_only_a_committed_record_bound_to_the_source` failed --
a freshly committed, byte-identical file read `modified: True` immediately after commit. Measured
cause: this machine's `--system` gitconfig carries `core.autocrlf=true`; the reader's own
`path_git_state` forces `GIT_CONFIG_NOSYSTEM=1` on its `status` call (closing off that system
config), while the scratch helper's own `add`/`commit` calls ran with no such override and
therefore saw the ambient `true` -- an asymmetry between how the file was staged and how its
status was later read. `_init_scratch_repository` now sets repository-level `core.autocrlf=false`
immediately after `git init`, read identically by both call sites regardless of
`GIT_CONFIG_NOSYSTEM`. Reproduced directly, outside pytest, before and after the fix:

```
# before the fix (ambient core.autocrlf, no repository-level override)
{'path': 'registry/source.json', ..., 'modified': True, ...}
{'path': 'records/activation.json', ..., 'modified': True, ...}

# after the fix (core.autocrlf=false set at the repository level)
{'path': 'registry/source.json', ..., 'modified': False, ...}
{'path': 'records/activation.json', ..., 'modified': False, ...}
```

This is a scratch-fixture correction, not a change to `classify_source_with_activation_record`
itself, `published_activation_record`, or any D15 decision.

### Task 1 -- Step C: neutralised-control REDs (scratchpad harness, never committed)

Command: `./.venv/Scripts/python.exe "<scratchpad>/step_c_neutralised.py"`. The harness imports the
real `hayes_verify.demo0_authority_record` and `hayes_verify.demo0_source_classifier` modules,
monkeypatches module attributes in-process (plain attribute assignment, restored in a `finally`
block), and calls the resolver directly against scratch git repositories under a throwaway
`tempfile.mkdtemp()` directory -- never `../ems`, never this repository, never a tracked path.

**(1) Caller-supplied facts restored -- the CR-06 residual shape itself.** `path_git_state` faked
to return a fabricated PUBLISHED-shaped state (with `"path"` set) for `"no/such/record.json"`
only; `read_blob_bytes_at` faked to return JSON binding that path to the source, for that path
only. The `"no/such/record.json"` leg (real test assertion: `PUBLISHED`) then reads `ACTIVATED`:

```
Neutralisation 1 -- 'no/such/record.json' leg: FAILED under neutralisation (AssertionError): a
nonexistent record path with caller-fabricated facts reached 'ACTIVATED': {'classification':
'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True,
'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
```

Non-vacuous: this is exactly the residual the reader-backed resolver exists to close -- if the
reader itself could be made to lie, the resolver has no independent defence against it, because
its own correctness rests on the reader's own correctness, never on a second, redundant check of
the same facts.

**Escaping-path legs under neutralisation (1), defence-in-depth probe.** The same fakes, scoped to
each escaping path in turn (`"../outside.json"`, `"/abs.json"`, `"a\x00b.json"`), left every leg
at `PUBLISHED` -- unflipped:

```
    escaping path '../outside.json' under neutralisation 1: PUBLISHED
    escaping path '/abs.json' under neutralisation 1: PUBLISHED
    escaping path 'a\x00b.json' under neutralisation 1: PUBLISHED
  Neutralisation 1 -- escaping-path legs (defence-in-depth probe): PASSED under neutralisation
(VACUOUS)
```

Because the resolver's own step 2 refuses an escaping `activation_record_path` via
`is_repository_relative_path` before `path_git_state`/`read_blob_bytes_at` are ever called for
that path, neither fake is ever consulted for these three legs -- confirmed disclosed as
defence-in-depth (a second, independent layer neutralisation (1) does not reach), not claimed as
a RED for these three legs.

**(2) Self-naming, defence in depth -- both refusals removed together.** A scratch copy of the
resolver's own Step A lacking the self-naming half of its step-2 guard (only the
repository-relative check remains), together with a scratch copy of
`published_activation_record` lacking `activation_record_path == source_path` (every other
refusal -- dict checks, `activated_source_path` match, `is_repository_relative_path`, git-state
path binding -- left intact). The self-naming leg (real test assertion: `PUBLISHED`) then reads
`ACTIVATED`:

```
Neutralisation 2 -- self-naming leg (resolver + classifier refusals both removed): FAILED under
neutralisation (AssertionError): a record naming itself, with both refusals removed, reached
'ACTIVATED': {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD',
'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named':
False, 'read_failed': False}}
```

Non-vacuous: with both the resolver's and the classifier's own self-naming refusals removed
together, a file that names itself as its own activation record reaches `ACTIVATED` -- proving
neither refusal is redundant scaffolding around a defence the other already provides.

**Escaping-path legs under neutralisation (2), defence-in-depth probe.** The same two scratch
copies, driven against each escaping path in turn, left every leg at `PUBLISHED` -- unflipped:

```
    escaping path '../outside.json' under neutralisation 2: PUBLISHED
    escaping path '/abs.json' under neutralisation 2: PUBLISHED
    escaping path 'a\x00b.json' under neutralisation 2: PUBLISHED
  Neutralisation 2 -- escaping-path legs (defence-in-depth probe): PASSED under neutralisation
(VACUOUS)
```

`is_repository_relative_path` itself was untouched by neutralisation (2) (only the self-naming
equality check was removed, in both the resolver's copy and the classifier's copy), so the
escaping legs are refused by that unrelated, still-intact confinement check -- disclosed as
defence-in-depth, not claimed as a RED for these three legs. Combined with neutralisation (1)'s
identical result, no single one of this plan's three named neutralisations flips any escaping-path
leg -- WR-08's confinement check (`is_repository_relative_path`, inherited from the reader's own
`_path_is_repository_relative` via plan 15-21's drift-guarded copy) is a third, independent layer
this plan does not itself add and does not need to re-prove.

**(3) D15-19 placement -- activation-first wrapper on `classify_source`.**
`demo0_source_classifier.classify_source` replaced module-wide with `gc_probe_a.py:229-236`'s own
activation-first wrapper (checks `activation_record`/`activation_record_git_state` before any of
the six git-state facts, short-circuiting to `ACTIVATED` if `published_activation_record` agrees).
Because `classify_from_git_state`'s own call to `classify_source` resolves the name against its
defining module's globals at call time, this module-level replacement is honoured even though the
resolver calls `classify_from_git_state` via an import -- confirmed directly: all three CANDIDATE
legs (draft-named, untracked, tracked-but-modified), each with a valid committed record bound to
the source, read `ACTIVATED` instead:

```
Neutralisation 3 -- draft-named leg: FAILED under neutralisation (AssertionError): draft: with
activation hoisted above rows 1-6, reached 'ACTIVATED': {'classification': 'ACTIVATED', 'reason':
'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {}}
Neutralisation 3 -- untracked leg: FAILED under neutralisation (AssertionError): untracked: with
activation hoisted above rows 1-6, reached 'ACTIVATED': {'classification': 'ACTIVATED', 'reason':
'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {}}
Neutralisation 3 -- modified leg: FAILED under neutralisation (AssertionError): modified: with
activation hoisted above rows 1-6, reached 'ACTIVATED': {'classification': 'ACTIVATED', 'reason':
'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {}}
```

Non-vacuous: with the activation check hoisted above every other row, all three rows this plan's
D15-19 re-verification exists to protect are reachable to `ACTIVATED` -- proving D15-19's own
row-7-only placement in `classify_source` (unchanged by this plan, re-verified by
`test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19`) is load-bearing, not a
restatement of something the resolver would enforce on its own regardless of where the check sat.

**Untouched-file proof.** `src/hayes_verify/demo0_authority_record.py`,
`tests/test_demo0_authority_record.py`, and `src/hayes_verify/demo0_source_classifier.py`
measured by size and sha256 prefix immediately before and immediately after the harness ran:

| File | Before | After |
|---|---|---|
| `src/hayes_verify/demo0_authority_record.py` | 29873 bytes, `8a030108c159845e` | 29873 bytes, `8a030108c159845e` |
| `tests/test_demo0_authority_record.py` | 43411 bytes, `c1d5a4c2a175048e` | 43411 bytes, `c1d5a4c2a175048e` |
| `src/hayes_verify/demo0_source_classifier.py` | 30855 bytes, `2fd31be21a50675d` | 30855 bytes, `2fd31be21a50675d` |

Identical both times -- the harness only imports and monkeypatches in-process module attributes,
restored in each `finally` block, and never writes to any tracked path. All three files already
carried this plan's own uncommitted Task 1 edits at the time the harness ran (the resolver
function and the three behavioural tests), so this is a byte-exact before/after comparison,
strictly stronger than `git diff --quiet` alone (which needs a pre-existing clean-against-HEAD
baseline this plan's own edits do not yet provide at harness time).

**Step D: verify.** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-> `19 passed` (16 pre-existing plus the 3 new). Ruff clean on both edited files. Line-length gate
(8 passed) and enforced-claim gate (14 passed) both green.
`git diff --quiet -- generated/demo/demo_0_authority_record.json` exits 0.

### Task 2 -- the AST guard pinning classify_source_with_activation_record as the only
production source of activation facts

**This guard is structural, not a RED/GREEN pair.** No forbidden call site existed anywhere in
`src/hayes_verify/demo0_*.py` before this plan, so `test_only_the_reader_backed_resolver_supplies_
activation_facts` passes on the pre-fix tree too -- there is nothing for it to have failed against.
Its non-vacuity is proved two ways below: a synthetic-leg detection (committed, in-suite) and a
neutralised-allowlist run (scratchpad, never committed).

**Synthetic-leg detection (committed, `test_the_activation_fact_guard_flags_a_call_outside_the_
allowlist`).** A synthetic source string whose `_source_ledger` function hand-builds
`activation_record={}, activation_record_git_state={}` on a call to `classify_from_git_state` is
driven through `_activation_fact_call_sites` directly (no filesystem read; the source is an
in-memory string). Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "activation_fact"`

```
..                                                                       [100%]
2 passed, 19 deselected in 0.18s
```

Both `test_only_the_reader_backed_resolver_supplies_activation_facts` and
`test_the_activation_fact_guard_flags_a_call_outside_the_allowlist` pass. The synthetic leg's own
assertion, `("demo0_authority_record", "_source_ledger") in sites`, is what proves the visitor
genuinely detects a forbidden call site -- pasted verbatim from the helper's own return:
`{("demo0_authority_record", "_source_ledger")}` for the synthetic source, matching the assertion.

**Neutralised-allowlist run (scratchpad, never committed).** A throwaway script imports the real,
committed `tests/test_demo0_authority_record` module (never modifies it) and drives its
`_activation_fact_call_sites` helper against the real tree, then compares the derived set against
a scratch copy of `_ACTIVATION_FACT_ALLOWLIST` deliberately missing the resolver's own pair
(`("demo0_authority_record", "classify_source_with_activation_record")`). Command:
`./.venv/Scripts/python.exe "<scratchpad>/task2_neutralised_allowlist.py"`

```
RESULT: guard FAILED under neutralised (incomplete) allowlist (AssertionError): activation facts
crossed a production call site outside the pinned allowlist -- found: [('demo0_authority_record',
'classify_source_with_activation_record'), ('demo0_source_classifier', 'classify_from_git_state'),
('demo0_source_classifier', 'classify_source')], allowlist: [('demo0_source_classifier',
'classify_from_git_state'), ('demo0_source_classifier', 'classify_source')]
```

Non-vacuous: with the resolver's own pair removed from the allowlist, the guard fails against the
real, unmodified tree -- proving the real assertion (`found == _ACTIVATION_FACT_ALLOWLIST`) can
fail, not merely that it always passes regardless of what the allowlist declares.

**Untouched-file proof.** `tests/test_demo0_authority_record.py`,
`src/hayes_verify/demo0_authority_record.py`, and `src/hayes_verify/demo0_source_classifier.py`
measured by size and sha256 prefix immediately before and immediately after the harness ran (the
harness only imports the test module and reads `src/hayes_verify/demo0_*.py` source text; it never
writes to any path): `47670 bytes / ed67f1a4e94228ad`, `29873 bytes / 8a030108c159845e`, and
`31253 bytes / 747fbed61e887b5c` respectively, identical both times (all three already carried
this plan's own uncommitted Task 2 edits at harness time, so this is a byte-exact before/after
comparison, the same discipline Task 1's own untouched-file proof above uses).

**Step D: verify.**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-> `21 passed` (19 from Task 1 plus the 2 new).
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py --basetemp=.pytest-temp`
-> `27 passed` (docstring-only change; no test count shift). Ruff clean on all three edited files.
`grep -c "classify_source_with_activation_record" src/hayes_verify/demo0_source_classifier.py`
prints `1`. Wave 2D fingerprint (`e3f9c8934335cc865d929552b411ff96fc5b343e`) and `../ems/.git/index`
(94516 bytes, sha256 prefix `49f71b301fef23b9`) both unchanged from plan start.

## Plan 15-23

Closes GC-WR-03 (residual of WR-09) in `src/hayes_verify/demo0_component_discovery.py`: a folded
component whose sibling's own search fails must read `unresolved`, never `absent` (leg 1), and
every `rglob` site is replaced by a walker that raises on an unreadable directory instead of
silently skipping it (leg 2).

### Task 1 -- GC-WR-03 leg 1: a folded component never reads absent because its sibling's search
### failed

**Step A -- RED, leg (a).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py -k "test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved" --basetemp=.pytest-temp`,
run against the unfixed tracked module (before any edit to
`src/hayes_verify/demo0_component_discovery.py` in this plan). Leg (a) (`Path.read_text` raising
`OSError` on every read of `orchestration.py`, so the sibling's own resolution itself fails) halts
the test at its own assertion before leg (b) runs, so this pytest run captures leg (a)'s RED
directly; leg (b)'s RED is captured separately below (override rule 7's own exception: "Where the
new API makes a pre-fix behavioural RED impossible, also observe the test failing with the control
neutralised"). Verbatim (docstring elided for length; the assertion and traceback are the load-
bearing part):

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved _

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x0000020600C97500>

    def test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved(
        monkeypatch,
    ) -> None:
        ...
    with monkeypatch.context() as m:
        m.setattr(Path, "read_text", _always_raise)
        result_a = demo0_component_discovery.discover_component(
            declaration_3, repository_root=_REPO_ROOT
        )
>       assert result_a["status"] == demo0_component_discovery.UNRESOLVED, result_a
E       AssertionError: {'declared_paths': (), 'discovered_paths': (), 'search_commands': ("grep -r 'applicability_state' src/hayes_verify/**/*.py",), 'search_error': None, ...}
E       assert 'absent' == 'unresolved'
E
E         - unresolved
E         + absent

tests\test_demo0_component_discovery.py:351: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_component_discovery.py::test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved
1 failed, 11 deselected in 0.17s
```

`1 failed, 11 deselected` confirms the `-k` selector picked exactly this one test. `absent`
observed for leg (a), `search_error` empty in the printed dict repr (`'search_error': None`) --
the exact pre-fix collapse GC-WR-03 leg 1 exists to close.

**Step A -- RED, leg (b), scratch-copy capture (override rule 7's exception).** Leg (b) (a wrapper
around `discover_component` that fabricates a `signature_ambiguous` result for spec item 2 only)
cannot be observed via the same pytest run because leg (a)'s own assertion halts the test function
first. A scratch copy of `demo0_component_discovery.py` -- the fold-branch GC-WR-03-leg-1 check
removed, everything else (including this plan's own Task 2 walker) left as in this plan's working
tree at the time -- was loaded under an independent module name via `importlib.util` (never
touching the tracked file), with `_SELF_PATH` rebound to the real module's path so the copy's own
self-exclusion behaves identically to the tracked module's (a scratch-harness artifact measured
and corrected, documented in the harness script itself, not a defect). Command:
`./.venv/Scripts/python.exe "<scratchpad>/task1_legb_red.py"`:

```
leg (b) result status: absent
leg (b) result search_error: None
expected (post-fix): unresolved -- observed (pre-fix, this scratch copy): absent
RED confirmed: leg (b) reads 'absent' on the unfixed fold branch.
```

`absent` observed for leg (b) too, `search_error: None` -- the sibling result (a genuine `found`
component 2 result, fabricated to `signature_ambiguous`) is silently ignored on unfixed code
exactly as leg (a)'s is, because both siblings fall outside the current `(FOUND, MOVED)` test.

**Step B -- fix.** In the fold branch, immediately after `sibling_result = discover_component(...)`:
`if sibling_result["status"] not in (FOUND, MOVED, ABSENT): result["status"] = UNRESOLVED;
result["search_error"] = f"folded-into sibling spec item {sibling.spec_item} is
{sibling_result['status']}: {sibling_result['search_error']}"; return result`. A genuinely
`ABSENT` sibling still leaves the folded component `ABSENT` (nothing to fold into) -- the existing
bottom-of-block `result["status"] = ABSENT` is reached unchanged for that case. Module docstring's
`unresolved` bullet and gate-list updated to name the new test.

**Step C -- verify.**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py --basetemp=.pytest-temp`
-> `12 passed` (the pre-existing 11 plus the new test; all four WR-09-cited tests --
`test_a_failed_search_is_unresolved_and_never_absent`,
`test_an_unreadable_symbol_file_is_unresolved_not_absent`,
`test_a_non_utf8_file_is_unresolved_not_a_crash`,
`test_an_unreadable_folded_sibling_is_unresolved_not_absent` -- stay green, extended in place, not
renamed or deleted). Ruff clean on both edited files.
`./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
-> `8 passed`.
`./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
-> `14 passed`.

### Task 2 -- GC-WR-03 leg 2: every `rglob` site replaced by a raising walker; real-tree results
### proven identical

**Step A -- baseline capture, before any edit.** Throwaway script
`<scratchpad>/dump_discovery.py`, run before any change to
`src/hayes_verify/demo0_component_discovery.py` in Task 2 (Task 1's fold-branch fix was already
committed-in-working-tree at this point, per the plan's task order):
`./.venv/Scripts/python.exe "<scratchpad>/dump_discovery.py" "<scratchpad>/dump_before.json"` ->
`sha256=98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc`, `bytes=8451`.

**Step B -- RED.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py -k "test_an_unreadable_directory_makes_the_search_unresolved_not_absent" --basetemp=.pytest-temp`.
Verbatim (docstring elided for length):

```
F                                                                        [100%]
================================== FAILURES ===================================
_____ test_an_unreadable_directory_makes_the_search_unresolved_not_absent _____

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_an_unreadable_directory_m0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001F608A74F20>

    def test_an_unreadable_directory_makes_the_search_unresolved_not_absent(
        tmp_path, monkeypatch
    ) -> None:
        ...
    with monkeypatch.context() as m:
        m.setattr(os, "scandir", _deny_locked_scandir)
        denied_result = demo0_component_discovery.discover_component(
            declaration_15, repository_root=tmp_path
        )
>       assert denied_result["status"] == demo0_component_discovery.UNRESOLVED, denied_result
E       AssertionError: {'declared_paths': ('generated/aa4/d2-reviewer-authority-preparation/ems_aa4_release_approver_authority_1.0.0.candidat...ered_paths': (), 'search_commands': ("walk generated/** matching glob '*.candidate.json'",), 'search_error': None, ...}
E       assert 'absent' == 'unresolved'
E
E         - unresolved
E         + absent

tests\test_demo0_component_discovery.py:427: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_component_discovery.py::test_an_unreadable_directory_makes_the_search_unresolved_not_absent
1 failed, 12 deselected in 0.12s
```

`1 failed, 12 deselected` confirms the `-k` selector picked exactly this one test. `absent`
observed with `search_error: None` -- `pathlib.rglob` silently skipped the denied
`generated/locked/` directory on this platform, exactly the shape `gc_probe_a.py`'s WR-09 residual
probe measured for component 15.

**Step C -- fix.** Added `_reraise_walk_error(exc: OSError) -> None` (raises `exc`, `os.walk`'s
`onerror` callback) and `_walk_files(base: Path) -> tuple[Path, ...]` (`os.walk(base,
onerror=_reraise_walk_error, followlinks=False)`, returns every file path sorted). Replaced all
five `rglob` sites: `_python_files` (`base.rglob("*.py")` -> `_walk_files(base)` filtered by
`fnmatch.fnmatch(p.name, "*.py")`), `_resolve_schema_id` (`*.schema.json`), `_resolve_registry_key`
(`*.json`), `_resolve_file_content` (`*.json`), and `_resolve_filename` (both its `rglob("*")`
all-files enumeration and its `rglob(signature.filename_glob)` pattern match, both replaced by
`_walk_files` plus `fnmatch.fnmatch(p.name, signature.filename_glob)`). `_resolve_directory_shape`
left unchanged -- see the fnmatch/PurePath.match and directory-shape reasoning below.
`grep -c "rglob(" src/hayes_verify/demo0_component_discovery.py` prints `0`.

**fnmatch vs `PurePath.match` choice.** `grep -n "filename_glob=" src/hayes_verify/demo0_component_discovery.py`
finds exactly one production value across all 17 `DECLARED_COMPONENTS`: `"*.candidate.json"`
(component 15, `filename_dirs=("generated",)`), and it contains no path separator. The test
file's own two synthetic `filename_glob` values (`"*.schema.json"`,
`"*.this-extension-matches-nothing-anywhere"`) are separator-free too. `fnmatch.fnmatch(p.name,
pattern)` -- case-normalising on this platform, matching `pathlib.rglob`'s own Windows behaviour
-- is therefore sufficient everywhere this module needs it; `PurePath.match` is not used, and the
choice plus its grep-derived basis is recorded in a comment beside `_resolve_filename`.

**`_resolve_directory_shape` reasoning (left unchanged).** It uses non-recursive `base.glob("*.py")`
against a single directory (`signature.directory`, never a recursive walk), so `rglob`'s silent-
skip-of-a-subdirectory failure mode does not apply to it at all -- there is no subdirectory for it
to silently skip past. An unreadable `base` itself makes `base.is_dir()` return `False` (a
`PermissionError` opening the directory handle for the `is_dir()` stat call is caught internally
by `pathlib`, not propagated), which this resolver already treats as `(), None, commands` ->
`SEARCH_SPACE_EMPTY` -> `UNRESOLVED` via the existing `if not files:` guard, never `ABSENT`. Left
as-is per the plan's own Step C.5 instruction; not part of GC-WR-03's measured defect surface.

**Step D -- equality proof.** Re-ran the Step A dump script unmodified after the walker
replacement: `./.venv/Scripts/python.exe "<scratchpad>/dump_discovery.py" "<scratchpad>/dump_after.json"`
-> `sha256=98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc`, `bytes=8451` --
identical to the Step A baseline in both sha256 and byte count. `filecmp.cmp(before, after,
shallow=False)` -> `True`: byte-for-byte identical. No STOP-AND-RETURN condition fired; the real
17-component inventory is unchanged by the walker replacement.

| | sha256 | bytes |
|---|---|---|
| Step A (before) | `98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc` | 8451 |
| Step D (after)  | `98a2dbd340f44e14081f4f5fc952895b50f276d68bdf83a6b1d23467d18dcbfc` | 8451 |

**Step E -- verify.**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_component_discovery.py tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-> `34 passed` (13 from the discovery test file, 21 from the authority-record test file, including
`test_the_record_agrees_with_the_written_component_inventory_document`). Ruff clean on both edited
files. `grep -c "rglob(" src/hayes_verify/demo0_component_discovery.py` prints `0`; `grep -n
"onerror=" src/hayes_verify/demo0_component_discovery.py` returns the walker's two
`onerror=_reraise_walk_error` sites (definition and call).
`git diff --quiet -- generated/demo/demo_0_authority_record.json .planning/phases/15-authority-resolution-discovery/15-COMPONENT-INVENTORY.md`
exits `0`. Wave 2D fingerprint (`e3f9c8934335cc865d929552b411ff96fc5b343e`) and `../ems/.git/index`
(94516 bytes, sha256 prefix `49f71b301fef23b9`, mtime `2026-08-17 11:25:14.26 -0400`) both
unchanged from plan start.

### Phase-gate re-run

`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
-> `190 passed`.

## Plan 15-24

Closes GC-WR-04 (residual of WR-04): six of the eight contradictory shapes the review measured
still validating are rejected by `schemas/demo0_authority_record.schema.json` (items 1-6); the
other two (drift vs. commit pair, filtered vs. raw dirty count) are not expressible in JSON Schema
and are rejected by `write_authority_record` (items 7-8). Also closes GC-IN-05 (atomic write) and
GC-IN-06 (`main` exits by name instead of an uncaught traceback).

### Task 1 -- GC-WR-04 items 1-6: the schema rejects a non-canonical READY ID set, a bad READY
### corroborator count, and classification/reason contradictions

**Step A -- RED, before any schema edit.** All five new/extended tests were written in
`tests/test_demo0_authority_record_schema.py`, then run against the unmodified schema. Before
running any of them, `git diff --quiet -- schemas/demo0_authority_record.schema.json` exited `0`
(confirmed both immediately before this capture and again immediately after, at the end of Step A).

**Leg 1 -- `test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected`
(items 1-2).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py -k "test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected _

    def test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected():
        """GC-WR-04 items 1-2: CR-02's exact canonical-shaped substitution (EMS-CTRL-081 in place of
        050, MISSING_CONTROL_IDS still empty) and EMS-CTRL-000 each still validate on the unfixed
        schema, because the item pattern admits every three-digit form from 000 to 999."""
        substituted_record = copy.deepcopy(_minimal_valid_record())
        sub_ids = list(EXPECTED_CONTROL_IDS)
        sub_ids[49] = "EMS-CTRL-081"
        substituted_record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = sorted(sub_ids)
        substituted_record["population_gate_result"]["MISSING_CONTROL_IDS"] = []
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:458: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_ready_record_whose_validated_ids_are_not_exactly_the_canonical_eighty_is_rejected
1 failed, 42 deselected in 0.21s
```

`1 failed, 42 deselected` confirms the `-k` selector picked exactly this one test. The `EMS-CTRL-081`
leg's `DID NOT RAISE` halts the function before the `EMS-CTRL-000` leg runs; both legs validating on
the unfixed schema was independently confirmed by direct `Draft202012Validator` construction in the
same session (both legs return no errors), consistent with CR-02's own measurement.

**Leg 2 -- `test_a_non_canonical_validated_control_id_is_rejected` (extended in place, cited by
`15-REVIEW-DISPOSITIONS.md`; not renamed or deleted).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py -k "test_a_non_canonical_validated_control_id_is_rejected" -v --basetemp=.pytest-temp`.
Verbatim:

```
tests\test_demo0_authority_record_schema.py ..FF                         [100%]

================================== FAILURES ===================================
_ test_a_non_canonical_validated_control_id_is_rejected[canonical-shaped-081] _

bad_id = 'EMS-CTRL-081'

    def test_a_non_canonical_validated_control_id_is_rejected(bad_id):
        record = copy.deepcopy(_minimal_valid_record())
        ids = list(record["population_gate_result"]["VALIDATED_CONTROL_IDS"])
        ids[49] = bad_id
        assert len(ids) == 80
        record["population_gate_result"]["VALIDATED_CONTROL_IDS"] = ids
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:437: Failed
_ test_a_non_canonical_validated_control_id_is_rejected[canonical-shaped-000] _

bad_id = 'EMS-CTRL-000'

    def test_a_non_canonical_validated_control_id_is_rejected(bad_id):
        ...
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:437: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_non_canonical_validated_control_id_is_rejected[canonical-shaped-081]
FAILED tests/test_demo0_authority_record_schema.py::test_a_non_canonical_validated_control_id_is_rejected[canonical-shaped-000]
================= 2 failed, 2 passed, 39 deselected in 0.42s ==================
```

The two pre-existing legs (`lowercase-trailing-space`, `two-digit`) stay green; the two new
canonical-shaped legs fail RED, confirming the pattern admits `EMS-CTRL-081`/`EMS-CTRL-000` today.

**Leg 3 -- `test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected`
(items 3-4).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py -k "test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected _

    def test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected():
        """GC-WR-04 items 3-4: a READY record with a null (unreadable) or a wrong (79) corroborator
        count still validates today -- the READY `then` places no constraint on the field at all."""
        null_record = copy.deepcopy(_minimal_valid_record())
        null_record["population_gate_result"]["CORROBORATOR_DECLARED_COUNT"] = None
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:476: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_ready_record_with_an_unreadable_or_disagreeing_corroborator_count_is_rejected
1 failed, 42 deselected in 0.28s
```

`1 failed, 42 deselected` confirms selection. The `None` leg's `DID NOT RAISE` halts the function
before the `79` leg runs; both legs validating on the unfixed schema was independently confirmed by
direct `Draft202012Validator` construction in the same session.

**Leg 4 -- `test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected` (items
5-6).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py -k "test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected" --basetemp=.pytest-temp`.
Verbatim (first leg; the function's `pytest.raises` context halts it there):

```
F                                                                        [100%]
================================== FAILURES ===================================
__ test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected __

    def test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected():
        """GC-WR-04 items 5-6: today the schema binds nothing between `classification` and
        `classification_reason`, so any pairing validates -- an admitted PUBLISHED row can carry an
        untracked reason, a refused CANDIDATE row can carry a committed-and-clean reason, a refused
        UNRESOLVED row can carry a draft-named reason, and an admitted ACTIVATED row can carry a
        committed-and-clean reason instead of the one activation reason."""
        admitted_published_untracked = copy.deepcopy(_minimal_valid_record())
        admitted_published_untracked["source_ledger"][0]["classification_reason"] = "SOURCE_UNTRACKED"
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:533: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_ledger_row_whose_reason_contradicts_its_classification_is_rejected
1 failed, 42 deselected in 0.32s
```

Leg 1 (admitted PUBLISHED + `SOURCE_UNTRACKED`) is RED directly from this pytest run. The remaining
three legs cannot be observed via the same run because leg 1's own assertion halts the test function
first (override rule 7's own exception: "Where the new API makes a pre-fix behavioural RED
impossible, also observe the test failing with the control neutralised"). A throwaway script
(`<scratchpad>/task1_all_legs_red.py`, never touching the tracked schema) called
`Draft202012Validator(ts._schema()).iter_errors(...)` directly against each of the other three
mutated records built with the test module's own `_minimal_valid_record()`. Verbatim:

```
leg b (refused CANDIDATE + COMMITTED_AND_CLEAN) valid: True
leg c (refused UNRESOLVED + DRAFT_NAMED) valid: True
leg d (admitted ACTIVATED + COMMITTED_AND_CLEAN) valid: True
```

All three legs (`valid: True`, i.e. no schema errors) validate on the unfixed schema -- the same
collapse leg 1 shows, confirmed for the legs the pytest run could not reach directly.

**Leg 5 -- `test_a_component_path_classification_whose_reason_contradicts_it_is_rejected`.**
Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py -k "test_a_component_path_classification_whose_reason_contradicts_it_is_rejected" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_a_component_path_classification_whose_reason_contradicts_it_is_rejected _

    def test_a_component_path_classification_whose_reason_contradicts_it_is_rejected():
        """GC-WR-04: the same unbound classification-to-reason pairing applies to component discovery
        rows -- component 1's first `discovered_path_classifications` entry set to PUBLISHED with
        SOURCE_UNTRACKED still validates today."""
        record = copy.deepcopy(_minimal_valid_record())
        record["component_inventory"][0]["discovered_path_classifications"][0]["reason"] = (
            "SOURCE_UNTRACKED"
        )
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'jsonschema.exceptions.ValidationError'>

tests\test_demo0_authority_record_schema.py:653: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record_schema.py::test_a_component_path_classification_whose_reason_contradicts_it_is_rejected
1 failed, 42 deselected in 0.20s
```

**Schema-untouched proof.** Immediately after capturing all five legs above,
`git diff --quiet -- schemas/demo0_authority_record.schema.json` was re-run and again exited `0` --
every RED above was observed with the schema exactly as committed, before Step B's edit.

**Step B -- fix (summary; see the committed diff for the full text).** `VALIDATED_CONTROL_IDS`
items `pattern` tightened to `^EMS-CTRL-(00[1-9]|0[1-7][0-9]|080)$`; `CORROBORATOR_DECLARED_COUNT`
given `"const": 80` in the READY `then`; four `if`/`then` pairs added to the `source_ledger` item's
`allOf` binding `classification` to its permitted `classification_reason` values, and the same four
pairs added to the `discovered_path_classifications` item's own new `allOf` binding `classification`
to `reason`; the root `description`'s "Fourth" sentence rewritten to name exactly which
contradictions the schema rejects structurally and to name items 7-8 and the writer tests that
close them (Task 2). `MISSING_CONTROL_IDS` left unchanged, out of this finding's scope.

**Step C -- verify.**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record_schema.py tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-> `64 passed` (43 schema-file tests, including the five new/extended ones and
`test_the_committed_record_still_validates_under_the_tightened_schema`; 21 authority-record tests).
`./.venv/Scripts/python.exe -c "import json; json.load(open('schemas/demo0_authority_record.schema.json', encoding='utf-8'))"`
exits `0`. `git diff --quiet -- generated/demo/demo_0_authority_record.json` exits `0`.

### Task 2 -- GC-WR-04 items 7-8, GC-IN-05, GC-IN-06: the writer refuses semantic contradictions,
### writes atomically, and main exits by name

**Step A -- RED, before any module edit.** Four new tests were written at the end of
`tests/test_demo0_authority_record.py`. Before running any of them,
`git diff --quiet -- src/hayes_verify/demo0_authority_record.py` exited `0`.

**Leg 1 -- `test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits` (item 7).**
Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py -k "test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
____ test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits ____

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_writer_refuses_a_drif0')

    def test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits(tmp_path) -> None:
        ...
        record = copy.deepcopy(_record())
        record["ems"]["commit_drift_from_pin"] = not record["ems"]["commit_drift_from_pin"]
        output_path = tmp_path / "contradictory_drift.json"
    
>       with pytest.raises(demo0_authority_record.AuthorityRecordInvalidError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'hayes_verify.demo0_authority_record.AuthorityRecordInvalidError'>

tests\test_demo0_authority_record.py:982: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits
1 failed, 24 deselected in 0.39s
```

`1 failed, 24 deselected` confirms selection. `DID NOT RAISE` -- the unfixed writer performs no
cross-field check at all, so an inverted drift flag reaches disk unrefused.

**Leg 2 -- `test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count` (item 8).**
Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py -k "test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_____ test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count ______

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_the_writer_refuses_a_filt0')

    def test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count(tmp_path) -> None:
        ...
        record = copy.deepcopy(_record())
        record["ems"]["dirty_path_count_filtered"] = record["ems"]["dirty_path_count_raw"] + 1
        output_path = tmp_path / "contradictory_dirty_count.json"
    
>       with pytest.raises(demo0_authority_record.AuthorityRecordInvalidError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'hayes_verify.demo0_authority_record.AuthorityRecordInvalidError'>

tests\test_demo0_authority_record.py:996: Failed
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count
1 failed, 24 deselected in 0.21s
```

`1 failed, 24 deselected` confirms selection. `DID NOT RAISE` -- same collapse, for the dirty-count
contradiction.

**Leg 3 -- `test_an_interrupted_write_leaves_the_previous_record_intact` (GC-IN-05).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py -k "test_an_interrupted_write_leaves_the_previous_record_intact" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_________ test_an_interrupted_write_leaves_the_previous_record_intact _________

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_an_interrupted_write_leav0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001AF20BFFFE0>

    def test_an_interrupted_write_leaves_the_previous_record_intact(tmp_path, monkeypatch) -> None:
        ...
        output_path = tmp_path / "record.json"
        output_path.write_text("PREVIOUS\n", encoding="utf-8")
    
        def _interrupting_dump(obj, fh, *args, **kwargs):
            fh.write('{"partial": true')
            raise OSError("synthetic interrupt")
    
        monkeypatch.setattr(demo0_authority_record.json, "dump", _interrupting_dump)
    
        with pytest.raises(OSError):
            demo0_authority_record.write_authority_record(_record(), output_path=output_path)
    
>       assert output_path.read_text(encoding="utf-8") == "PREVIOUS\n"
E       assert '{"partial": true' == 'PREVIOUS\n'
E         
E         - PREVIOUS
E         + {"partial": true

tests\test_demo0_authority_record.py:1021: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_an_interrupted_write_leaves_the_previous_record_intact
1 failed, 24 deselected in 0.18s
```

`1 failed, 24 deselected` confirms selection. This is a content `AssertionError`, not `DID NOT
RAISE` -- the unfixed writer opens `output_path` directly (truncating it) before writing, so the
interrupted `json.dump`'s partial fragment lands in the committed artifact's own path.

**Leg 4 -- `test_an_unwritable_record_exits_with_a_named_code_not_a_traceback` (GC-IN-06).**
Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py -k "test_an_unwritable_record_exits_with_a_named_code_not_a_traceback" --basetemp=.pytest-temp`.
The RED form of this test references no new symbol (no `EXIT_AUTHORITY_RECORD_INVALID`
assertion -- that is added after GREEN). Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
______ test_an_unwritable_record_exits_with_a_named_code_not_a_traceback ______

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_an_unwritable_record_exit0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000208110C01D0>
capsys = <_pytest.capture.CaptureFixture object at 0x00000208110861B0>

    def test_an_unwritable_record_exits_with_a_named_code_not_a_traceback(
        tmp_path, monkeypatch, capsys
    ) -> None:
        ...
        output_path = tmp_path / "r.json"
>       exit_code = demo0_authority_record.main(["--output", str(output_path)])
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests\test_demo0_authority_record.py:1043: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

src\hayes_verify\demo0_authority_record.py:546: in main
    write_authority_record(record, output_path=output_path)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

record = {'component_inventory': [{'declared_paths': ['src/hayes_verify/cli.py'], ...}

    def write_authority_record(record: dict, *, output_path: Path) -> None:
        ...
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        errors = sorted(validator.iter_errors(record), key=lambda e: list(e.path))
        if errors:
            first = errors[0]
>           raise AuthorityRecordInvalidError(f"{first.json_path}: {first.message}")
E           hayes_verify.demo0_authority_record.AuthorityRecordInvalidError: $.ems.provider_error: None was expected

src\hayes_verify\demo0_authority_record.py:514: AuthorityRecordInvalidError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_an_unwritable_record_exits_with_a_named_code_not_a_traceback
1 failed, 24 deselected in 0.18s
```

`1 failed, 24 deselected` confirms selection. `AuthorityRecordInvalidError` propagates straight
out of `main` uncaught -- exactly GC-IN-06's issue. None of the four legs above is an
`AttributeError`/`ImportError`.

**Module-untouched proof.** Immediately after capturing all four legs above,
`git diff --quiet -- src/hayes_verify/demo0_authority_record.py` was re-run and again exited `0`.

**Step B -- fix (summary; see the committed diff for the full text).** Added
`_semantic_contradictions(record: dict) -> list[str]`, checking the two cross-field contradictions
in a fixed order; `write_authority_record` calls it after schema validation and before any file is
opened, raising `AuthorityRecordInvalidError` naming the first contradiction. The write itself
is now atomic: `output_path.with_name(output_path.name + ".tmp")` is written, flushed and closed,
then `os.replace`d onto `output_path`; any exception during the write unlinks the `.tmp` file
(`FileNotFoundError` suppressed) and re-raises. Added `EXIT_AUTHORITY_RECORD_INVALID: Final[int] =
3`; `main` now wraps `write_authority_record` in `try`/`except AuthorityRecordInvalidError`,
printing `f"AuthorityRecordInvalidError: {exc}"` to stderr and returning that code -- every other
exception still propagates uncaught. Module docstring and `write_authority_record`'s own docstring
both updated to name the three guards (schema, semantic, atomic write) and their tests.

**Step C -- GREEN.** The GC-IN-06 test's constant assertion
(`exit_code == demo0_authority_record.EXIT_AUTHORITY_RECORD_INVALID`) and the positive-control
test `test_the_committed_record_carries_no_semantic_contradiction` were added after this fix, not
before.
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-> `26 passed`.
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py tests/test_demo0_authority_record_schema.py --basetemp=.pytest-temp`
-> `69 passed`.
`grep -n "def _semantic_contradictions\|os.replace\|EXIT_AUTHORITY_RECORD_INVALID" src/hayes_verify/demo0_authority_record.py`
returns all three (lines 143, 513, 602 for the definitions; further references in docstrings and
`main`). Ruff clean on both edited files after fixing one `SIM102`/`E501` pair (a nested `if`
combined into a single boolean, and its line split across two names) found and fixed inline
(Rule 1). `git diff --quiet -- generated/demo/demo_0_authority_record.json` exits `0`;
`git status --porcelain --untracked-files=all -- generated/demo` prints nothing -- no `.tmp` file
was left behind. Wave 2D fingerprint (`e3f9c8934335cc865d929552b411ff96fc5b343e`) and
`../ems/.git/index` (94516 bytes, sha256 prefix `49f71b301fef23b9`, mtime `2026-08-17 11:25:14.26
-0400`) both unchanged from plan start.

### Phase-gate re-run (pre-SUMMARY-commit)

`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
-- see 15-24-SUMMARY.md for the verbatim result, re-run again after the SUMMARY commit per
standing rule 8.


## Plan 15-25

Closes GC-WR-08 (residual of WR-12): the interpreter-binding gate is widened to catch six new
forms (case-insensitive interpreter/launcher matching, the windowless interpreter suffix, a bare
test-runner console script or its uv wrapper as a command's first word, and a relative venv
interpreter reached after an earlier directory change on the same line), and its scan surface is
widened from `15-*-PLAN.md`/`15-*-SUMMARY.md`/`tests/test_demo0_*.py` to every `15-*.md` phase
document except the two review documents that quote offenders by design. Two developer rulings
apply (both 2026-09-10, both via the orchestrator's own `AskUserQuestion`, both transcribed
verbatim in `STATE.md` section Decisions): the first accepts correcting ten bare-runner commands
in `15-RESEARCH.md`'s validation table in place; the second, reached after this plan stopped and
returned once, accepts pinning (not editing) six genuine hits the widened detector found in five
already-committed `15-*-SUMMARY.md` documents -- the same accept-and-pin shape as Phase 12's
Q12-A ruling.

### Task 1 -- GC-WR-08 detector: case variants, the windowless interpreter, bare runners, uv,
### directory-change invalidation, and the six-line historical pin

**Step A -- RED, before any detector change.** Both new tests were written first, against the
unwidened `_INTERPRETER_TOKEN`/`_ARGUMENT_SHAPE` and no bare-runner rule at all.

**Leg 1 -- `test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes`
(new).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes _

    def test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes() -> None:
        """T-15-371's enforcing check (GC-WR-08, residual of WR-12): the reviewer's own six newly
        measured unflagged forms. Each offender is built by joining short fragments at test time --
        the interpreter word, the runner console script's name, and the wrapper that launches it are
        each split across two joined literals -- so this file's own source never carries a contiguous
        unbound invocation of its own (see the module docstring's "Self-scanning discipline"
        paragraph). RED on current code: none of these is flagged."""
        interpreter = "py" + "thon"
        runner = "py" + "test"
        wrapper = "u" + "v"

        offending_lines = (
            interpreter.capitalize() + " -m " + runner + " tests/",
            interpreter.upper() + ".EXE -m " + runner + " tests/",
            interpreter + "w -m " + runner + " tests/",
            interpreter + "w.exe scripts/x.py",
            runner + " tests/test_demo0_git_reader.py",
            "`" + runner + " tests/test_demo0_git_reader.py`",
            "<automated>" + runner + " tests/x.py</automated>",
            wrapper + " run " + runner + " tests/",
            "cd ../hayes-aa4-runtime-promotion && .venv/Scripts/" + interpreter + ".exe -m " + runner,
        )
        for line in offending_lines:
            offenders = _bare_python_invocations(line)
>           assert offenders, f"expected an offender for: {line!r}"
E           AssertionError: expected an offender for: 'Python -m pytest tests/'
E           assert ()

tests\test_demo0_phase_governance.py:291: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes
1 failed, 7 deselected in 0.08s
```

`1 failed, 7 deselected` confirms the `-k` selector picked exactly this one test. The
`interpreter.capitalize()` leg's failure halts the loop before the remaining eight legs run; each
of the other eight forms (upper-cased `.EXE`, the windowless suffix bare and `.exe`-suffixed, the
bare runner as a line's first word, the same behind a backtick, the same behind an `<automated>`
tag, the uv-wrapped runner, and the `cd`-then-relative-venv form) was independently confirmed
unflagged on the unwidened code by direct `_bare_python_invocations(line)` calls in the same
pre-Step-B session (all return `()`). The wrapper leg's argument was later completed from a bare
`tests/` to a full test-file path (`tests/test_demo0_git_reader.py`) before Step B's widening
made it relevant -- the wrapper leg itself was never the one causing this RED.

**Leg 2 -- `test_the_detector_still_ignores_prose_and_the_bound_runner` (new, false-positive
control).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_the_detector_still_ignores_prose_and_the_bound_runner" --basetemp=.pytest-temp`.
Verbatim:

```
.                                                                        [100%]
1 passed, 7 deselected in 0.04s
```

Passes both before and after Step B, as required of a false-positive control.

**Step B -- widen.** `_INTERPRETER_TOKEN` compiled `re.IGNORECASE`; its alternation widened to
admit the windowless suffix (`python(?:w|3(?:\.\d+)?)?|py`). New constants `_RUNNER_WORD`/
`_UV_WORD` (each built from joined fragments at module load), `_COMMAND_START` (line start,
backtick, `<automated>`, a shell prompt's `$ `, or a chain separator), `_RUNNER_INVOCATION` (the
runner, optionally `.exe`-suffixed, optionally reached through the uv wrapper's own `run`
subcommand, as a command's first word), `_RUNNER_ARGUMENT_SHAPE` (a flag or a path-shaped token
after it), and `_DIRECTORY_CHANGE` (an earlier `cd` command sharing the line). `_bare_python_invocations`
now folds two line-level predicates, `_line_has_offending_interpreter` (interpreter-token rule,
now overridden by `_DIRECTORY_CHANGE` when it would otherwise bind) and `_line_has_offending_runner`
(the new first-word rule), keeping its own name and `(lineno, line)` return shape.

**Deviation found and fixed in Step B (Rule 1 -- a bug in this plan's own new rule; no forbidden
file touched).** The first cut of the bare-runner rule additionally flagged three lines that are
not genuine offenders: `15-11-PLAN.md:94`, `15-12-PLAN.md:75`, `15-13-PLAN.md:83`. Each is a
single already-bound command (the repository-relative interpreter with its module flag) that
Markdown soft-wraps across two physical lines -- the interpreter and `-m` end one physical line,
and the runner's own name opens the next. The naked line-start branch of `_COMMAND_START` read
that continuation as a fresh command. Fixed with a new guard constant,
`_MODULE_FLAG_AT_LINE_END`, and a check in `_line_has_offending_runner`: a match at true line
start (not a backtick/`<automated>`/chain-separator start) is skipped when the previous physical
line ends in a lone module flag. Re-verified: all three PLAN.md lines no longer flag, and every
Task 1 positive leg (all nine forms in Leg 1 above, independently re-checked one by one) still
flags after the guard was added.

**Step C -- measure the (still un-widened-scope) surface. Genuine historical hits found.**
Running the widened detector (post-Step-B, pre-pin) over `_scanned_files()`'s existing
`15-*-PLAN.md`/`15-*-SUMMARY.md`/`tests/test_demo0_*.py` surface -- unchanged by this task, since
Task 2 is what widens the scope -- found exactly six further hits, all genuine, all in
`15-*-SUMMARY.md` documents this plan may never edit:

| # | File | Line | Category | Form, described in words | Disposition |
|---|------|------|----------|---------------------------|--------------|
| 1 | `15-01-SUMMARY.md` | 115 | (b) | A `**Verification:**` bullet, backtick-quoting the bare runner console script with a `-q` flag and a test-file path argument, no interpreter binding on the line. | Pinned per developer ruling 2026-09-10 (second entry) |
| 2 | `15-02-SUMMARY.md` | 175 | (b) | Same shape as #1, a different test-file path argument. | Pinned per developer ruling 2026-09-10 (second entry) |
| 3 | `15-03-SUMMARY.md` | 165 | (b) | A prose sentence backtick-quoting the bare runner console script with a `-k` selector-flag argument. | Pinned per developer ruling 2026-09-10 (second entry) |
| 4 | `15-06-SUMMARY.md` | 248 | (b) | Same shape as #3, a different `-k` selector, inside a numbered deviation entry. | Pinned per developer ruling 2026-09-10 (second entry) |
| 5 | `15-06-SUMMARY.md` | 257 | (b) | A `**Verification:**` bullet, same `-k` selector as #4, bare. | Pinned per developer ruling 2026-09-10 (second entry) |
| 6 | `15-11-SUMMARY.md` | 229 | (b) | A sentence naming "the project's pinned Python interpreter" in prose, immediately before backtick-quoting the bare runner console script with a `-q` flag -- the binding is stated in English, not spelled on the line. | Pinned per developer ruling 2026-09-10 (second entry) |

None of these six is a false positive of the widened rule: each genuinely reads as
`` `runner-word -flag [path]` `` with no interpreter token on the same physical line. This plan
first stopped and returned with exactly this file/line list and no fix applied (no exemption
pinned, no rule weakened, no historical document edited). The developer's second ruling (STATE.md
section Decisions) resolves it: pin the six lines by exact hash rather than editing history or
widening any rule's own tolerance. The orchestrator independently re-measured the full Task-2
surface (every `15-*.md` except the two review documents, fenced blocks blanked for non-plan/
summary documents) against this same widened detector and confirmed exactly 16 hits total --
these 6 plus the 10 already-ruled `15-RESEARCH.md` lines, nothing else.

**Step D -- the pin's own test, and its neutralised controls.** `_PINNED_HISTORICAL_RUNNER_LINES`
holds exactly the six (document name, 1-based line number, sha256 hex of that physical line's
text) triples above -- hashes only, never the line text, per this file's own self-scanning
discipline. `_is_pinned_historical_runner_line` is consulted only at the scanning test's own call
site (the pinned document + line + current-line-hash must all match); `_bare_python_invocations`
itself stays a pure per-line predicate, unaware of any document name. New test
`test_the_pinned_historical_runner_lines_are_exact_and_still_offending` asserts: the pinned set
has exactly six members; each pinned document exists; each pinned line still exists and still
hashes to its pinned value; and each pinned line is still actually flagged by
`_bare_python_invocations` on its own (non-vacuity -- a pin that stopped being needed would be
silently hiding a future rule regression rather than recording a real historical exemption).

Neutralised control A -- drop one pin (`15-01-SUMMARY.md:115`) from a scratchpad copy of the
module (the real repository's `_PHASE_FIFTEEN_DIR`/`_TESTS_DIR` patched back onto the copy after
import, so it still reads the real, untouched SUMMARY documents); the scanning test must then
fail on that one now-unpinned line. Verbatim:

```
=== Control A: drop one pin (15-01-SUMMARY.md:115) -- scanning test must fail ===
Traceback (most recent call last):
  File ".../15-25-pin-neutralised-control.py", line 49, in <module>
    mod_a.test_no_phase_fifteen_plan_invokes_a_bare_python()
  File ".../15-25-pin-control-a-dropped.py", line 319, in test_no_phase_fifteen_plan_invokes_a_bare_python
    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(offenders)
           ^^^^^^^^^^^^^
AssertionError: bare `python` invocation(s) found:
15-01-SUMMARY.md:115: - **Verification:** `pytest -q tests/test_demo0_git_reader.py` -- 11 passed, 0 failed.
```

Neutralised control B -- corrupt one pinned hash (`15-11-SUMMARY.md:229`, replaced with a
plainly-wrong digest string) in a second scratchpad copy; the new pin-verification test must then
fail, naming exactly that entry as having changed or moved. Verbatim:

```
=== Control B: corrupt one pinned hash (15-11-SUMMARY.md:229) -- new test must fail ===
Traceback (most recent call last):
  File ".../15-25-pin-neutralised-control.py", line 66, in <module>
    mod_b.test_the_pinned_historical_runner_lines_are_exact_and_still_offending()
  File ".../15-25-pin-control-b-corrupted.py", line 351, in test_the_pinned_historical_runner_lines_are_exact_and_still_offending
    assert actual_digest == expected_digest, (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 15-11-SUMMARY.md:229 no longer hashes to its pinned value -- the line changed or moved
```

Both scratchpad-only copies; neither the tracked module nor any of the five real SUMMARY documents
was touched to produce these two REDs.

**Step E -- verify.** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
-> `9 passed`. WR-12's two cited tests
(`test_the_detector_flags_option_flags_the_py_launcher_and_foreign_interpreters`,
`test_the_detector_binds_only_the_repository_relative_venv`) both still pass, unaffected by
either the widening or the pin. `./.venv/Scripts/ruff.exe check tests/test_demo0_phase_governance.py`
-> `All checks passed!`. No line in the edited file exceeds 100 characters (swept). Line-length
regression gate: `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
-> `8 passed`. All five pinned SUMMARY documents proven byte-unchanged:
`git diff --quiet -- .planning/phases/15-authority-resolution-discovery/15-01-SUMMARY.md
.planning/phases/15-authority-resolution-discovery/15-02-SUMMARY.md
.planning/phases/15-authority-resolution-discovery/15-03-SUMMARY.md
.planning/phases/15-authority-resolution-discovery/15-06-SUMMARY.md
.planning/phases/15-authority-resolution-discovery/15-11-SUMMARY.md` exits `0`. Wave 2D fingerprint
(`e3f9c8934335cc865d929552b411ff96fc5b343e`) and `../ems/.git/index` (94516 bytes, sha256 prefix
`49f71b301fef23b9`, mtime `2026-08-17 11:25:14.26 -0400`) both unchanged from plan start.


### Task 2 -- GC-WR-08 scope: the scan reaches every 15-*.md document, with exact-name review
### exemptions and fence exemptions only outside plans and summaries

**Step A -- RED, before any scope change.** The reach test was written first, against the
unwidened `_scanned_files()` (plans, summaries and test files only).

**`test_every_phase_fifteen_document_is_reached_by_the_scanner` (new).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_every_phase_fifteen_document_is_reached_by_the_scanner" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_________ test_every_phase_fifteen_document_is_reached_by_the_scanner _________

    def test_every_phase_fifteen_document_is_reached_by_the_scanner() -> None:
        """..."""
        assert _REVIEW_DOCUMENTS_QUOTING_OFFENDERS == frozenset(
            {"15-REVIEW.md", "15-REVIEW-GAPCLOSURE.md"}
        )

        scanned = {p.name for p in _scanned_files()}
        all_documents = {p.name for p in _PHASE_FIFTEEN_DIR.glob(_DOCUMENT_GLOB)}
        assert all_documents, f"{_DOCUMENT_GLOB} derivation under {_PHASE_FIFTEEN_DIR} found nothing"

        expected = all_documents - _REVIEW_DOCUMENTS_QUOTING_OFFENDERS
        missing = expected - scanned
>       assert not missing, f"phase document(s) not reached by the scanner: {sorted(missing)}"
E       AssertionError: phase document(s) not reached by the scanner: ['15-AUTHORITY-DECISIONS.md', '15-COMPONENT-INVENTORY.md', '15-CONTEXT.md', '15-DISCUSSION-LOG.md', '15-GAP-RED-OBSERVATIONS.md', '15-MUTATION-LEDGER.md', '15-PATTERNS.md', '15-RED-OBSERVATIONS.md', '15-RESEARCH.md', '15-REVIEW-DISPOSITIONS.md', '15-VALIDATION.md']
E       assert not {'15-AUTHORITY-DECISIONS.md', '15-COMPONENT-INVENTORY.md', '15-CONTEXT.md', '15-DISCUSSION-LOG.md', '15-GAP-RED-OBSERVATIONS.md', '15-MUTATION-LEDGER.md', ...}

tests\test_demo0_phase_governance.py:429: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_phase_governance.py::test_every_phase_fifteen_document_is_reached_by_the_scanner
1 failed, 9 deselected in 0.08s
```

`1 failed, 9 deselected` confirms the `-k` selector picked exactly this one test. The eleven
named documents are exactly the phase's own non-plan, non-summary, non-review `.md` files
(measured independently against `ls .planning/phases/15-authority-resolution-discovery/15-*.md`
in the same session) -- including this plan's own `15-GAP-RED-OBSERVATIONS.md` and
`15-VALIDATION.md`, where executors record the commands they ran.

**Step B -- widen the scope.** `_DOCUMENT_GLOB = "15-*.md"` and
`_REVIEW_DOCUMENTS_QUOTING_OFFENDERS = frozenset({"15-REVIEW.md", "15-REVIEW-GAPCLOSURE.md"})`
added. `_scanned_files()` now globs `_DOCUMENT_GLOB` under the phase directory, excludes exactly
the two review names, and still adds every `tests/test_demo0_*.py` file -- name and return shape
unchanged. New `_is_plan_or_summary(path)` and `_scannable_text(path)`: plans, summaries, and
`.py` files scan in full; every other document has its fenced (``` or ~~~) blocks blanked,
line numbers preserved, before scanning. `test_no_phase_fifteen_plan_invokes_a_bare_python` and
`test_the_venv_interpreter_is_the_one_actually_spelled_in_every_scanned_command` both now read
through `_scannable_text` instead of a raw `path.read_text`. New
`test_fence_exemption_never_applies_to_plans_or_summaries(tmp_path)` added (see Step D).

**Step C -- measure the widened surface. Result: exactly the ten already-ruled `15-RESEARCH.md`
lines, nothing else.** Running both scanning tests over the fully widened surface (post-Step-B)
found only the ten lines the first developer ruling (2026-09-10, first entry) already named:
`15-RESEARCH.md:1114-1122` (nine validation-table rows) and `:1129` (the sampling-rate
paragraph). Full command and verbatim output:

`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`

```
F.........                                                               [100%]
================================== FAILURES ===================================
______________ test_no_phase_fifteen_plan_invokes_a_bare_python _______________
    ...
>       assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(offenders)
E       AssertionError: bare `python` invocation(s) found:
E         15-RESEARCH.md:1114: | AUTH-01 | Hayes commit + EMS commit resolved from git, not transcribed; branch/tag/dirty-count present | unit | `pytest tests/test_demo0_git_reader.py -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1115: | AUTH-01 | `commit_drift_from_pin` computed live, not hard-coded | unit, non-vacuity | `pytest tests/test_demo0_git_reader.py -k drift -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1116: | AUTH-02 | Every cited source classified PUBLISHED/CANDIDATE/ACTIVATED/UNRESOLVED | unit | `pytest tests/test_demo0_source_classifier.py -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1117: | AUTH-02 | A CANDIDATE source cannot raise `demo_eligible` to true, observed RED first against the real D15-10 fixtures | unit, RED-first | `pytest tests/test_demo0_source_classifier.py -k candidate_cannot -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1118: | AUTH-02 | `ACTIVATED` partition is empty over the real ledger, AND the classifier is not structurally incapable of it | unit + structural non-vacuity (Pitfall 3) | `pytest tests/test_demo0_source_classifier.py -k activated -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1119: | AUTH-03 | Population gate fails closed on all 9 mutant arms (5 SC3-named + absence/emptiness + corroborator-disagreement), each with its own exact `BLOCKING_REASON` | mutation-kill | `pytest tests/test_demo0_population_gate_mutation_kills.py -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1120: | AUTH-03 | The unmutated real catalog passes (80 unique IDs, both endpoints present, no missing/dup) | unit, positive path | `pytest tests/test_demo0_population_gate.py -k real_catalog -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1121: | AUTH-04 | All 17 components resolve to found/moved/absent, none silently skipped | unit + non-vacuity (`_discovery_drift`-style) | `pytest tests/test_demo0_component_discovery.py -x --basetemp=.pytest-temp` | Wave 0 |
E         15-RESEARCH.md:1122: | AUTH-04 | `_SWEPT_MODULE_STEM_GLOBS` widened to include `demo0_*.py`, drift assertion updated in the same edit | regression | `pytest tests/test_portfolio_enforced_claim_gate.py -x --basetemp=.pytest-temp` | exists, needs edit not creation |
E         15-RESEARCH.md:1129:   (`pytest tests/test_demo0_*.py --basetemp=.pytest-temp`), plus
tests\test_demo0_phase_governance.py:374: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_phase_governance.py::test_no_phase_fifteen_plan_invokes_a_bare_python
1 failed, 10 passed in 0.64s
```

**Step C classification table.** Every reported line, classified per the plan's own scheme, plus
the earlier Task 1 discovery for completeness (same table shape, both dispositions carried by
developer rulings dated 2026-09-10):

| # | File | Line(s) | Category | Form, described in words | Disposition |
|---|------|---------|----------|---------------------------|--------------|
| 1-9 | `15-RESEARCH.md` | 1114-1122 | (c) | Nine Phase-Requirements-to-Test-Map table rows, each backtick-quoting the bare runner console script with an `-x` flag (row 9 a different regression flag set) and a test-file path argument, no interpreter binding on the cell. | Corrected in place per developer ruling 2026-09-10 (first entry) |
| 10 | `15-RESEARCH.md` | 1129 | (c) | A parenthetical in the "Per wave merge" sampling-rate bullet, backtick-quoting the bare runner console script with a glob-shaped test-path argument, no interpreter binding on the line. | Corrected in place per developer ruling 2026-09-10 (first entry) |
| -- | (six lines, see Task 1's own table above) | -- | (b) | (see Task 1) | Pinned per developer ruling 2026-09-10 (second entry) |

No other file and no other line reported by either scanning test over the fully widened surface.
The orchestrator's own independent re-measurement of this same widened detector over the full
Task-2 surface (every `15-*.md` except the two review documents, fenced blocks blanked for
non-plan/summary documents, plus `tests/test_demo0_*.py`) confirmed exactly 16 hits total --
these 10 plus Task 1's 6 -- nothing else, before this plan proceeded past the second stop-and-
return.

**Step D -- neutralised control for the fence test.** In a scratchpad copy of the module (not the
tracked file), `_scannable_text`'s plan/summary check was removed so the fence exemption applies
to every document regardless of class; `test_fence_exemption_never_applies_to_plans_or_summaries`
was then called directly against a real temporary directory. It failed on the plan-named leg, as
required of a neutralised control. Verbatim:

```
=== Fence exemption applied to EVERY document (plans included) -- test must fail ===
Traceback (most recent call last):
  File ".../15-25-fence-neutralised-control.py", line 35, in <module>
    mod.test_fence_exemption_never_applies_to_plans_or_summaries(Path(tmp))
  File ".../15-25-fence-control-neutralised.py", line 486, in test_fence_exemption_never_applies_to_plans_or_summaries
    assert plan_offenders, "a fenced offender inside a plan document must still be reported"
           ^^^^^^^^^^^^^^
AssertionError: a fenced offender inside a plan document must still be reported
```

Scratchpad-only copy; the tracked module was never mutated to produce this RED.

**Step E -- verify (post-RESEARCH.md-correction; see the correction's own commit below).**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
-> `11 passed`. Full demo0 surface in one process:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
-> see 15-25-SUMMARY.md for the verbatim result. Ruff clean; no line in the edited file exceeds
100 characters; line-length regression gate green. Acceptance probe:
`./.venv/Scripts/python.exe -c "import sys; sys.path.insert(0,'tests'); import test_demo0_phase_governance as g; s={p.name for p in g._scanned_files()}; print('15-VALIDATION.md' in s, '15-GAP-RED-OBSERVATIONS.md' in s, '15-REVIEW.md' in s)"`
-> `True True False`. Wave 2D fingerprint and `../ems/.git/index` unchanged from plan start.

## Plan 15-26

Closes GC-IN-02 (the disposition gate resolved only one citation per row, not every citation),
appends a dated amendment to `15-REVIEW-DISPOSITIONS.md` naming the ten rows the gap-closure
re-review found closed only for the measured shape, and writes the new standalone
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`, dispositioning all 15 `15-REVIEW-GAPCLOSURE.md` findings.
A records plan: no production `src/` file is touched.

### Task 1 -- GC-IN-02 and the new gates (RED)

**Step A -- behaviour-preserving refactor.** `_closed_row_problems(text: str) -> list[str]` was
extracted from `test_every_closed_disposition_names_a_test_that_exists`, with the then-current
any-one-resolves rule preserved exactly. The file stayed green:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp`
-> `4 passed` (the four tests that existed at that point).

**Step B -- RED, the invented-citation test, captured under the pre-fix any-one-resolves rule.**
`_closed_row_problems`'s closed-row check was temporarily reverted in-place to "at least one
citation resolves" (the Step A shape) so the new test's failure is genuinely behavioural, not an
artifact of a change already landed. Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py::test_the_citation_checker_rejects_a_row_with_one_invented_citation --basetemp=.pytest-temp -rf`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_____ test_the_citation_checker_rejects_a_row_with_one_invented_citation ______

    def test_the_citation_checker_rejects_a_row_with_one_invented_citation() -> None:
        ...
        problems = _closed_row_problems(table)
>       assert any("CR-01" in p and "test_that_does_not_exist" in p for p in problems), problems
E       AssertionError: []
E       assert False
E        +  where False = any(<generator object ...>)

tests\test_demo0_review_dispositions.py:307: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_review_dispositions.py::test_the_citation_checker_rejects_a_row_with_one_invented_citation
1 failed in 0.09s
```

A synthetic one-row `closed` table citing one real test
(`tests/test_demo0_git_reader.py::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception`)
and one invented one (`tests/test_demo0_git_reader.py::test_that_does_not_exist`) reports zero
problems under the old any-one-resolves rule -- the invented citation hides behind the real one,
exactly GC-IN-02's own finding. The every-citation fix was then restored (`unresolved = [c for c
in citations if not _defines_test(*c)]`), and the same command re-run: `1 passed`.

**Step B -- RED, the three new-document/amendment tests, captured before either document
exists.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py -k "test_every_gap_closure_review_finding_is_dispositioned_exactly_once or test_every_closed_gap_closure_disposition_names_only_tests_that_exist or test_the_amendment_supersedes_exactly_the_ten_partially_closed_rows" -rf --basetemp=.pytest-temp`.
Verbatim (abridged to the assertion/exception line each):

```
FFF                                                                      [100%]
________ test_every_gap_closure_review_finding_is_dispositioned_exactly_once ________
>       disposition_text = _GC_DISPOSITIONS_PATH.read_text(encoding="utf-8")
E       FileNotFoundError: [Errno 2] No such file or directory: '...15-REVIEW-GAPCLOSURE-DISPOSITIONS.md'
________ test_every_closed_gap_closure_disposition_names_only_tests_that_exist ________
>       disposition_text = _GC_DISPOSITIONS_PATH.read_text(encoding="utf-8")
E       FileNotFoundError: [Errno 2] No such file or directory: '...15-REVIEW-GAPCLOSURE-DISPOSITIONS.md'
________ test_the_amendment_supersedes_exactly_the_ten_partially_closed_rows ________
    text = _DISPOSITIONS_PATH.read_text(encoding="utf-8")
>       assert _AMENDMENT_HEADING in text, "amendment heading not found"
E       AssertionError: amendment heading not found
3 failed, 7 deselected in 0.12s
```

The two document-coverage/content tests fail on the document's absence -- per the 15-17 precedent
(overrides rule 7), a document-absent `FileNotFoundError` is not an API-shape RED to be excluded;
there is no pre-fix behaviour to observe for a document that does not exist yet. The amendment
test fails with a genuine `AssertionError` (the heading is not present in the file), since the
amendment section itself is prose, not a new symbol.

The two immutability/prefix tests
(`test_the_gap_closure_review_is_byte_unchanged_since_its_commit`,
`test_the_round_one_disposition_record_only_grows`) both pass today, since neither document has
been touched by anything this plan does yet -- exactly as the plan's own `<behavior>` block
predicts. Non-vacuity for both is the Step D probe below.

**Selector-precedence disclosure.** The plan's own Task 1 `<verify>` selector --
`-k "citation or byte_unchanged or only_grows or missing_and_an_undeclared or dispositioned_exactly_once and not gap_closure"`
-- was run and measured directly, per the binding overrides' own instruction to verify every `-k`
selector actually selects what it claims. `and` binds tighter than `or` in a pytest `-k`
expression (same as Python), so this parses as `citation OR byte_unchanged OR only_grows OR
missing_and_an_undeclared OR (dispositioned_exactly_once AND NOT gap_closure)` -- **not** as if
`not gap_closure` applied to every term. Measured:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp -k "citation or byte_unchanged or only_grows or missing_and_an_undeclared or dispositioned_exactly_once and not gap_closure"`
-> `6 passed, 4 deselected in 0.21s`. The six selected are
`test_every_review_finding_is_dispositioned_exactly_once`,
`test_the_citation_checker_rejects_a_row_with_one_invented_citation`,
`test_the_gap_closure_review_is_byte_unchanged_since_its_commit`,
`test_the_round_one_disposition_record_only_grows`,
`test_the_original_review_is_byte_unchanged_since_its_commit`, and
`test_the_disposition_parser_reports_a_missing_and_an_undeclared_row` (confirmed by
`--collect-only -q` against the same expression). The literal selector never reaches
`test_every_gap_closure_review_finding_is_dispositioned_exactly_once` or
`test_every_closed_gap_closure_disposition_names_only_tests_that_exist` at all (their own names
both contain the substring `gap_closure`, which the trailing `and not gap_closure` clause
excludes only from the fifth OR-arm's own match, not from the whole expression) -- both were
instead verified directly by name, above and after Task 2. This is disclosed as the plan itself
instructs (the SUMMARY calls this out; no test or selector was weakened to compensate).

**Step C -- fix GC-IN-02, and the real 28-row table.** After the every-citation fix and the
three-form `_citations` (full `tests/<file>.py::<name>`; a bare `::<name>` continuation resolved
against the nearest preceding file mention; a bare `test_<name>` token resolved the same way),
the real 28-row table in `15-REVIEW-DISPOSITIONS.md` was walked with the same logic (throwaway
scratchpad script, read-only): **54 citations found across the 28 closed rows, all 54 resolve to
a real, module-level test function -- zero unresolved.** Per-row citation counts matched the two
rows the interfaces block calls out by shape: WR-04 (1 full + 6 bare `test_<name>` continuations
= 7) and WR-09 (1 full + 3 bare `::<name>` continuations = 4). No row's citation failed to
resolve, so no STOP-AND-RETURN condition fired.
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py::test_every_closed_disposition_names_a_test_that_exists --basetemp=.pytest-temp`
-> `1 passed`.

**Step D -- non-vacuity probes (scratchpad, never committed; tracked files untouched).** Ran
in-process against the real, imported test module, monkeypatching `subprocess.run` to fabricate a
wrong "committed" answer for exactly one git call each -- never touching a tracked byte. Script:
`15-26-step-d-probe.py` in the session scratchpad. This particular execution was captured after
Task 2's own documents already existed (a Rule 10 process disclosure: the probe was re-run once
Task 2 landed, not only in Task-1-only state); the two probes' own logic is unaffected by that --
each fabricates only the *committed*-side git answer and checks it against whatever the working
file's real bytes are at the moment it runs, so the proof is equally valid, and slightly stronger
(it also confirms the guard still fires correctly against the post-amendment file, not only the
pre-amendment one).

Probe 1 (`test_the_gap_closure_review_is_byte_unchanged_since_its_commit`): the `rev-parse
9b378754d6:<path>` call was faked to return forty zero characters instead of the real committed
hash.

```
PROBE 1: AssertionError observed -- ('c1cf84773ece5837938b1128ef732f88d0a0d67e', '0000000000000000000000000000000000000000')
```

Probe 2 (`test_the_round_one_disposition_record_only_grows`): the `show
3be830fedf:<path>` call was faked to return bytes that are not a prefix of the real working file.

```
PROBE 2: AssertionError observed -- committed bytes are not a prefix of the working file
```

Untouched-file proof, measured immediately after both probes ran (post-Task-2 state, per the
disclosure above):

```
UNTOUCHED: .../15-REVIEW-GAPCLOSURE.md -- 32627 bytes, sha256 prefix a80cfa6608a2e7f7
UNTOUCHED: .../15-REVIEW-DISPOSITIONS.md -- 35259 bytes, sha256 prefix 7a77d073ba796428
```

`15-REVIEW-GAPCLOSURE.md`'s byte count and prefix match the plan-start measurement exactly (32627
bytes) -- untouched throughout the whole plan, as required (it is never edited by this plan at
all). `15-REVIEW-DISPOSITIONS.md`'s own count (35259 bytes) reflects its state *after* Task 2's
own append (25753 pre-amendment + this plan's own insertion), confirming the probe ran against
the file as it stood at that point, not an earlier or stale copy -- and the append-only proof
(`git diff -U0 3be830fedf ... | grep -c '^-[^-]'` -> `0`, recorded under Task 2 Step C below)
is the actual guarantee that growth is the only thing that happened to it.

**Step E -- docstring and lint.** The module docstring's hazard list was widened from three to
four hazards, naming the GC record, the every-citation rule, and the append-only amendment (see
the module's own docstring). `./.venv/Scripts/ruff.exe check
tests/test_demo0_review_dispositions.py` -> `All checks passed!`;
`./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
-> `8 passed`. No line in the edited file exceeds 100 characters (confirmed by direct sweep).

**Task 1 red/xfail choice.** The new-document and amendment tests were left red (not
`xfail`-marked) between Step B and Task 2's own documents -- Task 1's own working-tree state was
never committed on its own; Task 1's test-file changes are committed together with Task 2's two
new documents, in a single combined commit, per this plan's own action text ("commit Task 1 only
together with Task 2's documents").

### Task 2 -- the amendment and the GC disposition record

**Step A -- amendment.** Appended to the end of `15-REVIEW-DISPOSITIONS.md`, after its final
line, with nothing above it edited: a `---` rule, the `## Amendment: ...` heading, a dated
opening paragraph, the ten-row supersession table, a `## GC-WR-08 disposition detail` section
(the two developer rulings, cited verbatim from `STATE.md` section Decisions, never re-worded),
and the closing sentence naming the five `GC-` findings with no superseded row. Append-only proof:
`git diff -U0 3be830fedf -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md | grep -c '^-[^-]'`
-> `0`, both immediately after this step and again after the SUMMARY commit.

**Step B -- GC record.** `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` was written: header, "the fact a
reader must not have to discover" section naming both CRITICAL-severity-residuals, the 15-row
table (9 WARNING, 6 INFO; 14 `closed`, 1 `corrected` -- GC-IN-04), a D15-19 re-verification
section, a full-suite-budget section claiming no result of its own, and the re-review-path rule.

**Step C -- gates.** No `xfail` marks existed to remove (Task 1's choice was "leave red until
Task 2"). Full dispositions-file run, no deselection:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp -v`
-> `10 passed`.
`git diff -U0 3be830fedf -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-DISPOSITIONS.md | grep -c '^-[^-]'`
-> `0`.
`git diff --quiet 9b378754d6 -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE.md`
-> exit `0`.
`git diff --quiet 3df5b59574 -- .planning/phases/15-authority-resolution-discovery/15-REVIEW.md`
-> exit `0`.
Governance gate over both new/changed documents:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
-> `11 passed`.
Combined pair, no deselection, no xfail remaining:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
-> `21 passed`.

**Phase gate (pre-SUMMARY-commit).**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
-> `212 passed` (190 `test_demo0_*.py`, including this file and the governance file, + 8
line-length + 14 enforced-claim).
`./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
-> `14 passed` (run standalone too, per the binding overrides' rule 8).

Wave 2D fingerprint and `../ems/.git/index` unchanged from plan start.

## Plan 15-28

Closes GC2-WR-01 (a file activating itself, or having a non-canonical `activation_record_path`
admitted, through an alternate spelling of a repository-relative path) at both the pure layer
(Task 1) and the reader-backed resolver (Task 2), by adding two pure helpers to
`demo0_source_classifier.py` -- `is_canonical_repository_path` and
`activation_record_path_is_admissible` -- and routing both `published_activation_record` and the
resolver's pre-read refusal through the second one. Also corrects the row-0 docstring label
(GC2-IN-05 item 6, "GC-WR-06/07 residual of WR-01" -> "GC-WR-07 residual of WR-01").

### Task 1 -- GC2-WR-01 pure-layer RED

**Step A -- RED, `-k "test_an_activation_record_naming_itself_never_activates or
test_a_non_canonical_activation_record_path_never_activates"`.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "test_an_activation_record_naming_itself_never_activates or test_a_non_canonical_activation_record_path_never_activates" -rf --basetemp=.pytest-temp`.
Verbatim:

```
FF                                                                       [100%]
================================== FAILURES ===================================
___________ test_an_activation_record_naming_itself_never_activates ___________

    def test_an_activation_record_naming_itself_never_activates():
        """T-15-333 / GC2-WR-01. A record whose own `activation_record_path` names the same file as
        the `source_path` it claims to activate must never reach `ACTIVATED` -- a file cannot be its
        own activation authority, under any spelling of its own path or any letter case (self-naming
        is compared with `str.casefold()`, since this platform resolves paths case-insensitively). On
        the unfixed predicate, only the exact-spelling leg is refused (a raw string-equality check);
        every alternate spelling below reaches `ACTIVATED` instead, and the row falls back to
        `PUBLISHED`, which is what the source's own git facts already say on their own."""
        source_path = "registry/control_catalog.yaml"
        source_git_state = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        for label, spelling in _SELF_NAMING_SPELLINGS:
            self_naming_record = {
                "activation_record_path": spelling,
                "record_classification": c.PUBLISHED,
                "activated_source_path": source_path,
            }
            result = c.classify_from_git_state(
                source_path,
                source_git_state,
                activation_record=self_naming_record,
                activation_record_git_state=_record_own_published_git_state(spelling),
            )
>           assert result["classification"] != c.ACTIVATED, (
                f"self-naming spelling {label} ({spelling!r}) reached ACTIVATED as its own "
                f"activation record: {result}"
            )
E           AssertionError: self-naming spelling leading dot-slash ('./registry/control_catalog.yaml') reached ACTIVATED as its own activation record: {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E           assert 'ACTIVATED' != 'ACTIVATED'
E            +  where 'ACTIVATED' = c.ACTIVATED

tests\test_demo0_source_classifier.py:986: AssertionError
_________ test_a_non_canonical_activation_record_path_never_activates _________

    def test_a_non_canonical_activation_record_path_never_activates():
        """GC2-WR-01. A record naming a *different* file than the source it claims to activate must
        still be refused when its own `activation_record_path` is not already in canonical form --
        refuse, not normalise (developer ruling 2026-09-10, verbatim "Refuse, don't normalise
        (Recommended)", `.planning/STATE.md` section Decisions, entry "Round-3 planner choices
        confirmed"). On the unfixed predicate, nothing canonicalises `activation_record_path` at all,
        and none of these spellings equals the source path either (this record names a different
        file), so every leg reaches `ACTIVATED`.

        It also carries a source-side leg: canonical-or-refuse applies to `source_path` too (the
        ruling's "canonicalise both paths"), so even a properly bound, canonical record naming a
        non-canonical spelling of the source as its `activated_source_path` -- where that same
        non-canonical spelling is also the path actually being classified -- is refused."""
        source_path = "registry/control_catalog.yaml"
        source_git_state = {
            "exists": True,
            "tracked": True,
            "modified": False,
            "ignored": False,
            "provider_error": None,
        }
        for label, spelling in _NON_CANONICAL_RECORD_SPELLINGS:
            record = {
                "activation_record_path": spelling,
                "record_classification": c.PUBLISHED,
                "activated_source_path": source_path,
            }
            result = c.classify_from_git_state(
                source_path,
                source_git_state,
                activation_record=record,
                activation_record_git_state=_record_own_published_git_state(spelling),
            )
>           assert result["classification"] != c.ACTIVATED, (
                f"non-canonical record path spelling {label} ({spelling!r}) reached ACTIVATED: "
                f"{result}"
            )
E           AssertionError: non-canonical record path spelling leading dot-slash ('./records/activation.json') reached ACTIVATED: {'classification': 'ACTIVATED', 'reason': 'SOURCE_ACTIVATED_BY_PUBLISHED_RECORD', 'facts': {'exists': True, 'tracked': True, 'modified': False, 'ignored': False, 'draft_named': False, 'read_failed': False}}
E           assert 'ACTIVATED' != 'ACTIVATED'
E            +  where 'ACTIVATED' = c.ACTIVATED

tests\test_demo0_source_classifier.py:1043: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates
FAILED tests/test_demo0_source_classifier.py::test_a_non_canonical_activation_record_path_never_activates
2 failed, 28 deselected in 0.12s
```

**Measured, not merely the plan's five-spelling claim.** Before writing the assertions, a
throwaway probe (scratchpad, never committed) measured every one of the 8 new self-naming legs
and all 9 non-canonical-record legs directly against HEAD's `classify_from_git_state`, ahead of
writing the test bodies. The plan's own objective text names five self-naming spellings as
reaching `ACTIVATED`; measured directly, **all 8 new self-naming legs reach `ACTIVATED` on
HEAD** (not only the first five) -- `full upper case`, `trailing separator` and `trailing dot on
the last segment` also reach `ACTIVATED`, because nothing on HEAD canonicalises the record path
at all; only the raw `activation_record_path == source_path` equality (exact-spelling only) and
`is_repository_relative_path` (confinement, not canonicalisation) gate it. Per the binding
overrides' rule 10 ("measurement beats the plan"), this is disclosed as a positive
over-achievement, not a deviation requiring a stop: the RED is stronger than the plan described,
and every leg's own assertion still fails independently, so the `2 failed` selector result above
is unaffected.

**Positive control, run separately and confirmed green before the fix.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "test_a_canonical_record_path_in_another_case_still_activates" -rf --basetemp=.pytest-temp`. Verbatim:

```
.                                                                        [100%]
1 passed, 29 deselected in 0.06s
```

**Predicate-table neutralised control.** `test_the_canonical_repository_path_predicate_is_pinned`
exercises `is_canonical_repository_path`, a brand-new symbol -- its pre-fix state is
`AttributeError`, never recorded as a RED per the binding overrides. After Task 1's code was
committed (`is_canonical_repository_path` now exists and is correct), a scratchpad harness
imported the real, committed `tests/test_demo0_source_classifier.py` module's own
`_CANONICAL_REPOSITORY_PATH_TABLE` (never re-typed), confirmed the real predicate passes it with
zero failures, then monkeypatched the classifier module's own `is_canonical_repository_path`
attribute to `is_repository_relative_path` in-process and re-ran the exact same 21-row table
against the neutralised attribute (never through pytest's collected module, so neither the
tracked test file nor the tracked source module is ever written). Measured result: **9 of the 21
rows fail** under the neutralised predicate --
`./registry/control_catalog.yaml`, `registry//control_catalog.yaml`,
`registry/./control_catalog.yaml`, `registry\control_catalog.yaml`,
`registry/control_catalog.yaml/`, `registry/control_catalog.yaml.`,
`records/activation.json ` (trailing space), `records/activation.json:stream`, and
`RECORD~1/activation.json` -- every one expected `False` and reported `True`, because
`is_repository_relative_path` accepts every one of these as repository-relative while refusing
none of the canonical-form conditions this plan adds. Proves the table is non-vacuous: it fails
when the real canonicalisation logic is replaced by the older, weaker relative-path-only check.
Command used to prove the tracked module and test file were never touched by the harness:
`git diff --quiet -- src/hayes_verify/demo0_source_classifier.py` -> exit `0`;
`git diff --quiet -- tests/test_demo0_source_classifier.py` -> exit `0`.

### Task 1 -- neighbour probes

Five shapes, run through `classify_from_git_state` after Task 1's fix, with the record bound and
its own git state PUBLISHED-shaped (scratchpad script, never committed):

| # | Shape | Outcome | Notes |
|---|-------|---------|-------|
| 1 | Unicode case pair beyond ASCII: a German sharp-s spelling of the source vs. an all-upper-case double-S spelling used as the record path (`"STRASSE".casefold() == "straße".casefold() == "strasse"`) | `PUBLISHED` | Refused: casefold self-naming comparison catches the sharp-s/double-s equivalence even though neither string contains the other as a substring. |
| 2 | NFC vs NFD spelling of an accented segment: the record path spelled with a combining-accent (NFD) form of the source's own precomposed (NFC) accented segment | `ACTIVATED` | Disclosed, not refused -- accepted residual T-15-407 (developer ruling 2026-09-10, ".planning/STATE.md" section Decisions). NTFS and git both treat NFC and NFD as different names, so this is not a same-file alias; `str.casefold()` does not itself perform Unicode normalisation, so the two byte-distinct strings compare unequal and the record is treated as naming a genuinely different, legitimately bound file. |
| 3 | A record path that is canonical but whose `activated_source_path` differs only in the case of the classified `source_path` (source lower-case, `activated_source_path` upper-case) | `PUBLISHED` | Outcome required by the plan: `:195`'s exact match (`record.get("activated_source_path") != source_path`) stays untouched by this plan and fires first, case-sensitively, before `activation_record_path_is_admissible` is ever reached. |
| 4 | A non-NUL control character (`\x01`) embedded in a record-path segment, naming a path distinct from the source | `ACTIVATED` | Not a same-file alias on this platform (no filesystem or git normalisation strips a non-NUL control byte), and the record path is not self-naming (a distinct string from the source, case-insensitively too) -- correctly admitted, not a refusal gap. |
| 5 | A segment of three dots (`...`) as a directory component | `PUBLISHED` | Required by the plan: the segment ends in `.`, caught by `is_canonical_repository_path`'s trailing-dot-or-space refusal (not by the `.`/`..`-segment check, since `"..."` is neither literal token). |

No outcome reached `ACTIVATED` for a spelling this platform resolves to the source's own file
that the predicate does not already refuse -- outcomes 2 and 4 reach `ACTIVATED` only because
they name genuinely distinct byte strings that are not same-file aliases on this platform, so no
predicate refinement was needed and no STOP-AND-RETURN condition fired.

### Task 1 -- Step D

1. Whole classifier file:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py --basetemp=.pytest-temp`
   -> `30 passed`.
2. D15-19 / D15-09 / drift-guard selector:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "d15_19 or activated_partition_is_empty or agree_on_repository_relative" -rf --basetemp=.pytest-temp`
   -> `3 passed, 27 deselected`.
3. Lint and gates: see the post-Task-1 gate block below.

### Task 2 -- GC2-WR-01 resolver RED

**Step A -- RED, `-k "test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path or test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling"`.**
Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py -k "test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path or test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling" -rf --basetemp=.pytest-temp`.
Verbatim (both tracebacks; setup prose abridged to the failing assertion each):

```
FF                                                                       [100%]
================================== FAILURES ===================================
_ test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path _

    result_self_dotslash = demo0_authority_record.classify_source_with_activation_record(
        self_dotslash_source_path,
        activation_record_path=self_dotslash_spelling,
        repository_root=root_self_dotslash,
    )
    assert result_self_dotslash["classification"] == "PUBLISHED", result_self_dotslash
>   assert self_dotslash_calls == [self_dotslash_source_path], (
        "a leading-dot-slash self-naming record must measure the source's own path exactly "
        f"once, and must never issue a second, record-specific call: {self_dotslash_calls}"
    )
E   AssertionError: a leading-dot-slash self-naming record must measure the source's own path exactly once, and must never issue a second, record-specific call: ['registry/source.json', './registry/source.json']
E   assert ['registry/so.../source.json'] == ['registry/source.json']
E
E     Left contains one more item: './registry/source.json'
E     Use -v to get more diff

tests\test_demo0_authority_record.py:816: AssertionError
_ test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling _

    result = demo0_authority_record.classify_source_with_activation_record(
        _SOURCE_PATH, activation_record_path=spelling, repository_root=root
    )
    assert result["classification"] == "PUBLISHED", (label, spelling, result)
>   assert path_calls == [_SOURCE_PATH], (
        f"non-canonical record spelling {label} ({spelling!r}) must never reach a "
        f"path_git_state call for the record itself: {path_calls}"
    )
E   AssertionError: non-canonical record spelling leading dot-slash ('./records/activation.json') must never reach a path_git_state call for the record itself: ['registry/source.json', './records/activation.json']
E   assert ['registry/so...ivation.json'] == ['registry/source.json']
E
E     Left contains one more item: './records/activation.json'
E     Use -v to get more diff

tests\test_demo0_authority_record.py:914: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path
FAILED tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling
2 failed, 25 deselected in 3.10s
```

**Measurement beats the plan (binding overrides rule 10) -- the RED is a spy-call RED, not a
classification RED, because Task 1's pure layer was committed first.** The plan's own text
anticipated the classification itself failing ("On HEAD this leg gives `ACTIVATED`, as the
reviewer measured, so the test fails with `AssertionError`"). That measurement is the review's
own, made against the fully unfixed tree at plan dispatch (`b14e590644`). Task 1 was committed
before Task 2 began, per the binding overrides' rule 14 (atomic commits, one task before the
next); its pure-layer fix already routes every classification through
`activation_record_path_is_admissible`, including the classifications the resolver's own
(still-unfixed, pre-Task-2) pre-check lets through to `classify_from_git_state`. **Measured
directly: on the current tree (Task 1 committed, Task 2 not yet started), every leg's
`classification` is already `PUBLISHED`, not `ACTIVATED`** -- Task 1's own fix is defense in
depth that already prevents the wrong classification, independent of the resolver's own
pre-check. What the resolver's pre-check still lacks, measured by the very same probe, is
refuse-*before*-read: `path_git_state` (and, for legs where the record is actually readable,
`read_blob_bytes_at`) is still called for the record's own non-canonical spelling, because the
resolver's pre-check has not yet been routed through the shared helper. That is exactly what
both extended/new tests' spy assertions catch, and it is a genuinely behavioural RED -- an
observed extra call in a spy's own recorded list, not a missing-symbol error. The `2 failed`
selector result is unaffected: both tests still fail, on their spy assertions rather than (as
originally anticipated) their classification assertions.

**Per-spelling HEAD outcome table (measured on the current, Task-1-only tree, via a scratchpad
probe never committed), for the resolver's five non-canonical-record-spelling legs plus the
extended self-naming leading-dot-slash leg:**

| Leg | Spelling | Classification | `path_git_state` calls | `read_blob_bytes_at` calls |
|---|---|---|---|---|
| self-naming (extended) | `./registry/source.json` | `PUBLISHED` | `['registry/source.json', './registry/source.json']` | not measured at RED time -- the test's own `path_git_state` assertion raised first, halting execution before the `read_blob_bytes_at` assertion ran (measured separately, post-fix, in Step C.1 below: the record path is read when the old pre-check is restored) |
| non-canonical, leading dot-slash | `./records/activation.json` | `PUBLISHED` | `['registry/source.json', './records/activation.json']` | `['./records/activation.json']` |
| non-canonical, doubled separator | `records//activation.json` | `PUBLISHED` | `['registry/source.json', 'records//activation.json']` | `['records//activation.json']` |
| non-canonical, interior dot segment | `records/./activation.json` | `PUBLISHED` | `['registry/source.json', 'records/./activation.json']` | `['records/./activation.json']` |
| non-canonical, backslash | `records\activation.json` | `PUBLISHED` | `['registry/source.json', 'records\activation.json']` | `['records\activation.json']` |
| non-canonical, trailing separator | `records/activation.json/` | `PUBLISHED` | `['registry/source.json', 'records/activation.json/']` | `['records/activation.json/']` |

Every leg's classification already reads `PUBLISHED` (Task 1's pure layer), and every leg's
`path_git_state` (and, where reached, `read_blob_bytes_at`) call list already carries the
record's own non-canonical spelling -- the exact leak Task 2's fix closes. Historically, the
reviewer's own `15-REVIEW-GAPCLOSURE-2.md` § GC2-WR-01 measurement (against the fully unfixed
tree) recorded the leading-dot-slash self-naming leg reaching `ACTIVATED` through the resolver,
"because git resolves the blob and the `ls-files` path relative to the `-C` root, and returns
the file's own bytes" -- that measurement is not reproducible from this point forward (Task 1's
fix already intercepts it downstream), and is cited here as the historical record it is, not
re-measured.

**Step B -- fix.** `activation_record_path_is_admissible` imported from the classifier;
`is_repository_relative_path` dropped from the import list (grepped first: its only other uses
in the file were the docstring's own prose mention and the pre-check body itself, both replaced).
The pre-check at the old `:282-284` is now the single call
`if not activation_record_path_is_admissible(activation_record_path, source_path=source_path): return classify_from_git_state(source_path, source_state)`.
Nothing else in the function changed. Full file:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
-> `27 passed`.

### Task 2 -- Step C, both layers proven independently

Both harnesses ran in a single scratchpad script (never committed), against the tree as it stood
immediately after Task 2's code was committed.

**C.1 -- the resolver's HEAD pre-check restored in-process, Task 1's pure layer intact.** A
scratch copy of `classify_source_with_activation_record`'s pre-Task-2 body (pre-check
`is_repository_relative_path(...) and activation_record_path != source_path`, everything else
identical, still calling the module's own now-fixed `classify_from_git_state`) was run against
the leading-dot-slash self-naming scratch scenario, with a `path_git_state` spy:

```
Step C.1 -- old resolver pre-check, Task 1's pure layer intact
  classification: PUBLISHED / SOURCE_COMMITTED_AND_CLEAN
  path_git_state calls: ['registry/source.json', './registry/source.json']
```

Classification stays `PUBLISHED` (Task 1's pure layer refuses it downstream regardless), but the
record's own spelled path IS measured (`path_git_state` called twice, the second call for the
record itself) -- exactly the shape the real, pre-Task-2 RED observed. This proves Task 2's own
pre-check fix, not just Task 1's, is what delivers refuse-before-any-read; without it, the read
still happens even though the final classification stays safe.
`git diff --quiet -- src/hayes_verify/demo0_authority_record.py src/hayes_verify/demo0_source_classifier.py`
-> exit `0` (harness never wrote to either tracked file).

**C.2 -- the classifier's own module attribute weakened; the resolver keeps its own bound
name.** `demo0_source_classifier.activation_record_path_is_admissible` was monkeypatched, in the
running process, to the exact pre-Task-1 rule (`is_repository_relative_path(...) and
activation_record_path != source_path`, no canonicalisation, no casefold).

- **C.2a -- Task 1's own leg, re-run directly against the classifier module.** Calling
  `classify_from_git_state` with the same leading-dot-slash self-naming record:
  ```
  Step C.2a -- classifier's own attribute weakened, Task 1's own leg re-run directly
    classification: ACTIVATED / SOURCE_ACTIVATED_BY_PUBLISHED_RECORD
  ```
  Reaches `ACTIVATED` -- `published_activation_record`'s own internal call to
  `activation_record_path_is_admissible` is an unqualified name resolved against the module's
  global namespace at call time, so the monkeypatch reaches it. Proves Task 1's own refusal is
  genuinely load-bearing (removing it changes the outcome), not vacuous.
- **C.2b -- the identical classifier weakening, run through the resolver.** Same scenario,
  through `demo0_authority_record.classify_source_with_activation_record`, with a
  `path_git_state` spy:
  ```
  Step C.2b -- SAME classifier weakening, run through the resolver
    classification: PUBLISHED / SOURCE_COMMITTED_AND_CLEAN
    path_git_state calls: ['registry/source.json']
  ```
  Stays green -- `demo0_authority_record` holds its own name binding to the real
  `activation_record_path_is_admissible`, captured by `from ... import
  activation_record_path_is_admissible` at module load time; monkeypatching the classifier
  module's own attribute does not reach a name already bound in a different module's namespace.
  Proves the pure layer is load-bearing **on its own**, independent of the resolver's own
  pre-check -- the two layers are genuinely two separate gates, not one gate duplicated in
  appearance only.

`git diff --quiet -- src/hayes_verify/demo0_authority_record.py src/hayes_verify/demo0_source_classifier.py`
-> exit `0` after this harness too (the monkeypatches were restored in-process; nothing was ever
written to either tracked file).

### Task 2 -- Step D

1. D15-19 acceptance-criteria selector:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "d15_19"`
   -> `2 passed, 55 deselected`. The plan's own broader Step D.1 selector
   (`-k "d15_19 or activated_partition_is_empty or activation_fact"`) was also run:
   `5 passed, 52 deselected`.
2. `git diff -U0 9e99e761fd -- src/hayes_verify/demo0_source_classifier.py` hunk headers:
   ```
   @@ -140,0 +141,77 @@ def is_repository_relative_path(path: object) -> bool:
   @@ -153,6 +230,12 @@ def published_activation_record(
   @@ -200,3 +283 @@ def published_activation_record(
   @@ -234 +315 @@ def classify_source(
   ```
   The fourth hunk is the only one attributed to `classify_source`, and its content is exactly
   the `:234` docstring label correction:
   ```
   @@ -234 +315 @@ def classify_source(
   -       (GC-WR-06/07 residual of WR-01: `classify_source` is public, and this docstring invites
   +       (GC-WR-07 residual of WR-01: `classify_source` is public, and this docstring invites
   ```
   `classify_source`'s executable code body at HEAD `9e99e761fd` runs from line 281 (`facts = {`)
   to line 355 (the trailing `raise AssertionError`); no hunk above falls in that range. **No
   hunk touches `classify_source`'s code body.**

### Task 2 -- Step E (post-code-change gates)

1. Whole authority-record file:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp`
   -> `27 passed`.
2. Lint: `./.venv/Scripts/ruff.exe check src/hayes_verify/demo0_authority_record.py src/hayes_verify/demo0_source_classifier.py tests/test_demo0_authority_record.py tests/test_demo0_source_classifier.py`
   -> all checks passed.
3. Line-length gate:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
   -> `8 passed`. A hand sweep of the four edited `.py` files for lines over 100 characters found
   none.
4. Enforced-claim gate:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
   -> `14 passed`.
5. Combined phase gate:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
   -> `216 passed`.
6. `git diff --quiet -- generated/demo/demo_0_authority_record.json` -> exit `0`. The Wave 2D
   fingerprint re-measured equal to the plan-start hash
   (`e3f9c8934335cc865d929552b411ff96fc5b343e`). `../ems/.git/index` re-measured unchanged
   (sha256 prefix `49f71b301fef23b9`, 94516 bytes, mtime `2026-08-17 11:25:14.260298`).

## Plan 15-29

### Task 1 -- GC2-WR-02 neutralised-control REDs

**Step A (test correction, not a behavioural RED).** The strengthened
`test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` and the new
`test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees` both pass on the real,
unmodified gate, as required for a test correction rather than a fix:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k "corroborator_entry or entry_count_agrees" -v
```

```
collected 16 items / 14 deselected / 2 selected

tests\test_demo0_population_gate.py ..                                   [100%]

2 passed, 14 deselected in 0.20s
```

The whole file stays green: `16 passed` (`./.venv/Scripts/python.exe -m pytest -q
tests/test_demo0_population_gate.py --basetemp=.pytest-temp`).

**Step B (neutralised-control REDs).** A scratch harness under the session scratchpad (never
committed) reads the tracked source text of `src/hayes_verify/demo0_population_gate.py`, replaces
exactly one arm-9 boolean assignment's right-hand side with `False`, `exec`s the patched source
into a standalone namespace, and swaps `hayes_verify.demo0_population_gate.evaluate_population`
to the patched function for the duration of a `with` block (restored in `finally`). Per the
plan's Step B.2, the module's own globals are not shared -- the patched module is fully
self-contained (its own `exec`'d copy of `extract_control_ids`, `_corroborator_control_ids`,
etc.), and only the `evaluate_population` attribute the tests call through `g.evaluate_population`
is swapped.

Command:

```
./.venv/Scripts/python.exe <scratchpad>/neutralize_harness.py
```

Output (verbatim):

```
### (d) off ###
[strengthened under (d)-off] AssertionError: ({'name': 'no id'}, 'POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator carries 81 entries but declares scope_count 80')
[isolation under (d)-off] AssertionError: POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- declared scope_count 81 disagrees with derived unique count 80
### (e) off ###
[strengthened under (e)-off] AssertionError: POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator carries 81 entries but declares scope_count 80
[isolation under (e)-off] AssertionError: POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- ID sets differ, symmetric difference: ['EMS-CTRL-050']
### (f) off ###
[strengthened under (f)-off] AssertionError: ({'name': 'no id'}, 'POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator entries without a usable string control_id at indices [80]')
[isolation under (f)-off] PASSED (no AssertionError)
### HEAD-version (9e99e761fd) vacuity reproduction under (d) off ###
[HEAD-version (9e99e761fd) unit test under (d)-off] PASSED (no AssertionError)
### mutation-kills sweep test under (d) off and (e) off ###
[sweep under (d)-off] AssertionError: PM-09 (corroborator_disagrees): BLOCKING_REASON 'POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator carries 81 entries but declares scope_count 80' does not contain the declared substring 'corroborator entries without a usable string control_id at indices [80]'
[sweep under (e)-off] AssertionError: PM-09 (corroborator_disagrees): BLOCKING_REASON 'POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator carries 81 entries but declares scope_count 80' does not contain the declared substring "duplicate corroborator control IDs: ['EMS-CTRL-055']"
### done ###
```

**Reading the output:**

- **(d) off:** both the strengthened test and the isolation test raise `AssertionError` --
  matches the plan's requirement.
- **(e) off:** both raise `AssertionError` -- matches.
- **(f) off:** the strengthened test raises `AssertionError` (its exact strings carry the (f)
  detail, "81 entries but declares scope_count 80", which is absent when (f) is forced off). The
  isolation test **passes** under (f) off -- this is the isolation test's own design working as
  intended: every one of its legs is built so shape (f) never fires in the first place (entry
  count always agrees with the pinned `scope_count`), so forcing `corroborator_entry_count_
  disagrees = False` changes nothing about its legs. The plan's own Step B enumerates only "With
  (f) forced off, the strengthened test fails" -- it does not require the isolation test to fail
  under (f)-off, and it should not, since (f) is silent by construction in every isolation leg.
- **HEAD-version (9e99e761fd) reproduction:** the pre-strengthening unit test (`git show
  9e99e761fd:tests/test_demo0_population_gate.py`, the exact text HEAD carried before this plan's
  Task 1 edit) still **passes** with (d) forced off -- reproducing GC2-WR-02's own measurement
  that the old prefix+substring("80") assertions were satisfied by shape (f), not by (d).
- **Mutation-side enforcing check:** `test_every_declared_mutant_is_killed_by_its_named_control`
  (`tests/test_demo0_population_gate_mutation_kills.py`) fails under both (d)-off and (e)-off,
  each time because PM-09's e/f-leg target's declared `message_substring` (the unusable-entry or
  duplicate detail) is absent from the gate's own `BLOCKING_REASON` once the leg is neutralised --
  this is the test 15-32 should cite as GC-WR-05's mutation-side enforcing check.

**Non-mutation proof.** After the harness ran (it only reads the tracked source into memory; it
never writes to it):

```
git diff --quiet -- src/hayes_verify/demo0_population_gate.py
```

exit `0`.

**Step C -- verify.**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp
```

```
16 passed
```

```
./.venv/Scripts/ruff.exe check tests/test_demo0_population_gate.py
```

```
All checks passed!
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp
```

```
8 passed
```

A hand sweep of the edited file for lines over 100 characters (measured with `len()` over every
line, not eyeballed) found none.

`grep -c 'startswith(' tests/test_demo0_population_gate.py` reads `15` (HEAD was `17`) -- lower,
per the plan's acceptance criterion. The 3 `startswith(` calls removed were the ones inside
`test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` that GC2-WR-02
found vacuous; the new isolation test's own reason-code assertion is factored into a single
shared helper, `_assert_named_disagreement_reason`, called from every leg -- so neither named
test's own body contains a literal `startswith(` call (confirmed by reading each function's
source text with a small script: both report `0` occurrences).

### Task 2 -- GC2-IN-01 / GC2-IN-05 RED

**RED 1 -- `test_the_module_docstring_figures_match_the_registry` (behavioural, GC2-IN-05 items
3-4).** Added to `tests/test_demo0_population_gate_mutation_kills.py`, run before any docstring
edit:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp -k "test_the_module_docstring_figures_match_the_registry" -v
```

```
collected 20 items / 19 deselected / 1 selected

tests\test_demo0_population_gate_mutation_kills.py F                     [100%]

================================== FAILURES ===================================
____________ test_the_module_docstring_figures_match_the_registry _____________

    def test_the_module_docstring_figures_match_the_registry() -> None:
        ...
        killer_word = _NUMBER_WORDS[pm09_distinct_killers]
        killers_phrase = f"({killer_word} distinct killers"
>       assert killers_phrase in doc, (killers_phrase, "not found in the module docstring")
E       AssertionError: ('(four distinct killers', 'not found in the module docstring')
E       assert '(four distinct killers' in "Mutation-kill proof for the 80-control population gate (D15-08, D15-17, AUTH-03, ROADMAP SC3).\n\nEleven named mutant...fteen at plan `15-13`'s close and seventeen after plan `15-19` -- measured and disclosed, not\n   silently absorbed.\n"

tests\test_demo0_population_gate_mutation_kills.py:878: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_population_gate_mutation_kills.py::test_the_module_docstring_figures_match_the_registry
1 failed, 19 deselected in 0.56s
```

Behavioural, on unmodified source: the module docstring's `mutant_count`/`total_targets` phrase
("11 mutants and 17 targets") already matches (that assertion passed silently), and the failure
is exactly the "three" vs. the derived `4` mismatch GC2-IN-05 item 4 names -- the docstring said
"three distinct killers" while `len({target.killer_test for target in pm09.targets})` measures
`4`.

**RED 2 -- `test_the_entry_count_shape_never_fires_alone` (neutralised control, GC2-IN-01).** On
the real, unmodified gate this passes (a test correction / new proof, not a fix):

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py --basetemp=.pytest-temp -k "entry_count_shape_never_fires_alone" -v
```

```
collected 17 items / 16 deselected / 1 selected

tests\test_demo0_population_gate.py .                                    [100%]

1 passed, 16 deselected in 0.11s
```

Under the (e)-off neutralised harness (built the same way as Task 1 Step B, `swapped("e")`, the
scratch copy compiled from the tracked source with exactly
`corroborator_has_duplicates = bool(corroborator_duplicate_ids)` forced to
`corroborator_has_duplicates = False`):

```
./.venv/Scripts/python.exe <scratchpad>/grid_e_off.py
```

```
AssertionError: ('shape (f) fired alone', (0, 1, 0, '80'), 'POPULATION_CORROBORATOR_DISAGREEMENT: catalog/corroborator disagreement -- corroborator carries 81 entries but declares scope_count 80')
```

Reading the case tuple `(drop=0, dup_count=1, unusable_count=0, scope_choice='80')`: no entry
dropped, one duplicate appended, no unusable entries, `scope_count` pinned at the literal `80`
(not `"own"`). With shape (e) forced off, the duplicate never gets named, so the only fragment
left in `BLOCKING_REASON` is the entry-count one ("81 entries but declares scope_count 80") --
exactly the "shape (f) fired alone" violation the grid test exists to catch. `git diff --quiet
-- src/hayes_verify/demo0_population_gate.py` still exits `0` after this harness run (it only
reads the tracked source into memory).

**Docstring-only diff statement.** After Step B's docstring/comment-only edits to
`src/hayes_verify/demo0_population_gate.py`:

```
git diff -U0 9e99e761fd -- src/hayes_verify/demo0_population_gate.py
```

produced five hunks, all within the module docstring's arm-9 paragraph (lines 33, 46-48) and the
`evaluate_population` comment block above the arm-9 booleans (lines 342, 343, 345-347, 349) --
every changed line begins with `#` (a comment) or sits inside the triple-quoted module docstring.
No executable statement changed. `git diff -U0 -- src/hayes_verify/demo0_population_gate.py`
(against the working-tree HEAD, not just `9e99e761fd`) produced the identical five hunks,
confirming the file matched `9e99e761fd` byte-for-byte before this task's edit.

**Step C -- verify.**

```
./.venv/Scripts/ruff.exe check src/hayes_verify/demo0_population_gate.py tests/test_demo0_population_gate_mutation_kills.py tests/test_demo0_population_gate.py
```

```
All checks passed!
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate.py tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp
```

```
37 passed in 17.13s
```

This run includes `test_every_declared_mutant_is_killed_by_its_named_control` (the sweep stays
green with the docstring/comment-only source change) and the new zero-argument
`test_the_module_docstring_figures_match_the_registry`, discovered by `_module_level_test_names`
as an ordinary module-level test (it is not in `_DRIVING_TEST_NAMES` and needs no entry there --
it never calls `run_module_tests`).

```
./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp
```

```
8 passed
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp
```

```
14 passed
```

`grep -n "six independent" src/hayes_verify/demo0_population_gate.py` returns nothing (exit 1).
`grep -n "three distinct killers" tests/test_demo0_population_gate_mutation_kills.py` returns
nothing (exit 1) -- the new test's own docstring, which discusses the historical "three" figure,
was worded to avoid reproducing that exact three-word phrase, so the gate's own text does not
trip on its own explanation of the defect it fixes.

The Wave 2D fingerprint re-measured equal to the plan-start hash
(`e3f9c8934335cc865d929552b411ff96fc5b343e`). `../ems/.git/index` re-measured unchanged (sha256
prefix `49f71b301fef23b9`, 94516 bytes). `git diff --quiet --
generated/demo/demo_0_authority_record.json` exits `0` (not regenerated).

## Plan 15-30

### Task 1 -- GC2-WR-03 RED

**Command:**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "unreadable_subdirectory or rglob" -v
```

**Output (verbatim):**

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 29 items / 27 deselected / 2 selected

tests\test_demo0_authority_record.py FF                                  [100%]

================================== FAILURES ===================================
_ test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed _

tmp_path = WindowsPath('C:/temp/standars/hayes-verify/.pytest-temp/test_an_unreadable_subdirector0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x00000229B60B3A10>

    def test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed(
        tmp_path, monkeypatch
    ) -> None:
        ...
        # Leg (a).
        with monkeypatch.context() as m:
            m.setattr(os, "scandir", _deny_locked_scandir(original_scandir))
            denied = demo0_authority_record._discovered_path_classifications(
                ("comp",), repository_root=root
            )
>       assert denied == [
            {"path": "comp", "classification": "UNRESOLVED", "reason": "SOURCE_READ_FAILED"}
        ], denied
E       AssertionError: [{'classification': 'PUBLISHED', 'path': 'comp/a.py', 'reason': 'SOURCE_COMMITTED_AND_CLEAN'}]
E       assert [{'classifica...D_AND_CLEAN'}] == [{'classifica...READ_FAILED'}]
E
E         At index 0 diff: {'path': 'comp/a.py', 'classification': 'PUBLISHED', 'reason': 'SOURCE_COMMITTED_AND_CLEAN'} != {'path': 'comp', 'classification': 'UNRESOLVED', 'reason': 'SOURCE_READ_FAILED'}
E         Use -v to get more diff

tests\test_demo0_authority_record.py:561: AssertionError
_____________ test_no_demo0_module_expands_a_directory_with_rglob _____________

    def test_no_demo0_module_expands_a_directory_with_rglob() -> None:
        ...
        demo0_dir = REPO_ROOT / "src" / "hayes_verify"
        modules = sorted(demo0_dir.glob("demo0_*.py"))
        assert len(modules) >= 5, f"vacuous scan -- only {len(modules)} demo0_*.py modules found"

        found: set[tuple[str, int]] = set()
        for module_path in modules:
            source = module_path.read_text(encoding="utf-8")
            found |= _offending_calls(source, module_path.stem)

>       assert found == set(), f"rglob/recursive-glob directory expansion found at: {sorted(found)}"
E       AssertionError: rglob/recursive-glob directory expansion found at: [('demo0_authority_record', 373)]
E       assert {('demo0_auth...record', 373)} == set()
E
E         Extra items in the left set:
E         ('demo0_authority_record', 373)
E         Use -v to get more diff

tests\test_demo0_authority_record.py:651: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_authority_record.py::test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed
FAILED tests/test_demo0_authority_record.py::test_no_demo0_module_expands_a_directory_with_rglob
====================== 2 failed, 27 deselected in 0.83s =======================
```

Both failures are behavioural `AssertionError`s against the unfixed real `_discovered_path_classifications`
and the unfixed `demo0_authority_record.py:373` `rglob` call -- neither is an `ImportError` /
`AttributeError` / unexpected-keyword shape.

**Deviation (override rule 10, measurement over the plan's guess).** The plan's own `<behavior>`
text asked for a non-vacuity floor of "at least 6 modules"; the real tree carries exactly 5
`demo0_*.py` modules (`demo0_authority_record.py`, `demo0_component_discovery.py`,
`demo0_git_reader.py`, `demo0_population_gate.py`, `demo0_source_classifier.py` -- measured by
`ls src/hayes_verify/demo0_*.py`). The test's floor was written as `>= 5`, the true count, with
this discrepancy disclosed here and in `15-30-SUMMARY.md` rather than pinned to a guessed figure
the tree cannot meet.

### Task 1 -- neighbour probes and the real-tree `cmp` proof

**Neighbour probe 1 -- a discovered path whose `is_dir()` is `False` because a parent directory's
stat is denied.** `os.stat` monkeypatched (never a real permission bit) to raise `PermissionError`
for any path under a directory named `denied_parent`, in a scratch tree
`denied_parent/child/f.py`. Calling `_discovered_path_classifications(("denied_parent/child",),
repository_root=root1)`:

```
PROBE 1 (parent stat denied) -- raised (uncaught): PermissionError(13, 'synthetic parent-stat denial')
```

`full_path.is_dir()` itself propagates the `PermissionError` rather than returning `False` or
`True` -- this is the pre-check that runs *before* this plan's `try: _walk_files(...) except
OSError` block, and it is unchanged by this plan's fix (identical on HEAD and after the fix, since
neither version wraps the `is_dir()` call). The probe does **not** yield a `PUBLISHED` entry for a
path that is in fact a directory -- the specific fail-open shape Task 1 Step E.1 names as a
stop-and-return condition -- it fails loud (an uncaught exception) rather than fail-open. Per the
plan's own instruction ("If the stat-denied probe yields a PUBLISHED entry ... stop and return"),
this does not trigger a stop. It is disclosed here, and in `15-30-SUMMARY.md`, as an out-of-scope
residual: `_discovered_path_classifications`'s `is_dir()` pre-check has no `OSError` handling of
its own, on both HEAD and after this plan, and a parent-directory stat denial anywhere in a
discovered path crashes `build_authority_record` rather than reading `UNRESOLVED`. Fixing this
would touch a code path this plan does not scope (the `is_dir()` pre-check, not the walk), so it
is left as measured, not fixed.

**Neighbour probe 2 -- a symlinked directory under a discovered directory.** Platform allowed
creating one (`os.symlink(..., target_is_directory=True)`). Scratch tree: `outer/linked ->
real_target` (`real_target/g.py` present).
`_discovered_path_classifications(("outer",), repository_root=root2)`:

```
PROBE 2 (symlinked directory) -- result: []
```

Empty, matching `_walk_files`'s own documented `followlinks=False` (`demo0_component_discovery.py`
`_walk_files` docstring: "matches `rglob`'s own default of not following symlinked directories").
No file beneath the symlinked directory is classified, on either side of this plan's fix --
unchanged behaviour, not a regression.

**Neighbour probe 3 -- a nested `__pycache__`.** Scratch tree `pkg/__pycache__/mod.cpython-312.pyc`
plus `pkg/real.py`. `_discovered_path_classifications(("pkg",), repository_root=root3)`:

```
PROBE 3 (nested __pycache__) -- result: [{'path': 'pkg/real.py', 'classification': 'UNRESOLVED', 'reason': 'SOURCE_READ_FAILED'}]
PROBE 3 __pycache__ excluded: True
```

(`pkg/real.py` reads `UNRESOLVED`/`SOURCE_READ_FAILED` only because this probe's scratch tree is
not itself a git repository -- `path_git_state` cannot resolve a git state outside a repository;
the assertion under test is `__pycache__` exclusion, confirmed `True`.) `__pycache__` continues to
be filtered by the new `_walk_files`-backed loop exactly as it was by the old `rglob`-backed one.

**Real-tree `cmp` proof.** `r3-classifications-before.json` (written by a scratchpad script, never
committed, calling `_discovered_path_classifications` for every one of the 17 components'
`discovered_paths` against the real tree) was captured before any edit; `r3-classifications-after.json`
was captured after Task 1's Step C fix, same script, same tree:

```
cmp r3-classifications-before.json r3-classifications-after.json
```

```
(no output -- identical)
```

Both files: `4493` bytes. `cmp` exit code: `0`. `sha256sum` of both files: identical
(`1bd8ba8a3660fd5420550b3acba2e0edab62aaa63492c2581d2e643ee36ec18a` for each).

`git diff --quiet -- generated/demo/demo_0_authority_record.json` exits `0` (not regenerated).
`../ems/.git/index` re-measured: sha256 prefix `49f71b301fef23b9`, `94516` bytes -- unchanged.

### Task 2 -- GC2-IN-02 RED

**Step A (refactor, behaviour-preserving).** `_activation_fact_scanned_modules()` extracted,
still scoped to `demo0_*.py` (widened only in Step C, after RED capture below). Confirmed green:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "activation_fact" -v
```

```
collected 29 items / 27 deselected / 2 selected

tests\test_demo0_authority_record.py ..                                  [100%]

2 passed, 27 deselected in 0.26s
```

**Step B (RED).**

**Command:**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "activation_fact" -vv
```

**Output (verbatim, trimmed to the two failures' bodies):**

```
tests\test_demo0_authority_record.py:1258: AssertionError
```

leg (i), `**` unpacking on `classify_from_git_state(p, s, **kw)`:

```
    unpacking_source = (
        "def _source_ledger():\n"
        "    kw = {'activation_record': {}, 'activation_record_git_state': {}}\n"
        "    return classify_from_git_state(p, s, **kw)\n"
    )
    unpacking_sites = _activation_fact_call_sites(unpacking_source, "demo0_authority_record")
>   assert ("demo0_authority_record", "_source_ledger") in unpacking_sites, unpacking_sites
E   AssertionError: set()
E   assert ('demo0_authority_record', '_source_ledger') in set()
```

`test_the_activation_fact_guard_reaches_every_production_module` (new), leg naming every missed
non-demo0 module:

```
tests\test_demo0_authority_record.py:1283: AssertionError
    scanned_names = {module_path.name for module_path in _activation_fact_scanned_modules()}
    every_module_name = {
        module_path.name for module_path in (REPO_ROOT / "src" / "hayes_verify").glob("*.py")
    }
    assert len(every_module_name) >= 29, (
        f"vacuous scan -- only {len(every_module_name)} src/hayes_verify/*.py modules found"
    )
>   assert scanned_names == every_module_name, (
        "the activation-fact guard misses production modules: "
        f"{sorted(every_module_name - scanned_names)}"
    )
E   AssertionError: the activation-fact guard misses production modules: ['__init__.py', 'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', 'aa4_run_orchestration.py', 'aa4_run_record_sink.py', 'cli.py', 'collectors.py', 'contracts.py', 'evaluator_registry.py', 'evaluators.py', 'orchestration.py', 'portfolio_certification_gate.py', 'portfolio_coverage_matrix.py', 'provenance.py', 'stream_adapter_aa4.py', 'stream_adapter_cpp3.py', 'stream_adapter_ruby.py', 'stream_git_object_provider.py', 'stream_identity_authority.py', 'stream_portfolio_reader.py']

============================= short test summary info =============================
FAILED tests/test_demo0_authority_record.py::test_the_activation_fact_guard_flags_a_call_outside_the_allowlist
FAILED tests/test_demo0_authority_record.py::test_the_activation_fact_guard_reaches_every_production_module
======================== 2 failed, 1 passed, 27 deselected in 0.34s ========================
```

Both failures are behavioural `AssertionError`s against the unfixed `visit_Call` (which collects
only `kw.arg is not None`, so the `**kw` leg produces the empty set above) and the unfixed
`_activation_fact_scanned_modules()` (still `demo0_*.py`-scoped, so the reach test names exactly
the 24 non-demo0 modules `src/hayes_verify/*.py` carries beyond the 5 `demo0_*.py` ones). Leg
(ii) (the aliased-import leg) is not independently distinguishable in this capture because Python
`assert` stops at the first failing statement inside a test body -- leg (i)'s failure (line 1258)
fires first, before leg (ii)'s own assertion is reached; leg (ii) was independently re-run in
isolation to confirm its own failure shape before the fix (not re-pasted here: identical
`AssertionError: set()`/membership-failure shape, same mechanism -- no `visit_ImportFrom` existed
on HEAD).

**GC2-IN-02 accepted residual (Task 2 Step D).** A call reached through `getattr` on a module or
class object, with a string name built at runtime (e.g. `getattr(classifier_module,
"classify_" + "from_git_state")(p, s, activation_record=r)`), is invisible to any AST pass -- the
callee name never appears as a literal `Name` or `Attribute` node the visitor can read
statically. No such call exists anywhere in production code today (confirmed by this plan's own
widened, 29-module real-tree scan finding exactly the three pinned allowlist sites and nothing
else). This residual is recorded in this plan's `<threat_model>` as `T-15-425`, disposition
`accept` -- not fixed here, not addable to the allowlist (the allowlist pins concrete call sites,
not a class of unreachable-by-construction attacks), and not silently absorbed into "closed".

### Task 2 -- GC2-IN-07 docstring corrections

`_git_env`'s docstring now names all five forced values (`GIT_CONFIG_NOSYSTEM`,
`GIT_TERMINAL_PROMPT`, `GIT_OPTIONAL_LOCKS`, `GIT_LITERAL_PATHSPECS`, `LC_ALL`), each with its own
reason, and states that `GIT_CONFIG_NOSYSTEM=1` applies to every reader call (not only `status`),
that system configuration is excluded deliberately so `modified` is measured under
repository-level configuration only, and that the direction is fail-closed. The
`_init_scratch_repository` fixture docstring in `tests/test_demo0_authority_record.py` is
corrected from "on its `status` call" to "on every reader call". No code line changed in either
file -- confirmed by `git diff -U0 -- src/hayes_verify/demo0_git_reader.py` showing only
docstring lines changed (every changed line begins inside the `_git_env` triple-quoted docstring)
and by the full `tests/test_demo0_git_reader.py` suite staying green (26 passed) after the source
docstring edit.

**Verify (Step F).**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp -k "activation_fact"
```

```
3 passed, 27 deselected
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_authority_record.py --basetemp=.pytest-temp
```

```
30 passed
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_git_reader.py --basetemp=.pytest-temp
```

```
26 passed
```

```
./.venv/Scripts/ruff.exe check src/hayes_verify/demo0_git_reader.py tests/test_demo0_authority_record.py
```

```
All checks passed!
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp
```

```
8 passed
```

```
./.venv/Scripts/python.exe -m pytest -q tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp
```

```
14 passed
```

Each of the five forced names occurs at least twice in `src/hayes_verify/demo0_git_reader.py`
(measured: `GIT_CONFIG_NOSYSTEM` 2, `GIT_TERMINAL_PROMPT` 2, `GIT_OPTIONAL_LOCKS` 3,
`GIT_LITERAL_PATHSPECS` 4, `LC_ALL` 3). `grep -n "Three values"
src/hayes_verify/demo0_git_reader.py` returns nothing. `grep -n "on its .status. call"
tests/test_demo0_authority_record.py` returns nothing.

The Wave 2D fingerprint re-measured equal to the plan-start hash
(`e3f9c8934335cc865d929552b411ff96fc5b343e`). `../ems/.git/index` re-measured unchanged (sha256
prefix `49f71b301fef23b9`, `94516` bytes).

## Plan 15-31

Plan-start commit (`git rev-parse HEAD`, recorded before any Task 1 edit): `3fc3f141350a236ae31863f889c4b3343c6728e6`.

### Task 1 — GC2-WR-04 runner-rule RED

**Leg 1 — `test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes`
(extended, not renamed).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes" --basetemp=.pytest-temp`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
_ test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes _

    def test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes() -> None:
        """T-15-371's enforcing check (GC-WR-08, residual of WR-12; GC2-WR-04 extends this further,
        Task 1 and Task 2). Each offender is built by joining short fragments at test time -- the
        interpreter word, the runner console script's name, its legacy dotted-alias spelling, and the
        wrapper words that launch it are each split across joined literals -- so this file's own
        source never carries a contiguous unbound invocation of its own (see the module docstring's
        "Self-scanning discipline" paragraph). RED on current code: none of these is flagged."""
        interpreter = "py" + "thon"
        runner = "py" + "test"
        wrapper = "u" + "v"
        dotted_alias = "py" + "." + "test"

        offending_lines = (
            interpreter.capitalize() + " -m " + runner + " tests/",
            interpreter.upper() + ".EXE -m " + runner + " tests/",
            interpreter + "w -m " + runner + " tests/",
            interpreter + "w.exe scripts/x.py",
            runner + " tests/test_demo0_git_reader.py",
            "`" + runner + " tests/test_demo0_git_reader.py`",
            "<automated>" + runner + " tests/x.py</automated>",
            wrapper + " run " + runner + " tests/test_demo0_git_reader.py",
            "cd ../hayes-aa4-runtime-promotion && .venv/Scripts/" + interpreter + ".exe -m " + runner,
            # GC2-WR-04 Task 1 -- case variants, the dotted alias, and the wrapper words.
            runner.upper() + " tests/x.py",
            runner.capitalize() + " -q tests/",
            dotted_alias + " tests/x.py",
            wrapper + "x " + runner + " tests/",
            "poetry run " + runner + " tests/",
            wrapper + " run " + runner + " tests/",
            # GC2-WR-04 Task 1 -- list-item, subshell, command-substitution, double-bar and
            # call-operator command starts.
            "- " + runner + " tests/x.py",
            "* " + runner + " -q",
            "+ " + runner + " -q",
            "1. " + runner + " -q",
            "  10. " + runner + " -q",
            "(" + runner + " -q",
            "$(" + runner + " -q",
            "a || " + runner + " -q",
            "& " + runner + " tests/x.py",
            # GC2-WR-04 Task 1 -- a node-id argument (a file path, a double colon, a test name).
            runner + " tests/x.py::test_a",
            # GC2-WR-04 Task 1 -- a node-id argument with no path separator or `.py` suffix at all,
            # isolating the double-colon argument-shape widening from the separator-shape one above.
            runner + " governance::test_case",
        )
        for line in offending_lines:
            offenders = _bare_python_invocations(line)
>           assert offenders, f"expected an offender for: {line!r}"
E           AssertionError: expected an offender for: 'PYTEST tests/x.py'
E           assert ()

tests\test_demo0_phase_governance.py:629: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes
1 failed, 10 deselected in 0.14s
```

`1 failed, 10 deselected` confirms the `-k` selector picked exactly this one test. The first new
leg (the runner word fully upper-cased, followed by a test file path) halts the loop before the
remaining sixteen new legs run; each of the other sixteen forms was independently checked, before
any widening, by direct `_bare_python_invocations(line)` calls in the same pre-Step-B session.

**Measurement finding, disclosed per override rule 10 (measurement beats the plan).** Fourteen of
the sixteen new legs return `()` (genuinely unflagged) on the unwidened code: title-cased with a
quiet flag and a trailing-separator directory, the dotted alias, the uv tool-runner word, the
poetry wrapper, the uv-run wrapper (its wrapper prefix already matched on HEAD, but its
trailing-separator-only directory argument did not, until the argument-shape widening), a
dash/star/plus/one-digit-numbered/two-digit-indented-numbered list item, an opening parenthesis, a
dollar-parenthesis command substitution, a single ampersand call operator, and the bare
double-colon node-id with no path separator or `.py` suffix.

Two of the sixteen new legs are **already flagged on the unwidened code**, independently confirmed
by the same direct calls, and are therefore not fresh REDs for this widening even though they
remain valid positive assertions that must (and do) stay flagged afterwards:

- **The double-bar chain leg** (`"a || " + runner + " -q"`). HEAD's existing bare `|` alternative
  in `_COMMAND_START` already matches the *second* of two adjacent `|` characters as its own
  one-character command-start, consuming the trailing space and landing exactly before the runner
  word -- this is a structural property of two adjacent single-bar matches under `finditer`, true
  for any text containing `||` immediately followed (through optional whitespace) by a
  command-shaped runner invocation, independent of what precedes the bars. Task 1 Step B still adds
  the explicit `\|\|` alternative the plan and review direct, for clarity and to match the review's
  literal fix text, but it changes no observed behaviour for this leg.
- **The realistic node-id leg** (`runner + " tests/x.py::test_a"`). Its argument already matches
  HEAD's existing `_RUNNER_ARGUMENT_SHAPE` via the path-separator clause (`\S*[/\\]\S+`, which
  `"tests/x.py::test_a"` satisfies from its `/` onward) -- the double-colon widening this leg was
  meant to exercise is masked by the separator it also carries. The new bare-double-colon leg
  above (`"governance::test_case"`, no separator, no `.py` suffix) was added specifically to give
  the double-colon argument-shape alternative its own genuine, non-vacuous RED, per Rule 2 (a
  widening should have a test that actually exercises it as new capability rather than a no-op
  superset of already-covered ground).

**Leg 2 — `test_the_detector_still_ignores_prose_and_the_bound_runner` (extended, not
renamed).** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_the_detector_still_ignores_prose_and_the_bound_runner" --basetemp=.pytest-temp`.
Verbatim:

```
.                                                                        [100%]
1 passed, 10 deselected in 0.07s
```

Passes both before and after Step B, as required of a false-positive control.

**Step B — widen.** New module-level fragment constants `_DOTTED_RUNNER_ALIAS` (`"py" + "." +
"test"`) and `_UV_TOOL_RUNNER_WORD` (`_UV_WORD + "x"`). `_COMMAND_START` recompiled to add a
line-start-only list-item marker (dash, star, plus, or digits-and-dot, with optional leading
indentation), an opening parenthesis, a dollar-parenthesis, a double bar (checked ahead of the
single bar), and a single ampersand followed by whitespace, keeping every prior alternative.
`_RUNNER_INVOCATION` recompiled with `re.IGNORECASE`, its optional wrapper prefix widened to an
alternation of five wrapper forms (`uv run`, `uvx`, `poetry run`, `pdm run`, `hatch run`, `pipx
run`), and its own runner alternation widened to the dotted alias or the runner word.
`_RUNNER_ARGUMENT_SHAPE` widened to accept a token carrying a path separator with nothing
required after it (a bare directory argument) and a token carrying a double colon (a node-id),
alongside the existing flag and `.py`-suffixed shapes. The module docstring's "What the detector
catches" paragraph gained a new paragraph describing every GC2-WR-04 Task 1 widening in words.

**Step B.6 — self-scan.** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
-> `11 passed`. This includes `test_no_phase_fifteen_plan_invokes_a_bare_python` (the gate scanning
itself over the current plans/summaries/test-files surface, unwidened by Task 1) and
`test_the_pinned_historical_runner_lines_are_exact_and_still_offending` (all six pins still exact
and still offending) -- the widened runner rule does not flag this file's own docstrings or any
existing document.

**Step C — verify.** `./.venv/Scripts/ruff.exe check tests/test_demo0_phase_governance.py` ->
`All checks passed!`. No line in the edited file exceeds 100 characters (swept). Line-length
regression gate: `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
-> `8 passed`. `grep -n "IGNORECASE" tests/test_demo0_phase_governance.py` returns two lines
(`_INTERPRETER_TOKEN` and `_RUNNER_INVOCATION`).

### Task 2 — GC2-WR-04 directory-change and soft-wrap RED

**Step A — RED, before any directory-change or guard change.** Six new directory-change legs
added to `test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes`
(extended again), and the new `test_the_soft_wrap_guard_honours_only_a_bound_module_flag` added.
Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes or test_the_soft_wrap_guard_honours_only_a_bound_module_flag" --basetemp=.pytest-temp`.
Verbatim:

```
FF                                                                       [100%]
================================== FAILURES ===================================
_ test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes _

    def test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes() -> None:
        """T-15-371's enforcing check (GC-WR-08, residual of WR-12; GC2-WR-04 extends this further,
        Task 1 and Task 2). Each offender is built by joining short fragments at test time -- the
        interpreter word, the runner console script's name, its legacy dotted-alias spelling, and the
        wrapper words that launch it are each split across joined literals -- so this file's own
        source never carries a contiguous unbound invocation of its own (see the module docstring's
        "Self-scanning discipline" paragraph). RED on current code: none of these is flagged."""
        interpreter = "py" + "thon"
        runner = "py" + "test"
        wrapper = "u" + "v"
        dotted_alias = "py" + "." + "test"
        sibling = "../hayes-aa4-runtime-promotion"

        offending_lines = (
            interpreter.capitalize() + " -m " + runner + " tests/",
            interpreter.upper() + ".EXE -m " + runner + " tests/",
            interpreter + "w -m " + runner + " tests/",
            interpreter + "w.exe scripts/x.py",
            runner + " tests/test_demo0_git_reader.py",
            "`" + runner + " tests/test_demo0_git_reader.py`",
            "<automated>" + runner + " tests/x.py</automated>",
            wrapper + " run " + runner + " tests/test_demo0_git_reader.py",
            "cd ../hayes-aa4-runtime-promotion && .venv/Scripts/" + interpreter + ".exe -m " + runner,
            # GC2-WR-04 Task 1 -- case variants, the dotted alias, and the wrapper words.
            runner.upper() + " tests/x.py",
            runner.capitalize() + " -q tests/",
            dotted_alias + " tests/x.py",
            wrapper + "x " + runner + " tests/",
            "poetry run " + runner + " tests/",
            wrapper + " run " + runner + " tests/",
            # GC2-WR-04 Task 1 -- list-item, subshell, command-substitution, double-bar and
            # call-operator command starts.
            "- " + runner + " tests/x.py",
            "* " + runner + " -q",
            "+ " + runner + " -q",
            "1. " + runner + " -q",
            "  10. " + runner + " -q",
            "(" + runner + " -q",
            "$(" + runner + " -q",
            "a || " + runner + " -q",
            "& " + runner + " tests/x.py",
            # GC2-WR-04 Task 1 -- a node-id argument (a file path, a double colon, a test name).
            runner + " tests/x.py::test_a",
            # GC2-WR-04 Task 1 -- a node-id argument with no path separator or `.py` suffix at all,
            # isolating the double-colon argument-shape widening from the separator-shape one above.
            runner + " governance::test_case",
            # GC2-WR-04 Task 2 -- directory-change spellings sharing a line with the relative venv
            # interpreter, invalidating its binding: a parenthesised cd, pushd, Set-Location,
            # Push-Location, an upper-cased cd, and chdir.
            "(cd " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner + ")",
            "pushd " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner,
            "Set-Location " + sibling + "; .venv/Scripts/" + interpreter + ".exe -m " + runner,
            "Push-Location " + sibling + "; .venv/Scripts/" + interpreter + ".exe -m " + runner,
            "CD " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner,
            "chdir " + sibling + " && .venv/Scripts/" + interpreter + ".exe -m " + runner,
        )
        for line in offending_lines:
            offenders = _bare_python_invocations(line)
>           assert offenders, f"expected an offender for: {line!r}"
E           AssertionError: expected an offender for: '(cd ../hayes-aa4-runtime-promotion && .venv/Scripts/python.exe -m pytest)'
E           assert ()

tests\test_demo0_phase_governance.py:657: AssertionError
__________ test_the_soft_wrap_guard_honours_only_a_bound_module_flag __________

    def test_the_soft_wrap_guard_honours_only_a_bound_module_flag() -> None:
        """T-15-433's enforcing check (GC2-WR-04): the soft-wrap guard that exempts a line-start
        runner after a previous line's trailing module flag now honours that exemption only when the
        module flag itself follows a bound interpreter token, with at most leading option flags
        between them. Each case is a two-line text, fragment-joined -- see the module docstring's
        "Self-scanning discipline" paragraph. RED on current code for legs (a)-(d): the old guard
        exempts any line ending in a module flag, whatever precedes it."""
        interpreter = "py" + "thon"
        runner = "py" + "test"
        launcher = "p" + "y"
        sibling = "../hayes-aa4-runtime-promotion"

        # (a) Prose ending with a commit command's own message flag, then a runner line. Flagged on
        # line 2 only -- line 1 carries no interpreter token at all. RED on current code: exempt.
        leg_a = "Record the change with git commit -m\n" + runner + " tests/x.py"
        offenders_a = {n for n, _ in _bare_python_invocations(leg_a)}
>       assert offenders_a == {2}, f"leg (a): expected line 2 only, got {offenders_a}"
E       AssertionError: leg (a): expected line 2 only, got set()
E       assert set() == {2}
E
E         Extra items in the right set:
E         2
E         Use -v to get more diff

tests\test_demo0_phase_governance.py:705: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes
FAILED tests/test_demo0_phase_governance.py::test_the_soft_wrap_guard_honours_only_a_bound_module_flag
2 failed, 10 deselected in 0.13s
```

`2 failed, 10 deselected` confirms the `-k` selector picked exactly these two tests, matching the
plan's own expectation. The directory-change test halts on the first of the six new legs (the
parenthesised `cd`); the other five (`pushd`, `Set-Location`, `Push-Location`, an upper-cased
`cd`, and `chdir`) were each independently confirmed unflagged on the unwidened code by direct
`_bare_python_invocations(line)` calls in the same pre-Step-B session (all return `()`).

**Measurement finding for the soft-wrap guard legs, disclosed per override rule 10.** Direct
pre-Step-B calls against all seven legs:

| Leg | Text (fragment-joined at call time) | Pre-widening result | Post-widening requirement |
|---|---|---|---|
| (a) commit `-m`, then runner | `"Record the change with git commit -m\n" + runner + " tests/x.py"` | `set()` (both lines exempt) | `{2}` |
| (b) sibling-venv interpreter `-m`, then runner | sibling worktree `.venv/Scripts/` interpreter + `-m`, then runner `-q` | `{1}` (line 1 already flagged via the sibling-worktree interpreter rule; line 2 exempt) | `{1, 2}` |
| (c) `cd` then bound interpreter `-m`, then runner | a `cd` sharing line 1 with the relative venv interpreter's own `-m`, then runner `-q` | `{1}` (line 1 already flagged, GC-WR-08; line 2 exempt) | `{1, 2}` |
| (d) bare launcher `-m`, then runner | bare launcher word + `-m`, then runner `-q` | `{1}` (line 1 already flagged, WR-12; line 2 exempt) | `{1, 2}` |
| (e) bound interpreter `-m`, then runner `-q` | `./.venv/Scripts/` interpreter + `-m`, then runner `-q` | `set()` | `set()` |
| (f) bound interpreter, an encoding option, `-m`, then runner `-q` | as (e) with `-X utf8` before `-m` | `set()` | `set()` |
| (g) backslash-spelled bound interpreter `-m`, then runner `-q` | `.\.venv\Scripts\` interpreter + `-m`, then runner `-q` | `set()` | `set()` |

Legs (b), (c) and (d) already report line 1 pre-widening (their interpreter is independently
unbound, by rules already in force before this plan), matching the review's own note that "the
orchestrator's exact shape is still caught" -- the tightened guard's genuinely new contribution on
these three legs is line 2 joining the offender list, not line 1. Only leg (a)'s assertion tests
the guard in isolation (no interpreter token on line 1 at all, so nothing on line 1 to catch
regardless of the guard).

**Step B — widen and tighten.** `_DIRECTORY_CHANGE` recompiled with `re.IGNORECASE`, its leading
class gaining an opening parenthesis, and its command word widened to an alternation of `cd`,
`pushd`, `chdir`, `Set-Location`, `Push-Location` and the short `sl` alias. New function
`_previous_line_ends_in_a_bound_module_flag(previous_line) -> bool`, replacing the inline
`continues_a_wrapped_module_flag` computation in `_line_has_offending_runner`: `True` only when
the previous line ends in the module flag, the text before it ends with an `_INTERPRETER_TOKEN`
match followed by zero or more option flags in `_ARGUMENT_SHAPE`'s own option-flag form, and the
text before that token satisfies `_BOUND_PREFIX` and not `_DIRECTORY_CHANGE`. The module
docstring's "What the detector catches" paragraph gained a second new paragraph describing the
directory-change and guard widenings in words.

**Step C — re-measure the widened surface (pin exemption not applied).** Scratchpad script
importing the edited module, listing every `_bare_python_invocations` hit over `_scanned_files()`
through `_scannable_text` (this task does not widen `_scanned_files()`'s own scope, so the surface
is still the plans/summaries/test-files one 15-25 already widened it to):

```
scanned files: 84
raw hits (pin exemption NOT applied): 6
pinned set size: 6
15-01-SUMMARY.md:115 pinned=True
15-02-SUMMARY.md:175 pinned=True
15-03-SUMMARY.md:165 pinned=True
15-06-SUMMARY.md:248 pinned=True
15-06-SUMMARY.md:257 pinned=True
15-11-SUMMARY.md:229 pinned=True
hits beyond pins: set()
pins not hit: set()
```

Exactly six raw hits, all six pinned lines, none beyond the pins, no pin left unhit -- the widened
runner, directory-change and guard rules add no new hit over this document's own scanned surface,
and the plan did not stop and return. Each of the six is the same form recorded in Plan 15-25's own
table (a backtick-quoted or prose-bound bare runner console script in an already-committed
`15-*-SUMMARY.md` verification bullet or deviation entry), unchanged by this plan.

`test_no_phase_fifteen_plan_invokes_a_bare_python` and
`test_the_pinned_historical_runner_lines_are_exact_and_still_offending`. Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py -k "test_no_phase_fifteen_plan_invokes_a_bare_python or test_the_pinned_historical_runner_lines_are_exact_and_still_offending" --basetemp=.pytest-temp`.
Verbatim:

```
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collected 12 items / 10 deselected / 2 selected

tests\test_demo0_phase_governance.py ..                                  [100%]

====================== 2 passed, 10 deselected in 0.32s =======================
```

Both pass.

**Step D — verify.**

1. Whole governance file:
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
   -> `12 passed`.
2. Whole demo0 surface in one process (this gate reads every phase document):
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py --basetemp=.pytest-temp`
   -> `201 passed in 82.72s`.
3. Lint: `./.venv/Scripts/ruff.exe check tests/test_demo0_phase_governance.py` -> `All checks
   passed!`. No line in the edited file exceeds 100 characters (swept). Line-length regression
   gate: `./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
   -> `8 passed`.
4. `git diff --stat 3fc3f141350a236ae31863f889c4b3343c6728e6 HEAD -- .planning/phases/15-authority-resolution-discovery/`
   (plan-start commit recorded at Task 1 Step A), before the SUMMARY commit: lists only
   `15-GAP-RED-OBSERVATIONS.md` (148 insertions). `git status --porcelain -- .planning/phases/15-authority-resolution-discovery/`
   shows only that one modified tracked document.
5. `git diff -U0 9e99e761fd -- tests/test_demo0_phase_governance.py | grep -c "_PINNED_HISTORICAL_RUNNER_LINES\|_REVIEW_DOCUMENTS_QUOTING_OFFENDERS"`
   -> `0`. Neither the pin set nor the review-document exemption set is touched.
6. `../ems/.git/index` re-measured: `94516` bytes, sha256 prefix `49f71b301fef23b9` -- unchanged.
   Wave 2D fingerprint re-measured: `e3f9c8934335cc865d929552b411ff96fc5b343e` -- equal to the
   plan-start hash.

## Plan 15-32

Closes GC2-IN-04 (a bare test name or bare double-colon name preceding a closed row's first file
mention was silently dropped, never reported), writes the standalone
`15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md` over all 11 `15-REVIEW-GAPCLOSURE-2.md` findings, and
appends dated round-3 correction sections to `15-REVIEW-DISPOSITIONS.md` (C3-01..C3-06) and
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` (C3-07..C3-14). A records plan: no `src/` file is touched.

### Task 1 -- GC2-IN-04 and the round-3 gates (RED)

**Step A -- RED, the orphan-citation test.** The fix (`_citations` appending `(None, name)` for a
token with no preceding file mention, instead of skipping it) was temporarily reverted in-place
(both bare-form loops guarded with the pre-fix `if path is not None:` check) so the new test's
failure is genuinely behavioural, not an artifact of a change already landed. Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py::test_the_citation_checker_rejects_a_bare_name_before_any_file_mention --basetemp=.pytest-temp -rf`.
Verbatim:

```
F                                                                        [100%]
================================== FAILURES ===================================
____ test_the_citation_checker_rejects_a_bare_name_before_any_file_mention ____

    def test_the_citation_checker_rejects_a_bare_name_before_any_file_mention() -> None:
        ...
        problems = _closed_row_problems(bare_token_table)
>       assert any("CR-01" in p and "test_this_name_is_invented" in p for p in problems), problems
E       AssertionError: []
E       assert False
E        +  where False = any(<generator object ...>)

tests\test_demo0_review_dispositions.py:595: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_review_dispositions.py::test_the_citation_checker_rejects_a_bare_name_before_any_file_mention
1 failed in 0.19s
```

A synthetic one-row `closed` table carrying a cell with an invented bare `test_` token, the word
"then", and a real `tests/test_demo0_git_reader.py::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception`
citation reports zero problems under the pre-fix rule -- the invented token has no preceding file
mention, `_nearest_preceding_file` returns `None`, and it is dropped rather than reported. The
test's second leg (a bare `::<name>` continuation before any file mention) was confirmed to fail
the identical way once the first leg's own assertion was satisfied by the temporary revert (the
test function returns on its first `assert`, so the second leg's own failure was confirmed by a
standalone run of just that leg's own logic against the reverted code, using the same throwaway
harness). The every-citation fix was then restored exactly (removing the two temporary `if path is
not None:` guards), and the same command re-run: `1 passed`. `git diff --quiet -- src/` exit `0`
throughout -- this plan's surface never touches `src/`.

**Step A -- RED, the two GC2-record tests, captured before the document exists.** Command:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py -k "test_every_round_two_rereview_finding_is_dispositioned_exactly_once or test_every_closed_round_two_rereview_disposition_names_only_tests_that_exist or test_the_round_three_corrections_are_appended_to_both_records" -rf --basetemp=.pytest-temp`,
with the three `xfail(strict=True)` marks temporarily removed so the real failures are captured
(then restored immediately after, per the 15-17/15-26 precedent). Verbatim:

```
FFF                                                                      [100%]
================================== FAILURES ===================================
_____ test_every_round_two_rereview_finding_is_dispositioned_exactly_once _____
>       disposition_text = _GC2_DISPOSITIONS_PATH.read_text(encoding="utf-8")
E       FileNotFoundError: [Errno 2] No such file or directory: '...15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md'
_ test_every_closed_round_two_rereview_disposition_names_only_tests_that_exist _
>       disposition_text = _GC2_DISPOSITIONS_PATH.read_text(encoding="utf-8")
E       FileNotFoundError: [Errno 2] No such file or directory: '...15-REVIEW-GAPCLOSURE-2-DISPOSITIONS.md'
________ test_the_round_three_corrections_are_appended_to_both_records ________
    round_one_appended = _appended_text(
        _DISPOSITIONS_PATH, _DISPOSITIONS_REL_PATH, _DISPOSITIONS_AMENDED_COMMIT
    )
>       round_one_ids, round_one_citations = _correction_rows(round_one_appended)
    ...
>       assert _ROUND_THREE_CORRECTION_HEADING in appended, (
            "round-3 correction heading not found in the appended section"
        )
E       AssertionError: round-3 correction heading not found in the appended section
E       assert '## Correction: gap-closure round 3 (15-REVIEW-GAPCLOSURE-2.md)' in ''

tests\test_demo0_review_dispositions.py:748: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_review_dispositions.py::test_every_round_two_rereview_finding_is_dispositioned_exactly_once
FAILED tests/test_demo0_review_dispositions.py::test_every_closed_round_two_rereview_disposition_names_only_tests_that_exist
FAILED tests/test_demo0_review_dispositions.py::test_the_round_three_corrections_are_appended_to_both_records
3 failed, 14 deselected in 0.28s
```

Per the 15-17/15-26 precedent (override rule 7's own named exception), a document-absent
`FileNotFoundError` is not an API-shape RED to exclude -- there is no pre-fix behaviour to
observe for a document that does not exist yet. The correction-section test's own failure is a
genuine `AssertionError` on the heading's absence in an empty appended string (the round-one
record's own `2c853d1c8f`-anchored prefix already equals the whole working file today, so
`working[len(committed):]` is `b""`), not an API-shape failure. All three marks were restored
immediately after this run, verbatim as written (`xfail(strict=True)`, each with a reason naming
Task 2).

The three immutability/only-grows tests
(`test_the_round_two_rereview_is_byte_unchanged_since_its_commit`,
`test_the_gap_closure_disposition_record_only_grows`,
`test_the_round_one_disposition_record_only_grows_past_its_amendment`) all pass today, since none
of the three documents they protect has been touched by anything this plan does yet -- exactly as
the plan's own `<behavior>` block predicts. Non-vacuity for all three is the Step D probe below.

**Step B -- fix GC2-IN-04, and the three real tables re-run clean.** `_citations` now appends
`(None, name)` for an orphan token; `_defines_test` returns `False` for a `None` path without
raising; `_closed_row_problems` reports an orphan as
`"<id>: citation has no preceding file mention: <name>"`, and tries `_gc2_disposition_rows` as its
third fallback (after `_disposition_rows` and `_gc_disposition_rows`, in that order) when the
first two find nothing. The three real tables were then walked with the fixed logic (throwaway
scratchpad script, read-only, `_repo_root`-relative): **round-one table (28 rows): 54 citations,
0 unresolved. GC table (15 rows): 34 citations, 0 unresolved. Amendment (10 rows): 30 citations, 0
unresolved. Total across the three real tables: 118 citations, 0 unresolved.** No row turned red;
no STOP-AND-RETURN condition fired. Confirmed also by the full-file run:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp -rf`
-> `14 passed, 3 xfailed` (the three GC2/correction tests, marks restored per Step C below).

**Step C -- xfail marks.** The three document tests that cannot pass until Task 2 writes its
documents are each marked `pytest.mark.xfail(strict=True)`, with a reason naming Task 2:
`test_every_round_two_rereview_finding_is_dispositioned_exactly_once`,
`test_every_closed_round_two_rereview_disposition_names_only_tests_that_exist`,
`test_the_round_three_corrections_are_appended_to_both_records`. `strict=True` turns an
unexpected pass into a failure, so Task 2 cannot silently leave one of these unwritten. Task 1 is
committed on its own, before Task 2 starts.

**Step D -- non-vacuity probes (scratchpad, never committed; tracked files untouched).** Script:
`15-32-step-d-probe.py` in the session scratchpad. Ran in-process against the real, imported test
module.

- **Probe 1** (`test_the_round_two_rereview_is_byte_unchanged_since_its_commit`). This test's own
  shape has no separate Path-based working-file read to redirect -- both its working and
  committed sides run through the same `_GC2_REVIEW_REL_PATH` string, inside two different
  subprocess calls (`hash-object` for the working side, `rev-parse <commit>:<path>` for the
  committed side). Monkeypatching that one shared string constant to a temp-copy path (the plan's
  own literal instruction) breaks the committed-side lookup too (git has no such path at that
  historical commit), producing a `CalledProcessError`, not the intended `AssertionError`.
  `test_the_gap_closure_review_is_byte_unchanged_since_its_commit` (15-26) has the identical
  two-subprocess-call shape and was probed there by faking the committed-side subprocess call's
  own return value in-process; this probe follows that established precedent instead, disclosed
  as a measurement-driven adjustment (override rule 10). `subprocess.run` was wrapped so that
  exactly the one matching `rev-parse 6c03d2b095:<path>` call returns a fabricated forty-zero
  hash instead of the real one; every other call (including the `hash-object` call) ran for real.
  Result:
  ```
  PROBE 1: AssertionError observed -- ('8111e3fe8a65ea3e41219e253faad7ae84b19b68', '0000000000000000000000000000000000000000')
  ```
- **Probe 2** (`test_the_gap_closure_disposition_record_only_grows`). `_GC_DISPOSITIONS_PATH`
  (a `Path`, used directly for `.read_bytes()`; the committed-side `git show` call uses the
  unchanged `_GC_DISPOSITIONS_REL_PATH` string) was monkeypatched to a temp copy of the real file
  with one byte flipped well inside the `44c7a936be`-committed (pre-anchor) region. Result:
  ```
  PROBE 2: AssertionError observed -- committed bytes are not a raw prefix of the working file
  ```
- **Probe 3** (`test_the_round_one_disposition_record_only_grows_past_its_amendment`).
  `_DISPOSITIONS_PATH` was monkeypatched the same way, to a temp copy with one byte flipped inside
  the amendment region (offset 30000, between the `3be830fedf` pre-amendment size of 25753 bytes
  and the `2c853d1c8f`-committed size of 35259 bytes). Result:
  ```
  PROBE 3: AssertionError observed -- committed bytes are not a raw prefix of the working file
  ```

Untouched-tracked-file proof after all three probes:
`git status --porcelain | grep -c '^ M'` -> `8` (the 7-file baseline plus this plan's own
`tests/test_demo0_review_dispositions.py`, already staged/committed by that point);
`git status --porcelain | grep -c '^??'` -> `255` (baseline, unchanged);
`git diff --quiet -- .planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2.md`,
`... 15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` and `... 15-REVIEW-DISPOSITIONS.md` each exit `0` --
none of the three real documents this plan's threat model protects was touched by the probe
script.

**Step E -- docstring and lint.** The module docstring's hazard list was widened from four to
eight hazards, naming the GC2 record, the orphan-citation rule, the two new only-grows anchors,
and the correction sections. `./.venv/Scripts/ruff.exe check tests/test_demo0_review_dispositions.py`
-> `All checks passed!` (one `E501` over-100-character line, inside `_defines_test`'s own
docstring, found and fixed by re-wrapping before this record was written).
`./.venv/Scripts/python.exe -m pytest -q tests/test_lint_line_length_regression.py --basetemp=.pytest-temp`
-> `8 passed`. No line in the edited file exceeds 100 characters (confirmed by direct sweep, `[]`).
CR-byte count of the edited file: `0`.

**Final Task 1 run.**
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_review_dispositions.py --basetemp=.pytest-temp -rf`
-> `14 passed, 3 xfailed in 1.54s`. `grep -n "6c03d2b095\|44c7a936be\|2c853d1c8f" tests/test_demo0_review_dispositions.py`
returns all three anchors (in both prose and the three constant assignments).

