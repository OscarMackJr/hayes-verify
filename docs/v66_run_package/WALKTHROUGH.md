# Walkthrough of the later run (DPKG-01)

Drafted in Phase 69. Nothing here is applied, and nothing here authorizes or starts a run. Every
step below belongs to a later milestone opened for the run, and every command is started by the
developer with `!`. No agent starts either command.

1. **Open the milestone.** A later milestone opens for the run. Until it does, CLAUDE.md § Scope
   governs unamended and GATE-02's `NO_RUN_AUTHORIZED` stands.
2. **Append the amendment.** The developer rules the wording of `CLAUDE_MD_AMENDMENT_DRAFT.md`,
   binding the owner-approval and run-authorization slots, and the adopted text is appended to
   CLAUDE.md past byte 8091, append-only.
3. **Fill the window.** The developer copies `RUN_REQUEST_DRAFT.json` to `RUN_REQUEST.json` and
   `RUN_AUTHORIZATION_DRAFT.json` to `RUN_AUTHORIZATION.json`, each at an absolute path, and fills
   `window_start_utc` and `window_end_utc` in the authorization copy. The window must contain the
   `--now` instant of step 6.
4. **Run the fetch.** With the read-only credential set in the developer's own environment as
   `HAYES_FETCH_GITHUB_TOKEN`, the developer runs the fetch line of `RUN_PACKAGE.md` into a new
   absolute directory. It prints `retained_set_directory: <dir>` and
   `retained_set_sha256: <hex>`, or a `refusal: <CODE>` line.
5. **Keep the printed digest.** The developer keeps the printed `retained_set_sha256` for the
   comparison in step 8.
6. **Run the run command.** The developer runs the run line of `RUN_PACKAGE.md`, with the two
   copies, a new absolute store root, the `--now` instant, the 40-hex Hayes commit and the retained
   set of step 4.
7. **Read the envelope and the exit code.** The run writes one JSON envelope line. Exit code 0 is a
   sealed run; 30 blocked; 31 failed; 32 request journaled; 33 store refused; 34 applicability
   file refused; 35 arguments refused; 36 command raised.
8. **Compare the digest.** The run manifest's `retained_set_sha256` is compared with the digest
   printed in step 4. They must be equal.
9. **Read the terminal record and the package.** The terminal record carries the synthetic-controls
   label below in `synthetic_controls_label`. The assessment package (package.json) stays
   unlabelled (R69-01); read its rows for the four controls below with the label in mind.

## Synthetic controls

Controls EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062 and EMS-CTRL-075 are synthetic: each is assessed over a synthetic supplied placeholder record, not over material from the target repository, so its outcome is not an assessment of the target.
