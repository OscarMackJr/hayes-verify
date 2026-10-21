---
phase: 43-terminal-records-the-run-entry
date: 2026-10-20
source: the orchestrator's own AskUserQuestion, one question in one call, in the /gsd-plan-phase 43 session, put during planning (before execution) instead of at plan 43-06's checkpoint
covers: R43-14, the argument-parser question drafted as plan 43-06 Task 2 (header "Arg parser"); and nothing else
---

# Phase 43 — developer ruling on the `-m` command's argument parser

The planner measured that argparse reads locale environment variables through gettext at parser
construction even with R43-07's settings. The orchestrator reproduced it independently before asking
(Python 3.12.10; `add_help=False`, `allow_abbrev=False`, `HelpFormatter` width 100, one
`--request` argument): 8 reads at construction (`LANGUAGE`, `LC_ALL`, `LC_MESSAGES`, `LANG`, twice),
0 on a clean parse, 12 more on the error path. The question and options are 43-06 Task 2's, with the
orchestrator's reproduction added to the question text. The selection was the option marked
"(Recommended)", which was the planner's recommendation; selecting it is the developer's ruling. It
covers only the argparse half of R43-07's option text; R43-07's file-handling half (unreadable or
undecodable `--request`/`--authorization` → exit 35, nothing written; JSON null authorization →
`SVC_AUTHORIZATION_ABSENT`, journaled, exit 32) is not touched by this ruling and stands as ruled.

## R43-14, header "Arg parser" (verbatim)

**Question:** How should `run_service_entry.main` parse its seven flags, given that argparse reads
LANGUAGE, LC_ALL, LC_MESSAGES and LANG through gettext at parser construction (measured: 8 reads at
build, 12 more on the error path, Python 3.12.10, confirmed independently by the orchestrator), which
SC5's "reads no environment variable" forbids, while R43-07 ruled argparse with add_help=False,
allow_abbrev=False and a fixed-width formatter?

**Options offered:** "Hand-written parser (Recommended)" — A closed parser over exactly the seven
D43-16 flags in `--flag value` form, each exactly once; -h, --help, an unknown flag, a prefix,
--flag=value, a missing or repeated flag, or a value starting with -- is exit 35
SVC_ARGUMENTS_REFUSED with the JSON envelope. Keeps R43-07's three outcomes and its file-handling
half; argparse is not imported; the runtime recorder asserts zero env reads, so SC5 holds literally.
Con: replaces the argparse half of R43-07's option text; a small parser to maintain and test. /
"argparse; pin locale reads" — Keeps R43-07 exactly as worded. The runtime recorder pins the
measured gettext reads (keys only from LANGUAGE, LC_ALL, LC_MESSAGES, LANG; exactly eight on the
clean path) instead of zero; SC5's env clause is met for the first-party closure only, and
verification must record that qualification. / "argparse; SC5 env clause unmet" — Keeps R43-07
exactly as worded and SC5's wording strict. SC5's "reads no environment variable" is recorded as not
met for Phase 43 verification (a known gap), with the same pinned runtime test as option-b to keep the
reads from growing.

**Selection (verbatim):** "Hand-written parser (Recommended)"
