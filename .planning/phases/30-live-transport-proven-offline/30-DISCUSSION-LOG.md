# Phase 30: Live Transport, Proven Offline - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-28
**Phase:** 30-live-transport-proven-offline
**Areas discussed:** the four open forks from the roadmap (client, credential, platform endpoints,
TARGET_REF_MOVED), plus three process questions (tripwire, network gate, run mode).

Every question was asked through the orchestrator's own AskUserQuestion in the main session.
Selections are recorded verbatim; no free-text notes were given. A "(Recommended)" label marks the
orchestrator's recommendation and was shown to the developer as such. The four forks are required
rulings (ROADMAP § Phase 30, "Open forks"), so they were asked directly rather than offered as
optional areas.

| Header | Options offered, in order | Selected (verbatim) |
|--------|---------------------------|---------------------|
| Client | `stdlib urllib (Recommended)`; `gh api subprocess` | "stdlib urllib (Recommended)" |
| Credential | `Fine-grained PAT, env var (Recommended)`; `gh auth token`; `GitHub App token` | "Fine-grained PAT, env var (Recommended)" |
| CTRL-022 | `repo security_and_analysis (Recommended)`; `vulnerability-alerts endpoints`; `security-advisories` | "repo security_and_analysis (Recommended)" |
| CTRL-042 | `Workflow files via contents (Recommended)`; `code-scanning alerts`; `dependabot alerts` | "Workflow files via contents (Recommended)" |
| Ref moved | `API sha drift (Recommended)`; `Not reachable from default`; `Not applicable, disclosed` | "API sha drift (Recommended)" |
| Tripwire | `Pre-register per module (Recommended)`; `Ask me per module` | "Pre-register per module (Recommended)" |
| Net gate | `Extend it to demo1b (Recommended)`; `Rely on the netblock only` | "Extend it to demo1b (Recommended)" |
| Run mode | `Unattended to close (Recommended)`; `Stop after planning` | "Unattended to close (Recommended)" |

Evidence shown with the questions came from an orchestrator scout of the research files and code:
- the netblock does not cover subprocesses (`tests/aa4_suite_netblock.py:7-11`);
- the vulnerability-alerts endpoints reportedly need Administration: read;
- the EMS-CTRL-042 rule is a workflow-file regex;
- the endpoint mapping is rated LOW confidence.

## Claude's Discretion
- Module names (each pre-registered), the environment variable name, the fetch function's
  signature, the layout of recorded responses, and how rate limits are classified (no retry).

## Deferred Ideas
- The held Phase 28 items; the preflight and consumption record (Phase 31 unless planning places
  them here).
