# Phase 89: Server & Preparation Screens - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md. This log keeps the alternatives that were considered.

**Date:** 2026-12-17
**Phase:** 89-server-preparation-screens
**Areas discussed:** Carried Ph 88 findings, Token and Host check, Target/Classification, Start request behaviour,
plus follow-ups on Port, JS and A11y

**Relay path.** The orchestrator asked every question in the main session through its own `AskUserQuestion`, with
`multiSelect` false except for the area selection. No subagent sat between any question and its answer.
"(Recommended)" marks the orchestrator's recommendation.

---

## Area selection

The developer selected all four areas offered: Carried Ph 88 findings, Token and Host check, Target/Classification,
and Start request behaviour.

## Carried Ph 88 findings

| Option | Description | Selected |
|--------|-------------|----------|
| Fix core items first (Recommended) | A first plan, before the adapter, fixes WR-02, WR-03, WR-04, IN-01, IN-02, IN-03, G2W-01/02 and G2I-01/02. IN-04 and G2I-03 stay carried to the Phase 91 suite. | ✓ |
| Only adapter-facing ones | Fix WR-02, WR-04 and IN-03. The rest stays carried to Phase 91. | |
| Carry all to milestone close | Phase 89 builds the server only. | |

**User's choice:** Fix core items first (Recommended)

## Token and Host check

| Option | Description | Selected |
|--------|-------------|----------|
| URL once, then cookie (Recommended) | Launch prints a URL with ?token=. The first request sets an HttpOnly SameSite=Strict cookie and redirects to strip the token. Host must be 127.0.0.1:<port> or localhost:<port>, exactly. | ✓ |
| Token on every form and link | No cookie. The token rides in every link and hidden field. | |
| URL once, then cookie, 127.0.0.1 only | As the first option, but localhost is refused. | |

**User's choice:** URL once, then cookie (Recommended)

## Target/Classification

| Option | Description | Selected |
|--------|-------------|----------|
| Shape check + notice (Recommended) | Validate target and commit against the request patterns, show the package kind, and add a prominent fixture-corpus notice. Claims nothing about the target. | ✓ |
| Target entry only | Capture the target with the notice. No package kind. | |
| Corpus choice as classification | Move the clean/mismatch choice onto this screen. | |

**User's choice:** Shape check + notice (Recommended)

## Start request behaviour

| Option | Description | Selected |
|--------|-------------|----------|
| Blocking, then redirect (Recommended) | POST Start runs under the single-flight lock, then 303 to a minimal result page. Busy refusal meanwhile. No polling or JS. | ✓ |
| Background thread + poll | Returns at once; a status page polls. Overlaps Phase 90. | |

**User's choice:** Blocking, then redirect (Recommended)

## Port (follow-up)

| Option | Description | Selected |
|--------|-------------|----------|
| --port flag, default 0 (Recommended) | The OS picks a free port, and the printed URL shows it. | ✓ |
| Fixed default port | A fixed default, overridable. It can clash. | |

**User's choice:** --port flag, default 0 (Recommended)

## JS (follow-up)

| Option | Description | Selected |
|--------|-------------|----------|
| No JS, strict CSP (Recommended) | Plain forms with CSP default-src 'none', X-Frame-Options DENY and no-store caching. A test asserts the headers. | ✓ |
| Small inline JS allowed | Needs a CSP nonce or hash. | |

**User's choice:** No JS, strict CSP (Recommended)

## A11y (follow-up)

| Option | Description | Selected |
|--------|-------------|----------|
| Structural checks automated (Recommended) | lang, title, one h1, labelled inputs, field errors as text. The browser, keyboard and contrast are judged at the Phase 91 checkpoint. | ✓ |
| All left to Phase 91 | No accessibility tests in Phase 89. | |

**User's choice:** Structural checks automated (Recommended)

## Close

The developer selected "I'm ready for context".

## Claude's Discretion

These are agent picks under Q8:
- module names and split;
- the route table;
- the stylesheet route;
- plan order after the fix plan;
- test file names and shard placement;
- the cookie name and token length;
- the adapter's refusal codes;
- whether CR88-IN-03 is fixed by a distinct detail or by cleanup;
- where the access log goes (stderr, never stdout).

## Deferred Ideas

- Run Status polling and the inspection screens go to Phase 90.
- Real-browser checks go to Phase 91.
- CR88-IN-04 goes to the Phase 91 suite. G2I-03 goes to the v8.0 close.
- A run-service envelope seam is out of scope under OQ-1.
