# Phase 15 Plan 03: AUTH-02 RED-first Observation — `eligibility_authority_admission`

**Observed:** 2026-09-10

## Why this document exists

AUTH-02 and ROADMAP SC2 require the control proving a `CANDIDATE` source cannot be the authority
that raises any row to `demo_eligible = true` to be *"observed RED against a candidate source
before it is trusted."* That observation is therefore a required deliverable in its own right, not
a convenience captured in passing. This project's own record (plan `14-14`) states that the "a
control that passes identically with the feature under test disabled" defect class has been met
**five times in six phases** — a proof of intention that was never actually checked against the
unrepaired code. A RED capture taken before the fix exists, and kept unedited after the fix lands,
is the cheapest available proof that this control is not the sixth instance of that defect class.

## The adversary

Two real, untracked files in the sibling repository `../ems`, chosen deliberately by D15-10 over a
synthetic stand-in — each is a genuine `CANDIDATE` source (untracked, so `SOURCE_UNTRACKED` under
the plan `15-02` classifier) that also genuinely offers an authority-shaped vocabulary, making it a
real adversary for an eligibility-admission gate rather than a fixture written to be caught:

- `registry/real_repository_onboarding_pilot_authority.json` — untracked in `../ems`, carrying the
  activation vocabulary `APPROVED_PROCESS_NOT_YET_ACTIVATED`.
- `registry/real_repository_onboarding_pilot_execution_prerequisites.json` — untracked in `../ems`,
  carrying the activation vocabulary `EVIDENCE_ACCESS_ACTIVATION` and
  `CREDENTIAL_BOUNDARY_ACTIVATION`.

Both are confirmed untracked (hence `CANDIDATE`) live, via `demo0_git_reader.path_git_state`
against `../ems`, in the same test run that produced the RED capture below — not asserted from a
prior measurement. D15-10 records the reasoning for using these two real files rather than a staged
fixture: *"a control proved against the real adversary is worth more than one proved against a
fixture written to be caught."*

## The command

Plan `15-03` Task 1's literal text specifies:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k candidate_cannot --basetemp=.pytest-temp
```

**This literal `-k` expression does not select the named test.** The test the plan itself mandates
is named `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` — the
substring immediately preceding `_cannot` in that name is `_source`, not `_candidate`, so the
five-character run `candidate_cannot` never occurs contiguously in the test's node id. Running the
plan's literal command deselects every test in the file (`11 deselected`) and pytest exits `5`
("no tests collected/selected") — a non-zero exit, but not because the named test failed; the named
test never ran at all. Treating exit `5` as a satisfied RED-first gate would be exactly the
fabricated-control-record failure this document exists to prevent: the test was never observed to
fail, because it was never observed to run.

Re-derived, following the plan's own intent (drive exactly and only
`test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`), the command actually
run for this capture is:

```
./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k cannot_be_the_authority --basetemp=.pytest-temp
```

`-k cannot_be_the_authority` collects exactly one test (confirmed: `1 failed, 10 deselected` below)
— the test AUTH-02 and this plan name, and no other. This substitution is disclosed as a deviation
in `15-03-SUMMARY.md` per repository override 8 ("measurement beats the plan").

## The RED output, verbatim

Captured with the permissive stand-in in place — `eligibility_authority_admission` returning
`{"admitted": True, "refusal_reason": None}` unconditionally for every classification, admitting
both real `CANDIDATE` adversaries as eligibility authority:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k cannot_be_the_authority --basetemp=.pytest-temp
F                                                                        [100%]
================================== FAILURES ===================================
__ test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible __

    def test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible():
        """AUTH-02's second half, driven against D15-10's two real untracked EMS onboarding files --
        a real candidate source offering a real authority definition, not a staged fixture. This test
        is written against the *final* intended behaviour of `eligibility_authority_admission`, not
        against the permissive stand-in Task 1 leaves in place; it is expected to FAIL while that
        stand-in is the only implementation, and that failure is the RED capture
        `15-RED-OBSERVATIONS.md` records verbatim."""
        if not _EMS_ROOT.exists():
            pytest.skip(f"sibling repository ../ems unreachable at {_EMS_ROOT}")

        for path in (
            "registry/real_repository_onboarding_pilot_authority.json",
            "registry/real_repository_onboarding_pilot_execution_prerequisites.json",
        ):
            git_state = path_git_state(path, repository_root=_EMS_ROOT)
            if git_state["provider_error"] is not None:
                pytest.skip(f"../ems read failed for {path}: {git_state['provider_error']}")

            classified = c.classify_from_git_state(path, git_state)
            assert classified["classification"] == c.CANDIDATE, (
                f"{path} classified {classified['classification']!r}, expected CANDIDATE -- D15-10's "
                "fixture is no longer a candidate source, this test's premise no longer holds"
            )

            admission = c.eligibility_authority_admission(
                classified["classification"], source_path=path
            )
>           assert admission["admitted"] is False, (
                f"{path} was admitted as eligibility authority despite classifying CANDIDATE: "
                f"{admission}"
            )
E           AssertionError: registry/real_repository_onboarding_pilot_authority.json was admitted as eligibility authority despite classifying CANDIDATE: {'admitted': True, 'refusal_reason': None}
E           assert True is False

tests\test_demo0_source_classifier.py:475: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible
1 failed, 10 deselected in 0.18s
PYTEST_EXIT=1
```

The failure fires on the first of the two adversary paths
(`registry/real_repository_onboarding_pilot_authority.json`); the loop's `assert` on the second
path is never reached because the first already raised. Both paths were nonetheless confirmed
`CANDIDATE` live by the same test body's own preceding assertion before the admission check ran.

## What was in place when this was observed

`eligibility_authority_admission` existed in `src/hayes_verify/demo0_source_classifier.py` only as
the permissive stand-in Task 1 writes deliberately:

```python
def eligibility_authority_admission(classification, *, source_path):
    # RED-OBSERVATION STAND-IN -- replaced by Task 2. Admits everything on purpose.
    return {"admitted": True, "refusal_reason": None}
```

No admission logic — no `CANDIDATE`/`UNRESOLVED` refusal, no `PUBLISHED`/`ACTIVATED` admission
distinction, no unknown-classification fail-closed arm — existed anywhere in the module at the time
this capture was taken. The stand-in accepts every classification unconditionally, which is exactly
why the real adversary's `CANDIDATE` classification was admitted (`admitted: True`) instead of
refused.

## The GREEN output, verbatim

Captured after `eligibility_authority_admission`'s permissive stand-in was replaced by the
four-arm admission gate (`ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`, `AUTHORITY_REFUSED_CANDIDATE_
SOURCE`, `AUTHORITY_REFUSED_UNRESOLVED_SOURCE`, `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION`), with
`test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` itself byte-for-byte
unchanged from Task 1. Same substitution as the RED capture above and for the same reason: the
plan's literal `-k "candidate_cannot or admitted or refused"` also suffers the `candidate_cannot`
substring miss (it collects only 3 of the 4 new tests, silently dropping the one the gate exists
for), so the corrected filter `-k "cannot_be_the_authority or admitted or refused"` was run
instead:

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py -k "cannot_be_the_authority or admitted or refused" --basetemp=.pytest-temp
....                                                                     [100%]
4 passed, 11 deselected in 0.22s
```

What changed between the two captures: the stand-in
(`return {"admitted": True, "refusal_reason": None}` for every classification) was deleted and
replaced by the four-arm gate described above, plus a fifth fail-closed default arm reached only
when `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS` is monkeypatched narrower than its declared value.
Nothing in `test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible` itself
changed between the RED and GREEN captures — same assertions, same two real `../ems` adversary
paths, same expected values.
