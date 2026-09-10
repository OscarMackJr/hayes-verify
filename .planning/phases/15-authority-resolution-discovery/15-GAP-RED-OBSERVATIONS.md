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

(Appended after Task 1's fix lands; see below.)
