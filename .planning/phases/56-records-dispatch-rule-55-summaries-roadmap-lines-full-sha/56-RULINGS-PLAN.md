# Phase 56 -- planning rulings

## What this record is

Rulings made while planning Phase 56 (2026-11-19). R56-01 is a **developer selection**, asked through the
orchestrator's own `AskUserQuestion` in the main session; its selected label is quoted verbatim. It settles only the
question it names.

## R56-01 -- reading of SC4 / Q13 (developer selection)

**Finding that prompted it.** Measured by the orchestrator at HEAD `793082f5cc`, with
`./.venv/Scripts/python.exe <script> --base <sha> --end HEAD`, unpiped:

| Check | `--base 16d6df9c5d` | `--base 16d6df9c5de7176231a848b639c36ba9ccc0facc` |
|---|---|---|
| `54-NYQUIST-CHECK.py.txt` | exit 1, `PROBLEMS 2` | exit 0, `PROBLEMS 0` |
| `54-CHECKPOINT-NYQ-CHECK.py.txt` | exit 0, `PROBLEMS 0` | exit 0, `PROBLEMS 0` |

ROADMAP Phase 56 SC4 and the Q13 question text say both checks print `PROBLEMS 2` with the short sha; only the
NYQUIST check does. The planner measured the same and pre-registered it in 56-04-PLAN.md.

**Question asked:** "Phase 56 SC4 / Q13 say both Phase 54 checks print PROBLEMS 2 with the short sha 16d6df9c5d.
Measured at HEAD 793082f5cc: 54-NYQUIST-CHECK prints PROBLEMS 2 (exit 1), but 54-CHECKPOINT-NYQ-CHECK prints
PROBLEMS 0 with the short sha AND the full sha. So the audit's checkpoint row holds as printed, and only the NYQUIST
row needs the full sha. How should SC4 be read?"

**Options offered:** "Record as measured (Recommended)", "Also correct SC4 text", "Stop for discussion".

**Selected (verbatim):** "Record as measured (Recommended)"

**Meaning, as the option described it:** Plan 56-04 records both checks with both shas exactly as measured and
discloses the discrepancy. SC4 counts as met when the record shows each check's real output beside the full-sha
`PROBLEMS 0`. No ROADMAP SC text edit; Q13 and LREC-02 unchanged.
