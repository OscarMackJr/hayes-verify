# Technology Stack -- v5.0 DEMO-2+3

**Project:** hayes-verify, milestone v5.0 (Reusable Acquisition and Supported Control Execution)
**Researched:** 2026-10-03
**Overall confidence:** MEDIUM-HIGH. Repo facts were read from source and pyproject.toml (HIGH). The
pytest-xdist basetemp behaviour is reasoned from the xdist worker source plus pytest's documented
tmp_path behaviour, and was not executed (MEDIUM). No test was run, per the research rules.

## Bottom line

**Add no dependency.** `git diff --quiet -- pyproject.toml` can stay green for the whole milestone.
Every new capability fits in the stdlib plus the three packages already pinned (`jsonschema` 4.26.0,
`PyYAML` 6.0.3, `pytest` 8.4.2, with `ruff` 0.16.3 for lint).

The suite-runtime fix needs one new file, `conftest.py`, and no `pyproject.toml` change. Do not add
`pytest-xdist`, `pytest-split` or `pytest-shard`.

The versions below are what is installed in `.venv` today. They were read from `pip list`, not from
the lock-in range in pyproject.

## Recommended stack (all existing)

### Core (unchanged)
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| Python | >=3.11 (venv 3.12) | Everything | Pinned. Use `./.venv/Scripts/python.exe` only (T-1-28). |
| jsonschema | 4.26.0 (pin `>=4.23,<5`) | Schemas for the new evidence-class artifacts and per-control evidence designs | Already the contract mechanism. `additionalProperties: false` plus a negative control is the CLAUDE.md-approved structural mitigation. |
| PyYAML | 6.0.3 | Reading control and profile YAML | Already used. Use `safe_load` only. |
| pytest | 8.4.2 (pin `>=8,<9`) | Tests, and the shard plugin | Its hooks (`pytest_addoption`, `pytest_collection_modifyitems`) are enough to shard without a dependency. |
| ruff | 0.16.3 | Lint, touched files only | Never repo-wide. Run the E501 pin test after lint. |

### Stdlib to use for the new capabilities
| Module | For | Notes |
|--------|-----|-------|
| `urllib.request` / `urllib.error` | The four new acquisition classes, if any need HTTP | Same approach as `demo1b_github_transport`. Keep it behind the existing injectable-transport seam. In v5.0 only recorded fixtures flow through it. |
| `json`, `hashlib`, `base64`, `re` | Retained responses, digests, parsing | Already the idiom in demo1b. |
| `dataclasses` or `typing.NamedTuple`, `typing.Final` | Typed evidence records and evaluator results | Matches `demo1b_github_transport` (`NamedTuple`, `Final`). Do not add pydantic or attrs. |
| `csv` | Organizational evidence as fixtures, such as owner or approver rosters | Only if a class turns out to be tabular. |
| `zlib.crc32` or `hashlib.sha256` | Stable shard assignment (see below) | Never use `hash()`: it is salted per process and the split would not be reproducible. |

## Per-control evidence design and evaluators

**Finding (HIGH).** `src/hayes_verify/demo1a_control_evaluators.py` has 21 `evaluator_ems_ctrl_NNN`
functions. Each is a one-line delegate to `_evidence_quality_codes(bundle)`. That walks a
first-match-wins list of *evidence-quality* predicates (unsupported, missing, conflicting,
insufficient) and returns at most one code. Nothing in it decides pass or fail from evidence
content, which is why all 21 resolved `NO_CONTROL_RESOLVED` / UNSUPPORTED in v4.1.

"Machine-evaluable end to end" therefore means writing real per-control predicates over the
evidence bundle. It does not mean new tooling.

**Recommendation.**
- Keep the existing shape: pure functions `bundle -> tuple[str, ...]`, one per control, no I/O.
- Express each control's evidence design as a small declarative record (YAML or JSON) that is
  validated by a jsonschema schema. It names the evidence class, the artifact ids the control
  needs, and the predicate.
- Do not build a rule DSL, an expression engine or a policy engine. Do not add OPA/Rego, `jmespath`,
  `jsonpath-ng` or `cel-python`. The 21 controls do not justify an interpreter, and an interpreter
  is a new trusted component that needs its own threat model. A Python predicate per control is
  unit-testable and mutation-testable, and the repo already has the harness conventions for that.
- Per-control "recorded unsupported reason" (the rulings require it for any control that cannot be
  made evaluable) should be a data value checked by schema, not prose.

**Integration points.** `demo1a_control_evaluators` (replace the delegate bodies), `demo1a_control_collectors`,
`demo1a_contracts`. The profile conditions and consumption gate (`demo1a_profile_*`) must keep
rejecting anything outside the Phase 23 R1 21-control profile.

**Warning.** Per memory, a new `src/hayes_verify` module that names a spec token (for example
`applicability_state`) can reclassify an AUTH-04 component. After adding any module run all
`tests/test_demo0_*.py`. Also keep "Hayes proposals, never EMS authority" visible in the design
records. No field may set an EMS value.

## The four new evidence classes (service, organizational, application, EMS)

**Recommendation (MEDIUM; I did not read the full class seams).** Add each class as a new
provider that follows the existing split: `demo1b_live_*_provider` for the live side, with a
`demo1b_retained_response_replay_provider`-style fixture replay. Everything is proven on recorded
fixtures through `demo1b_retained_response_writer` (`RESP-NNNN` ids, `PROVENANCE_FIELDS`).

- **No new library per class.** Service, application and EMS acquisition would all be HTTP+JSON
  reads at most. Organizational evidence is most likely documents or records. All of it is
  `urllib` + `json`.
- **The live path stays unexercised.** The code may exist but no test may touch the network. Reuse
  whatever the demo1b live-purity tests do to prove no socket is opened. If that does not already
  cover a new module, extend it in the same plan as the module.
- **No mocking libraries.** Do not add `responses`, `requests-mock`, `vcrpy` or `httpretty`.
  `urllib`-injected transport callables plus retained-response fixtures already do this and are
  auditable. `vcrpy` would also create a second cassette format beside RESP-NNNN.
- **Fixture realism.** Per memory, make synthetic fixtures carry real-shaped values: measure the
  real artifact's value lengths and put real values in the fixture (Ph 32 had a schema cap that
  real values exceeded).

**Fork for the developer (not settled here).** For the EMS class: is acquisition a read of an
EMS-published artifact in a file or repository, or a call to an EMS service? The rulings say Hayes
may only file requests and never set EMS values. A service read implies a new egress target and so
a new line in any later run authorization. This does not change the stack (still `urllib`), but it
changes what the closing gate's run request has to name. Settle it at requirements, and do not read `../ems`.

## Full-suite runtime fix

**Facts (HIGH).** There are about 185 test modules and about 4974 tests, with no `tests/conftest.py`
and no markers in pyproject. `addopts = "--basetemp=.pytest-temp"` fixes one in-repo temp dir.
The guard hook denies `--basetemp` on the command line and concurrent pytest. About 321 call sites
in `tests/` use `Path(__file__)`, `rglob`, `os.walk` or `git ls-files`, so many tests walk the
whole repo. Per memory, a leftover in-repo temp dir has already broken those walkers.

### Option comparison

| Option | Verdict | Why |
|--------|---------|-----|
| **pytest-xdist 3.8.0** (latest I could find; released 2025-07-01; needs pytest>=7, Python>=3.9) | **Reject** | Its worker `setup_config` passes the *same* `basetemp` value through to every worker (`config.option.basetemp = basetemp`). With the fixed `--basetemp=.pytest-temp`, pytest's `tmp_path_factory` takes that dir as given and deletes any existing one, so concurrent workers would delete each other's live `tmp_path`. That is exactly the collision in the memory notes. It also (a) contradicts the "never run concurrently" invariant, (b) trips the guard hook, (c) puts concurrent writers beside repo-walking tests and git-state tests, and (d) is a `pyproject.toml` dependency change. I did not execute this, so treat the mechanism as MEDIUM confidence. The rejection is HIGH confidence on the policy grounds alone. |
| **pytest-split** | Reject | A dependency. Its balancing needs a committed durations file, which this plan would have to create anyway. |
| **pytest-shard** | Reject | A dependency. Plain index modulo assignment is poorly balanced here, because a few modules take most of the time (DEMO-0 regression alone took about 609 s). |
| **Own sequential shard plugin in `conftest.py` (recommended)** | **Adopt** | No dependency and no pyproject change. Shards run one after another, each in its own bounded in-session call, so the basetemp invariant holds because there is never a concurrent pytest. |
| Marker-based split (`-m slow`) | Reject as the primary | Needs `markers` in pyproject (a change to the gated file), and curated markers drift. Unmarked tests would silently fall out of every run, which breaks the "counts add up" requirement. |
| Reduce test cost (fixtures, caching repo walks) | Do in addition | Not a stack decision. It is the better first step if a few slow modules dominate. Measure with `--durations` in the maintenance phase; I did not run it. |

### Recommended design

A root `conftest.py` (a new file, not `pyproject.toml`) with:
1. `pytest_addoption`: `--shard-index` and `--shard-count`. Default is no sharding, so the plain
   full-suite command behaves exactly as today. Passing the option is a command-line flag, not
   `--basetemp`, so the guard hook is untouched. Confirm that with the guard's deny list before relying on it.
2. `pytest_collection_modifyitems`: keep an item iff its **module** (file) is assigned to this
   shard. Assign at *file* level, not test level, so module-scoped and session-scoped state and the
   in-file test ordering are preserved. Use longest-processing-time-first over a committed
   `tests/shard_weights.json` (module -> seconds), with a fallback weight for any unlisted module.
   Tie-break on the module path so the result is deterministic. Never use `hash()`.
3. Report deselected items via the `deselected` hook, so pytest's own summary shows
   `N deselected`.

**Making the counts add up (the requirement).** This should be a *named test*, per CLAUDE.md, not a
claim. Suggested function names, to be created by a task in the same plan:
- `test_shards_partition_the_collected_set`: for shard counts N in {2, 3, 4}, the union of the
  shards' node ids equals the full `--collect-only` node-id set, shards are pairwise disjoint,
  and the per-shard counts sum to the total. Run it through `pytest.main(["--collect-only", "-q", ...])`
  in-process or `subprocess` with `./.venv/Scripts/python.exe`. Note that a nested pytest run
  shares the fixed basetemp, so collect-only is the safe choice because it creates no `tmp_path`.
- `test_every_test_module_has_a_weight_or_falls_back`: a new module must not vanish from the
  schedule.
- Governed full-suite evidence is then the N shard summaries plus the partition test. The total
  passed plus failed must equal the collected total, and the total is checked against the unsharded
  `--collect-only` count.

**Time budget.** 1h54m split in 3 is about 38 minutes per shard, with margin for the tests this
milestone adds. Run each shard with `run_in_background` and never concurrently. Check the
process-check recipe in memory (`ps -W | grep -i venv | grep -ic "pytho[n]"`) between shards. Quote a
wide range rather than a point estimate, since the suite has varied from minutes to hours.

**Risks to check in the maintenance phase.**
- Some tests may depend on state left by an earlier module (order coupling). Run each shard once
  and compare each result to the unsharded baseline before trusting the split.
- Whole-repo walkers see `.pytest-temp`. The existing `.gitignore` handling must hold. `.gitignore`
  is a *pinned population path* and must not be edited.
- Subset runs hide mutation-kill regressions (memory). The governed gate remains the union of all
  shards, never one shard.
- A `conftest.py` at the repo root changes collection for every test. It is new top-level code and
  is subject to `tests/test_aa4_suite_lint.py`-style walkers and the DEMO-0 token check. Run those two after adding it.

## Alternatives considered

| Category | Recommended | Alternative | Why not |
|----------|-------------|-------------|---------|
| Suite speed | Own sequential shard hook | pytest-xdist | basetemp collision, concurrency ban, new dependency |
| Control rules | Python predicate per control plus jsonschema-validated design record | Rule DSL or OPA or CEL | New trusted interpreter and dependency; 21 controls do not need it |
| HTTP fixtures | `urllib` plus RESP-NNNN retained responses | responses, vcrpy, requests | Dependency, a second cassette format, and `requests` brings a transitive tree |
| Data models | stdlib NamedTuple or dataclass | pydantic, attrs | Dependency; jsonschema already validates shape |

## Installation

```bash
# Nothing to install. Verify the gate holds at every plan close:
git diff --quiet -- pyproject.toml   # exits 0
```

## Gaps and forks for the developer

1. **Is a dependency ever wanted?** Recommendation is no. If the developer does want pytest-xdist
   after the shard work, it is a pyproject change plus an explicit basetemp strategy (per-worker
   dirs). Do not do it silently.
2. **EMS-class acquisition surface** (see above): file read versus service call.
3. **Shard count** (2 vs 3 vs 4) and whether the shard weights file is regenerated by a script or
   hand-maintained. I recommend a script that reads `--durations` output, so the weights file is
   data and not an opinion. I did not run it.
4. **Not verified:** the exact seams of the four evidence classes in demo1b (the 1403-line
   `demo1b_evidence_acquisition.py` was only grepped). The architecture research should read it.
5. **Not verified:** whether the guard hook allows custom pytest flags such as `--shard-index`. Check
   its deny list in the first plan.

## Sources

- `C:\temp\standars\hayes-verify\pyproject.toml` (deps, pytest addopts), and `.venv` `pip list` (installed versions). HIGH.
- `src/hayes_verify/demo1a_control_evaluators.py` (the 21 delegating evaluators). HIGH.
- `src/hayes_verify/demo1b_github_transport.py` and `demo1b_retained_response_writer.py` (stdlib imports, RESP ids). HIGH.
- `.planning/v5.0-MILESTONE-START-RULINGS.md` and `CLAUDE.md`. HIGH.
- pytest-xdist 3.8.0 on PyPI, https://pypi.org/project/pytest-xdist/ (latest version, release date and requirements). HIGH for the version.
- pytest-xdist `remote.py`, https://github.com/pytest-dev/pytest-xdist/blob/master/src/xdist/remote.py (basetemp passed through to workers). MEDIUM, because the collision outcome was inferred and not executed.
