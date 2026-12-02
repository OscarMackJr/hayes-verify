# v6.6 run package -- RiskMVP at 42aa362c (DPKG-01)

Drafted in Phase 69 (DPKG-01). Nothing in this package is applied.

This package is a draft for one later run. It authorizes no run and starts no run. CLAUDE.md § Scope
governs unamended until a later milestone opens for the run and the developer adopts the amendment
draft below. GATE-02's `NO_RUN_AUTHORIZED` (`docs/demo3/RUN_REQUEST_RULING_RECORD.json`) stands.

## Files

- `RUN_PACKAGE.md` -- this index: the two commands, the label and the R69-01 statement.
- `RUN_REQUEST_DRAFT.json` -- the run request: target `https://github.com/oscarmackjr-twg/RiskMVP`,
  commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, the 2.0.3 approved profile digest, the 21
  approved controls, the EMS 2.0.3 authority pin, `run_authorization_id`
  `RSA-V66-RISKMVP-42AA362C`. It validates against `schemas/run_service_request.schema.json`.
- `RUN_AUTHORIZATION_DRAFT.json` -- the run authorization `RSA-V66-RISKMVP-42AA362C` with its scope
  and without `window_start_utc` / `window_end_utc` (D69-01). It is not valid against
  `schemas/run_service_authorization.schema.json` as drafted, so the run's stage 3 refuses it as
  it stands.
- `CLAUDE_MD_AMENDMENT_DRAFT.md` -- an agent draft of the one-run amendment, not adopted.
- `WALKTHROUGH.md` -- the numbered steps of the later run.

## Commands

Each line is for the developer to start with `!` in a later milestone, after the blocking go/no-go
checkpoint is performed by the developer. No agent starts either command. Every `<...>` is filled
by the developer with an absolute path, an instant or a commit.

```
! ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out <ABS NEW DIR>/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean
! ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request <ABS>/RUN_REQUEST.json --authorization <ABS>/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root <ABS NEW DIR> --repository-root C:/temp/standars/hayes-verify --now <YYYY-MM-DDTHH:MM:SSZ> --hayes-commit <40 hex of the Hayes commit> --retained-set <ABS NEW DIR>/retained-riskmvp-42aa362c
```

- The first line is the fetch. It reads the read-only credential only from the developer's own
  environment variable `HAYES_FETCH_GITHUB_TOKEN`. No value of it appears in this package, in any
  command line or in any file of the repository.
- The second line is the run. `RUN_REQUEST.json` and `RUN_AUTHORIZATION.json` are copies of the two
  drafts made by the developer. The developer fills `window_start_utc` and `window_end_utc` in the
  authorization copy at run time, in a later milestone; this package holds no window value.
- The run takes no `retained_set_sha256` argument. It computes the retained-set digest itself and
  binds it in the run manifest. The `retained_set_sha256` the fetch prints is compared with the
  manifest binding afterwards, as a cross-check.

## Synthetic controls (DSYN-01)

Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an assessment of the target.

The assessment package (package.json) built by the run stays unlabelled; the label is carried by this run package, the terminal record and the walkthrough (R69-01).
