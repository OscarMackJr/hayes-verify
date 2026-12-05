# Walkthrough of the run (RFIX-02, RFIX-03)

Drafted in Phase 70. Nothing here is applied, and nothing here authorizes or starts a run. Every
command below is started by the developer with `!`. No agent starts either command.
Fill each `<...>` with a forward-slash absolute path, quoted if it holds a space. Start both `!` lines from the repository root `C:/temp/standars/hayes-verify`, so that `./.venv/Scripts/python.exe` is this repository's interpreter (T-1-28).

1. **Pass the v6.7 gates.** Owner approval and the go/no-go are blocking checkpoints performed by
   the developer. Until the amendment is adopted and appended, CLAUDE.md § Scope governs
   unamended.
2. **Append the amendment.** The developer rules the wording of `CLAUDE_MD_AMENDMENT_DRAFT.md`,
   binding the owner-approval and run-authorization slots, and the adopted text is appended at the
   end of CLAUDE.md, whose committed base is 8091 bytes, sha256
   `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`, append-only.
3. **Fill the window.** The developer copies `RUN_REQUEST_DRAFT.json` to `RUN_REQUEST.json` and
   `RUN_AUTHORIZATION_DRAFT.json` to `RUN_AUTHORIZATION.json` in `<ABS INPUTS DIR>` (both drafts
   are in this directory, under `RSA-V67-RISKMVP-42AA362C`), and fills `window_start_utc` and
   `window_end_utc` in the authorization copy. The window must contain the `--now` instant of
   step 6.
4. **Run the fetch.** With the read-only credential set in the developer's own environment as
   `HAYES_FETCH_GITHUB_TOKEN`, the developer runs the fetch line of `RUN_PACKAGE.md` into
   `<ABS RETAINED PARENT>/retained-riskmvp-42aa362c`, where `<ABS RETAINED PARENT>` is an existing
   empty directory. It prints `retained_set_directory: <dir>` and `retained_set_sha256: <hex>`, or
   a `refusal: <CODE>` line. The fetch refuses with `FETCH_CONSUMPTION_RECORD_EXISTS` once the
   record exists and with `FETCH_AUTHORIZATION_EXPIRED` once a v6.7 close marker exists (exit 3);
   until the run starts, it may be repeated (D72-03). The instruction is to run the fetch once
   (start ruling Q1); a repeat is allowed only until the run starts.
5. **Keep the printed digest.** The developer keeps the printed `retained_set_sha256` for the
   comparison in step 8.
6. **Run the run command.** The developer runs the run line of `RUN_PACKAGE.md`, with the two
   copies, the store root `<ABS STORE ROOT>` (an existing empty directory, separate from
   `<ABS RETAINED PARENT>`, neither inside the other), the `--now` instant, the 40-hex Hayes commit,
   and `--retained-set` equal to the fetch's `--out` of step 4. The run service writes the
   consumption record `.planning/v6.7-RISKMVP-CONSUMPTION.json` in this repository once, for a run
   under `RSA-V67-RISKMVP-42AA362C` only (R72-E1), at the run's consumption point, after the input
   checks and before any target read, whatever the outcome; a start refused earlier writes none.
7. **Read the envelope and the exit code.** The run writes one JSON envelope line. Exit code 0 is a
   sealed run; 30 blocked; 31 failed; 32 request journaled; 33 store refused; 34 applicability
   file refused; 35 arguments refused, including `SVC_STORE_RETAINED_OVERLAP` for an
   overlapping store root and retained set; 36 command raised. Once the record exists, a new
   start is refused with `SVC_CONSUMPTION_RECORD_EXISTS` (exit 35), while a resume of the same run
   is still answered from its stored files (R72-03). Once a v6.7 close marker exists, a new start is
   refused with `SVC_AUTHORIZATION_EXPIRED` (exit 35).
8. **Compare the digest.** The run manifest's `retained_set_sha256` is compared with the digest
   printed in step 4. They must be equal.
9. **Read the terminal record and the package.** The terminal record carries the synthetic-controls
   label below in `synthetic_controls_label`. The assessment package (package.json) stays
   unlabelled (R69-01); read its rows for the four controls below with the label in mind.
10. **Commit the consumption record.** The record is committed in Phase 74.

## Synthetic controls

Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an assessment of the target.
