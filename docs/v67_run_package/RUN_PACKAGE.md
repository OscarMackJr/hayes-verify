# v6.7 run package -- RiskMVP at 42aa362c (RFIX-02, RFIX-03)

Drafted in Phase 70 (RFIX-02, RFIX-03). Nothing in this package is applied.

This package is a draft for the one v6.7 run. It authorizes no run and starts no run. CLAUDE.md
§ Scope governs unamended until the amendment the developer adopts is appended to CLAUDE.md
(Phase 73, RAMD-01).

## Files

- `RUN_PACKAGE.md` -- this index: the two commands, the directory rules, the label and the R69-01
  statement.
- `CLAUDE_MD_AMENDMENT_DRAFT.md` -- an agent draft of the one-run amendment, not adopted.
- `WALKTHROUGH.md` -- the numbered steps of the run.
- `RUN_REQUEST_DRAFT.json` and `RUN_AUTHORIZATION_DRAFT.json` -- the request and authorization
  drafts, in this directory under `RSA-V67-RISKMVP-42AA362C` (RPKG-01, D70-02), with their window
  fields unfilled.

## Commands

Each line is for the developer to start with `!`, after the blocking go/no-go checkpoint is
performed by the developer. No agent starts either command. Every `<...>` is filled by the
developer with an absolute path, an instant or a commit.

```
! ./.venv/Scripts/python.exe -m hayes_verify.riskmvp_fetch --out <ABS RETAINED PARENT>/retained-riskmvp-42aa362c --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean
! ./.venv/Scripts/python.exe -m hayes_verify.run_service_entry --request <ABS INPUTS DIR>/RUN_REQUEST.json --authorization <ABS INPUTS DIR>/RUN_AUTHORIZATION.json --fixture-dir C:/temp/standars/hayes-verify/tests/demo3_run_fixtures/clean --store-root <ABS STORE ROOT> --repository-root C:/temp/standars/hayes-verify --now <YYYY-MM-DDTHH:MM:SSZ> --hayes-commit <40 hex of the Hayes commit> --retained-set <ABS RETAINED PARENT>/retained-riskmvp-42aa362c
```

- `<ABS RETAINED PARENT>` and `<ABS STORE ROOT>` are two existing, empty, separate absolute
  directories, neither inside the other (D70-05). The fetch refuses an `--out` whose parent is not
  an existing directory, and the run's store root must already exist and is never created.
- The run's `--retained-set` is exactly the fetch's `--out`. The command template is checked by
  `tests/test_v67_run_package.py`; the values you substitute are not checked by that test. The run
  service itself refuses, before it reads any file, a store root and a retained set that overlap
  either way, with reason `SVC_STORE_RETAINED_OVERLAP` and exit 35; it compares the two absolute
  paths lexically, with case, separators, trailing dots and spaces and the `\\?\` and `\\.\`
  prefixes normalised, and never touches the disk, so 8.3 names, junctions and symlinks are not
  seen (D71-02, D70-06). Nothing checks at run time that `--retained-set` is the fetch's `--out`.
- Fill each `<...>` with a forward-slash absolute path, quoted if it holds a space.
- Start both `!` lines from the repository root `C:/temp/standars/hayes-verify`, so that `./.venv/Scripts/python.exe` is this repository's interpreter (T-1-28).
- `<ABS INPUTS DIR>` holds `RUN_REQUEST.json` and `RUN_AUTHORIZATION.json`, the developer's copies
  of the two drafts in this directory.
- The first line is the fetch. It reads the read-only credential only from the developer's own
  environment variable `HAYES_FETCH_GITHUB_TOKEN`. No value of it appears in this package, in any
  command line or in any file of the repository.
- The run takes no `retained_set_sha256` argument. It computes the retained-set digest itself and
  binds it in the run manifest. The `retained_set_sha256` the fetch prints is compared with the
  manifest binding afterwards, as a cross-check.

## Consumption record (D72-07)

- The run service writes the consumption record `.planning/v6.7-RISKMVP-CONSUMPTION.json` in this
  repository once, for a run under `RSA-V67-RISKMVP-42AA362C` only (R72-E1), at the run's
  consumption point, after the input checks and before any target read, whatever the outcome; a
  start refused earlier writes none.
- Once the record exists, a new start is refused with `SVC_CONSUMPTION_RECORD_EXISTS` (exit 35),
  while a resume of the same run is still answered from its stored files (R72-03).
- Once a v6.7 close marker exists, a new start is refused with `SVC_AUTHORIZATION_EXPIRED` (exit
  35).
- The fetch refuses with `FETCH_CONSUMPTION_RECORD_EXISTS` once the record exists and with
  `FETCH_AUTHORIZATION_EXPIRED` once a v6.7 close marker exists (exit 3); until the run starts, it
  may be repeated (D72-03).
- The record is committed in Phase 74.

## Synthetic controls (DSYN-01)

Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an assessment of the target.

The assessment package (package.json) built by the run stays unlabelled; the label is carried by this run package, the terminal record and the walkthrough (R69-01).
