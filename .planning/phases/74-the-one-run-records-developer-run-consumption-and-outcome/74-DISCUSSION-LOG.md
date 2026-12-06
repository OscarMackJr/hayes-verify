# Phase 74: The One Run & Records - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-12-06
**Phase:** 74-the-one-run-records-developer-run-consumption-and-outcome
**Areas discussed:** Run inputs and values, Refusal before consumption, Transcript capture, Plans and outcome record

Every question was asked through the orchestrator's own AskUserQuestion in the main session. Every
selection was the option marked "(Recommended)", and no free-text notes were given.

---

## Run inputs and values

**Q (Inputs prep):** "Who prepares the run inputs (the RUN_REQUEST.json and RUN_AUTHORIZATION.json copies, the three absolute directories, and the complete ! lines)?"

| Option | Description | Selected |
|--------|-------------|----------|
| Agent prepares, you check (Recommended) | A prep plan creates the three empty directories outside the repo (C:/temp/v67-run/retained-parent, .../store, .../inputs), copies both drafts into inputs/ unchanged, and writes the two ! lines with every placeholder filled except the window and --now; you review before anything runs. | ✓ |
| You fill everything | The agent hands over the templates as they stand. You choose the paths, make the copies and fill every placeholder yourself. | |
| Agent prepares, directories inside the repo | Same, but under a gitignored repo path; risks the whole-repo walkers and the .gitignore pin. | |

**Q (Window/now):** "How are the RSA window, --now and --hayes-commit set?"

| Option | Description | Selected |
|--------|-------------|----------|
| Bound at the sitting (Recommended) | At the run sitting the agent proposes a window from now to 4 hours later, a --now inside it, and --hayes-commit = HEAD at that moment; you confirm before the commands run. | ✓ |
| You set them by hand | You choose the window and --now; the agent only reports HEAD. | |
| Fixed in the prep plan | The prep plan fixes them in advance; --hayes-commit may go stale. | |

---

## Refusal before consumption

**Q (Pre-refusal):** "If your run start is refused before its consumption point (exit 35 or 33/34 input refusals, with no consumption record written), what happens?"

| Option | Description | Selected |
|--------|-------------|----------|
| Stop and ask you (Recommended) | The refusal is recorded verbatim as not consumed and the agent drafts a correction. Any second start is a new question you rule on. | ✓ |
| Correct and retry freely | A pre-consumption refusal is not 'a run started'; retry with no separate ruling. | |
| Any start counts | Strict reading: the first start consumes the authorization; v6.7 ends with the refusal. | |

**Q (Fetch/digest):** "If the fetch fails (network, credential, or a refusal) or the digest compared in step 8 differs, what happens?"

| Option | Description | Selected |
|--------|-------------|----------|
| Fetch may repeat; mismatch is recorded (Recommended) | Fetch may repeat before the run starts (D72-03), with every attempt recorded; a digest mismatch is a recorded finding, never a second run. | ✓ |
| Ask before any repeat | Every fetch repeat needs a ruling. | |

---

## Transcript capture

**Q (Transcript):** "How does your run transcript get into the phase record?"

| Option | Description | Selected |
|--------|-------------|----------|
| Tee to files outside the repo (Recommended) | Each ! line tees output to a log in the inputs dir and reports the exit code on its own line; the agent copies the logs into the record byte for byte after a credential sweep. | ✓ |
| Agent transcribes from the conversation | Hand-copied from the conversation, not byte-checked. | |
| Both | Tee, plus a transcribed excerpt. | |

**Q (Credential):** "How is the credential kept out of every record?"

| Option | Description | Selected |
|--------|-------------|----------|
| Sweep before every commit (Recommended) | test_no_key_material_in_repository and a GitHub-token pattern grep over the staged files before each Phase 74 commit; the agent never reads the token variable. | ✓ |
| Sweep at phase end only | Once, before closing the phase. | |

---

## Plans and outcome record

**Q (Plans):** "How should Phase 74 be split into plans?"

| Option | Description | Selected |
|--------|-------------|----------|
| Three plans (Recommended) | 74-01 prep (autonomous, preflight starts neither command); 74-02 the sitting (human-action, never auto-approved); 74-03 records. | ✓ |
| Two plans | Prep; sitting plus records. | |

**Q (Outcome):** "What form should the outcome record (RREC-02) take?"

| Option | Description | Selected |
|--------|-------------|----------|
| Record + one pinning test (Recommended) | 74-OUTCOME.md with package path and sha256, terminal state, exit code, consumption record and its sha256, not promoted; one small test checks the digests and that the record is the only one. | ✓ |
| Written record only | No test; nothing would enforce the not-promoted claim. | |

**Q (Close marker):** "Does Phase 74 write the v6.7 close marker (which makes the fetch and run refuse with ..._EXPIRED)?"

| Option | Description | Selected |
|--------|-------------|----------|
| Leave it to the milestone close (Recommended) | Phase 74 ends at the outcome record; the milestone close by hand writes the marker. | ✓ |
| Write it in 74-03 | Arm both refusals before the milestone close. | |

---

## Claude's Discretion

- Log file names, the tee form for the shell that `!` uses, and how the exit code is made reliable.
- Record file names other than 74-OUTCOME.md, and the exact preflight check list (within the
  CONTEXT.md constraints).

## Deferred Ideas

- The v6.7 close marker and the milestone close by hand.
- The CR72 findings carried under R-SR-S2/S3.
