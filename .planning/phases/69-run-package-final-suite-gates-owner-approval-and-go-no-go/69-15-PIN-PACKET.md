# Phase 69 -- 69-15 per-file packet (DOUT-01 style, R69-09)

Prepared by plan 69-15 for one blocking per-file checkpoint (R69-09: "put the new value to you at a blocking
per-file checkpoint (DOUT-01 style)"). The orchestrator byte-copies the question and options below into its own
AskUserQuestion and records the answer verbatim in `69-EXECUTE-RULINGS.md`. An option marked "(Recommended)" is an
agent recommendation; selecting it is the developer's act. This packet rules on nothing, and it is not read by the
output-regeneration harness (its records are `69-WOUT-*`, which 69-15 does not touch).

## P01 -- tests/test_riskmvp_fetch.py

- Why: plan 69-03 added the ruled `synthetic_controls_label` field (DSYN-01) to every terminal record, so the
  terminal record sealed by the offline fetch test now hashes to a new value. DOUT-01 and the 69-10 expected set
  missed this pin; the 69-11 classification at 8343ac1ec9 found it (R69-09).
- Site: line 76, the value of `TERMINAL_RECORD_SHA256` (lines 75-77). One line changes; line count and line
  endings (LF, no CR) are unchanged.
- Before value: `a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0`
- After value: `fc9f6bbfa829d197b423e7b00176f85fe03922f6a563f7a8ecad58741c354bf4` (printed by the 69-11 shard-6
  failure at 8343ac1ec9; with only this constant rebound in memory the node gave `1 passed`, R69-10).
- Diff (line 76 only):
    -    "a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0"
    +    "fc9f6bbfa829d197b423e7b00176f85fe03922f6a563f7a8ecad58741c354bf4"
- Before file: 71222 B sha256 `d9e801354e3a5553f24e78ebe6de6b7c1b2a872dd6c33d0732dfc93dc86139a1`
- After file: 71222 B sha256 `3ad1bed5dbe198b55135de4ac166d8ef9d7832302bab3b1e8b9c70670503d92e`
- Producer: `69-15-PIN.py.txt` (committed with this packet); `--write` refuses unless the before and after digests
  above hold and the old line occurs exactly once.
- Node turned green: `tests/test_riskmvp_fetch.py::test_the_fetch_output_seals_offline_through_the_run_service`
  (ACCEPTED in `69-WREG-EXPECTED.txt`, so the expected set already requires it to pass).
- Not changed (agent pick, not a ruling): the line-74 comment "Pre-registered ground truth (68-02-PLAN.md §
  Pre-registered facts), typed once.", because R69-09 names only the one pin.

**Question (verbatim):** "69-15 pin, tests/test_riskmvp_fetch.py (packet 69-15-PIN-PACKET.md § P01; R69-09, DOUT-01 style): one line changes, line 76, the value of TERMINAL_RECORD_SHA256. Why: plan 69-03 added the ruled synthetic_controls_label field to every terminal record, so the terminal record the offline fetch test seals now hashes differently. a5ae4e93999a249735d79290a15f4061e231a05cb57f098ae1ad1007f1ec5ca0 -> fc9f6bbfa829d197b423e7b00176f85fe03922f6a563f7a8ecad58741c354bf4. File 71222 B sha256 d9e80135 -> 71222 B sha256 3ad1bed5. It turns green test_the_fetch_output_seals_offline_through_the_run_service (red in 69-11 shard 6 at 8343ac1ec9). Nothing else in the file changes, including the line-74 comment."

**Options offered, in order:**

- `Accept (Recommended)` -- "69-15 writes exactly this after with 69-15-PIN.py.txt --write and commits it alone: 71222 B sha256 3ad1bed5. Then 69-11 re-runs all six shards (R69-09)."
- `Keep old` -- "The file stays byte-unchanged and the node stays red. 69-15 stops, 69-11 is not re-run, and the phase waits for a new ruling (R69-09)."
- `Stop` -- "Pause the phase: nothing is written and no later step runs."
