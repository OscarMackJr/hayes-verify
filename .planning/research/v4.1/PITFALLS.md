# Pitfalls Research — v4.1 DEMO-1B (One-Run Acceptance)

**Domain:** Adding a single live, read-only assessment run to a system built and certified on fixtures only
**Researched:** 2026-09-27
**Confidence:** HIGH for repository-internal mechanisms (read from source and tests below); MEDIUM for
GitHub REST API behavior (WebSearch not used this pass — findings below are derived from this
repository's own prior live-integration lessons (AA4 v1.0/D8) and from the mechanics already built for
the fixture path, not from GitHub's current docs). Flag any GitHub-API-specific numeric claim (rate
limits, pagination defaults) for verification against `https://docs.github.com/en/rest` at build time.

**Scope note.** This file assumes the roadmap's four target features from `PROJECT.md` § Current
Milestone v4.1, in order: (A) W1 diagnosis, fixture-only, ending at a blocking gate; (B) a live
read-only GitHub transport, built and proven on fixtures, never exercised live before the run; (C) a
blocking go/no-go checkpoint, then the one authorized run; (D) DEMO-1 acceptance certification. Phases
continue numbering from 28; this file refers to them as Phase A–D and flags the likely number, to be
fixed by the roadmap itself.

---

## Critical Pitfalls

### Pitfall 1: Burning the single-use authorization on a crash or misconfiguration

**What goes wrong:**
The authorization amendment is explicit and already adopted: "Consumed by the first run started under
it, whatever its outcome" (`27-08-PLAN.md:130`; CLAUDE.md § Scope amendment). If "started" is read too
broadly — e.g. the moment the developer types `! <command>`, before any input validation has run — then
a crash on a typo'd flag, a missing environment variable, or a preflight refusal (bad SHA shape,
unreachable network, expired token) consumes the one authorized run for nothing observed. There is no
second run in this milestone; `AA4-BLUTO-ONE-RUN-002` is the cautionary precedent already in this
repository — expired unused and non-transferable.

**Why it happens:**
The natural instinct is to treat "the developer ran the command" as the bright line, because that is
mechanically easy to detect. But everything up to and including target/profile/SHA/schema validation is
deterministic and re-runnable without touching the network or the target — running it twice produces
identical output. The actual scarce, non-repeatable resource is the live network call to GitHub. Only
that is what the authorization is meant to gate.

**How to avoid:**
Split the run into two mechanically distinguishable phases inside the entry point, mirroring the
existing `demo1a_run_entrypoint._run_pipeline` staged-refusal design (`demo1a_run_entrypoint.py:74-82`,
where a stage refusal short-circuits before later stages run): a **preflight stage** — SHA shape, target
allowlist, profile approval, transport construction, an authenticated but read-only *metadata-only*
check (e.g. a single `GET /repos/{owner}/{repo}` call, if that itself doesn't count as "started" per the
developer's own ruling — this boundary needs an explicit developer ruling, not an agent inference) —
that can fail and be re-run without consuming the authorization; and a **live-acquisition stage** that,
once entered, is the one that consumes it. Write a named, dated **consumption record** the instant the
live-acquisition stage begins (before the first evidence-fetching call), independent of whether the run
later succeeds, fails, or crashes — so a crash mid-run still leaves the record on disk proving the
authorization was consumed. A dry-run/preflight mode that proves everything short of the network (target
resolution, profile approval, schema validity, transport construction, credential presence) and exits
without writing the consumption record is the single highest-leverage thing to build here.

**Warning signs:**
- The plan for Phase C has no line separating "may be re-run freely" from "consumes the authorization."
- The consumption record is written only on successful seal, not at the start of the live-acquisition
  stage — meaning a crash mid-acquisition leaves no record that authorization was spent, and a second
  attempt could look authorized.
- No dry-run/`--preflight` flag exists to rehearse everything except the live call.

**Phase to address:** Phase B (transport build) must expose the preflight/live-acquisition split as a
public seam; Phase C (the go/no-go gate and the run) must write the consumption record. Prevention as a
named executable check to be created there: `test_preflight_mode_performs_no_live_network_call` (assert
under `-p tests.aa4_suite_netblock`, § below) and `test_consumption_record_is_written_before_the_first_live_evidence_call_and_survives_a_mid_run_crash`
(drive a fault after the record is written, before acquisition completes, and assert the record is still
present and dated).

---

### Pitfall 2: Credential leakage into package, logs, provenance, exceptions, or shell history

**What goes wrong:**
The read-only GitHub credential (a PAT or similar) can leak through more channels than "don't print the
token": an unhandled exception's traceback printing a request object `repr()` that embeds the
`Authorization` header; a provenance record that stores the full request (headers included) for
auditability; a rate-limit or 404 error message from an HTTP client that echoes the request URL with a
query-string token; a `!`-prefixed shell command recorded in the developer's own shell history with the
credential inline as an argument; or — the one this repository has already been burned by in spirit —
tests writing recorded HTTP responses to fixtures and forgetting to scrub the request side.

**Why it happens:**
Read-only + single-repository scope feels "safe enough" to be casual about, and most HTTP client
libraries default to verbose exception messages that include the full request for debuggability. Nobody
budgets time to write a redaction layer for a "one-off" run.

**How to avoid:**
The developer already holds the credential and starts the run themselves (start ruling Q4) — no agent
ever holds it, which closes off the largest leakage surface (an agent embedding it in a completion,
a commit, or a transcript). Beyond that: (1) the transport module must never accept the credential as a
plain function argument that could be logged by a caller — inject it the same way `demo1a_repository_evidence_provider`
and `demo1a_platform_evidence_provider` inject their fixture data, as a zero-argument callable/closure
built once on the caller's side (mirrors the "zero-argument seam" purity discipline already proven for
the fixture providers, `demo1a_repository_evidence_provider.py:10-19`); (2) a **redaction wrapper**
around every raised exception and every logged/recorded string, asserting the credential's literal value
never appears; (3) the assessment package writer must never store request headers, only response bodies
and the (header-stripped) request path/method; (4) tell the developer, in the prepared `!` command's own
text, to pass the credential via an environment variable already set in their shell rather than as an
inline CLI argument, so it never lands in shell history verbatim.

**Warning signs:**
- Any function signature in the transport module takes `token: str` or `credential: str` as a plain
  parameter rather than a zero-argument seam.
- The provenance/evidence record schema has a field wide enough to hold a raw request (e.g. an
  unconstrained `request: object`) rather than a narrow, enumerated set of fields.
- The prepared `!` command embeds the token as a literal command-line argument in the text the developer
  is told to run.

**Phase to address:** Phase B (transport build). Prevention as a named executable check:
`test_transport_seam_call_signature_is_zero_argument` (same shape as
`test_every_repository_seam_call_signature_is_zero_argument` already proven for the fixture seam);
`test_no_credential_value_appears_in_any_raised_exception_or_logged_string` (construct the transport
with a known synthetic token, force every distinct failure path — timeout, 404, 401, malformed JSON —
and assert the token string is absent from `str(exc)` and from anything written to the package or
stderr); `test_assessment_package_schema_rejects_a_request_headers_field` (schema constraint,
`additionalProperties: false` on the evidence-record object, with a negative-control test that a header
field is refused).

---

### Pitfall 3: SHA drift — resolving a ref instead of the pinned SHA

**What goes wrong:**
The authorization pins an exact commit: `42aa362c76980a934fbaa470e603b48c7ef4b0b7` against
`https://github.com/oscarmackjr-twg/RiskMVP`. GitHub's REST API happily serves content by branch name,
tag, or a short SHA prefix, and several endpoints (contents, trees, commits) accept a `ref` query
parameter that silently defaults to the default branch if omitted. If the transport's request-building
code constructs a URL with `.../contents/{path}` and forgets the `?ref={sha}` parameter — or passes a
branch name because that's what a helper function's default argument supplies — the run silently
acquires evidence from whatever `RiskMVP`'s `HEAD` happens to be at request time, not the ruled commit.
Because the target could have moved between the developer's ruling and the run (days later), this is not
a hypothetical: it is exactly the class of drift `demo1a_git_reader`'s local fixture reader already
guards against for the git-object path (`TARGET_REF_MOVED`, `demo1a_target_resolution.py:42-43`) but
that guard operates on local git refs, not on an HTTP call — it does not carry over to the live
transport automatically.

**Why it happens:**
GitHub's API is ref-flexible by design (that is the whole point of `?ref=`), and it is easy to write a
convenience helper that takes `ref: str = "main"` as a default, or to build a URL from a path template
that has no `ref` slot at all. Any endpoint whose response cannot be traced back to the exact commit
looks identical, in the response body, to one that resolved correctly.

**How to avoid:**
Every acquisition call must carry the pinned SHA in its request, never a branch or tag name, and the
transport must refuse to construct a request from anything but the target contract's own
`commit_sha` field (mirroring `demo1a_repository_evidence_provider`'s "every read is addressed by
commit" discipline, `demo1a_repository_evidence_provider.py:27-33`, but over HTTP instead of `cat-file`).
Additionally verify **after the fact**, not just before: for GitHub's REST responses that include a
`sha` field (contents, commits, trees), compare the returned `sha` against the pinned SHA and refuse the
read if they disagree — the same "digest recomputation, never trust" posture already proven for local
blobs (`demo1a_repository_evidence_provider.py:49-52`) extended to the API's own returned identity
field. A single centralized `build_request(path, *, commit_sha)` function that is the *only* place a
GitHub URL is assembled, with every call site required to pass `commit_sha` explicitly (no default),
makes "which ref did this call use" auditable by reading one function rather than every call site.

**Warning signs:**
- Any request-building function has a default value for a ref/SHA parameter.
- Any GitHub API path template lacks a `?ref=` (or path-embedded SHA) parameter.
- No post-response check compares a returned `sha` field to the pinned commit.
- Test fixtures for the transport use `"main"` or `"HEAD"` as a stand-in ref anywhere, which normalizes
  the exact failure mode this pitfall is about.

**Phase to address:** Phase B (transport build). Prevention as a named executable check:
`test_every_transport_request_names_the_pinned_commit_sha_not_a_ref` (grep/AST sweep of the transport
module's source for any literal ref-like default, analogous in spirit to the fixture reader's verb
allowlist tests); `test_a_response_whose_sha_field_disagrees_with_the_pinned_commit_is_refused` (build a
synthetic response carrying a different SHA and assert refusal, not a silent accept);
`test_build_request_has_no_default_for_commit_sha` (signature inspection via `inspect.signature`,
asserting the parameter has no default).

---

### Pitfall 4: Partial acquisition mistaken for absence of evidence

**What goes wrong:**
A rate limit (`403`/`429` with `X-RateLimit-Remaining: 0`), a `404` on an endpoint that requires
elevated/admin scope the read-only credential does not have, or a paginated response
(`Link: <...>; rel="next"`) that the transport reads only the first page of, can each look — to
whatever downstream code checks "did we get a record for this control" — identical to "this evidence
genuinely doesn't exist." The evaluator machinery already has a precedence order for this
(`EVIDENCE_UNSUPPORTED > EVIDENCE_MISSING > EVIDENCE_CONFLICTING > EVIDENCE_INSUFFICIENT`,
`demo1a_control_evaluators.py:9`), but that vocabulary was designed and proven entirely against fixture
inputs that never truncate, rate-limit, or partially fail. A live run is the first time these codes have
to distinguish "the provider legitimately found nothing" from "the provider was cut off partway through
looking."

**Why it happens:**
Fixture-based testing cannot exercise this class of failure by construction — a fixture response either
exists or doesn't; it has no concept of "the ninth page of forty didn't come back." The instinct once the
network is live for the first time is to catch the exception broadly and fall through to whatever
"no evidence" path already exists, because that path is already tested and green.

**How to avoid:**
Give partial acquisition its own first-class evidence-record state, distinguishable in the sealed
package from a true `EVIDENCE_MISSING`/`EVIDENCE_UNSUPPORTED` — something like
`ACQUISITION_INCOMPLETE` with the specific cause (`RATE_LIMITED`, `FORBIDDEN_ENDPOINT`,
`PAGINATION_TRUNCATED`) and enough detail (retry-after value, page count observed vs. expected, the
failing endpoint) that a reader of the package can tell the run was cut short rather than that the
target lacks the control's evidence. Never let a caught `HTTPError`/timeout silently fall through into
the same code path as "provider returned an empty result." For pagination specifically: require the
transport to follow `Link: rel="next"` until it is absent, and to record the total pages walked in the
evidence record, so `test_a_paginated_response_is_walked_to_completion` has something concrete to assert
against.

**Warning signs:**
- Any `except Exception:` (or equivalently broad) block in the transport that returns the same shape as
  a legitimate "not found" result.
- No distinct reason code exists in the evidence/result schema for "acquisition was cut short" as
  opposed to "acquisition succeeded and found nothing."
- No code reads or asserts on the `Link` header or a pagination cursor.
- The one live run happens to complete fast/small enough that pagination and rate limiting never
  trigger — meaning this class of bug would ship invisible and only surface on a future, larger target
  this milestone does not authorize.

**Phase to address:** Phase B (transport build), since the schema and reason-code vocabulary must exist
before the live run, not be improvised during it. Prevention as a named executable check:
`test_a_403_rate_limited_response_yields_acquisition_incomplete_not_evidence_missing`,
`test_a_404_on_an_admin_only_endpoint_yields_acquisition_incomplete_not_evidence_missing`,
`test_a_truncated_pagination_walk_yields_acquisition_incomplete_with_pages_observed` — each built from a
synthetic recorded HTTP response (status code, headers) rather than a live call, proving the
distinction is drawn by the transport's own logic and not by hoping the one live run never hits it.

---

### Pitfall 5: Replay non-determinism from live data (timestamps, ETags)

**What goes wrong:**
`ENTRY-02`'s replay contract (`demo1a_run_entrypoint.py:93-100`) re-executes the same pipeline over the
sealed package's own stored `target_contract`/`supported_control_profile` and expects agreement modulo
only the three named volatile pointers (`PACKAGE_VOLATILE_FIELD_POINTERS`, D3). That volatile-field list
was derived entirely against fixture evidence whose `recorded_at_utc` is itself derived from the
contracted commit's committer instant (a fixed, non-volatile value — see
`demo1a_run_entrypoint.py:57-68`). A live GitHub response carries genuinely time-varying fields that
fixtures never had: response `ETag`/`Last-Modified` headers, `X-RateLimit-Reset` timestamps, and,
depending on the endpoint, server-computed fields that can change between two calls to the *same*
commit's data (e.g. cached CDN metadata, or GitHub-side derived statistics that are not part of the
commit object itself). If any of these leak into an evidence record's content (as opposed to being
discarded at acquisition time), then `packages_agree_except_volatile` — which only strips D3's three
pre-registered pointers — will report a real replay as non-reproducing, or worse, silently succeed on a
lenient field comparison that was never checked against a genuinely time-varying live field.

**Why it happens:**
D3's volatile-pointer list is closed over what the fixture path could ever produce. Nothing in that
design anticipated a live HTTP response's own metadata, because DEMO-1A never made one. The instinct once
building the live transport is to record "whatever GitHub returned" into the evidence record for
completeness/provenance — which is exactly how a live-only volatile field gets into the content that
determinism is checked against.

**How to avoid:**
Draw a hard line at acquisition time between (a) the evidence *content* that must be identical on replay
— the actual file bytes / API payload fields that describe the target's state at the pinned commit —
and (b) *transport metadata* — ETags, rate-limit headers, response timestamps — that is never persisted
into the evidence record's content at all, only (optionally) into a separate, explicitly-volatile
provenance sidecar that replay does not compare. Extend D3's pointer set (or its equivalent for the live
package) only if something genuinely commit-derived turns out to vary — and treat any such extension as
requiring the same kind of measured justification D3 itself carries, not an ad hoc addition. Before the
one live run, prove replay determinism using a **recorded** response fixture (capture one real response
once during transport testing, replay against the recorded bytes) rather than assuming byte-for-byte
identity is a HTTP-transport property that "should just work."

**Warning signs:**
- The evidence record schema for the new live provider has an unconstrained field wide enough to hold
  raw response headers.
- No test replays the *same* recorded live-shaped response twice and asserts identical evidence-record
  content.
- The volatile-pointer list is not revisited/re-derived at all when the live transport lands — it is
  simply inherited from the fixture-only D3 decision.

**Phase to address:** Phase B (transport build) for the acquisition-time content/metadata split; Phase C
(the run) is where this gets tested for real, but by then it is too late to fix a design mistake — the
design must be right before the single-use authorization is spent. Prevention as a named executable
check: `test_evidence_record_content_excludes_transport_metadata_fields` (schema/field-set assertion);
`test_replaying_a_recorded_live_response_twice_yields_byte_identical_evidence_records` (drives the
determinism claim against a captured fixture, the same discipline as the existing fixture-replay tests,
before any live network call is authorized).

---

### Pitfall 6: The 21-UNSUPPORTED outcome being reported as acceptance

**What goes wrong:**
Audit W1 already measured, on fixtures, that every real run through this entry point resolves all 21
controls `UNSUPPORTED` at applicability (`v4.0-MILESTONE-AUDIT.md` frontmatter `KL-RESULT-02-UNREACHABLE`
/ `KL-ALL-CONTROLS-UNSUPPORTED`; confirmed again in the v4.1 start rulings as
`KL-ALL-CONTROLS-UNSUPPORTED-IN-THE-FIXTURE-GOLDEN`). The developer's own Q1 ruling is "diagnose first,
then gate" precisely because this is expected to reproduce live, not because the diagnosis is expected to
fix it. If the one live run also resolves `run_status = NO_CONTROL_RESOLVED` / all 21 `UNSUPPORTED`
(`demo1a_control_evaluators.py:121,144`), the temptation — because a package sealed cleanly, no
exception was raised, and the schema validated — is to write it up as "the run succeeded" or "DEMO-1
accepted," conflating *mechanical success* (a well-formed sealed package exists) with *acceptance*
(the developer's ruling that the package meets the charter's acceptance criterion, `CERTIFY-02`/§ Phase
D). A sealed package full of `UNSUPPORTED` results is a legitimate, successful *measurement* of the
target's current unsupportability — it is not, by itself, evidence that DEMO-1's acceptance criterion is
met, and no agent may infer that ruling from a green pipeline.

**Why it happens:**
"No exception, schema valid, package sealed" is a strong, familiar green-light shape from every prior
milestone in this project's history, and it is very easy to write a milestone-closing summary that
reuses that shape's vocabulary ("passed," "succeeded," "complete") for an outcome that is actually
`UNSUPPORTED` everywhere. This project's own retrospective names the general form of this mistake
repeatedly: "a check that cannot fail is indistinguishable from a check that passes" and "nothing failed
is not evidence that a control works" (`RETROSPECTIVE.md`, v1.0 and v2.1 Key Lessons).

**How to avoid:**
Never let the run's own exit code or "sealed: true" marker stand in for the acceptance ruling. Report the
live run's `run_status` and `per_state_counts` verbatim, exactly as measured, in whatever packet is
prepared for Phase D's checkpoint — including if it reads `NO_CONTROL_RESOLVED` / 21 of 21
`UNSUPPORTED`, unsoftened. The acceptance certification checkpoint (Phase D) must be presented with that
number stated plainly, as a `checkpoint:human-verify gate="blocking"` per CLAUDE.md § Human checkpoints:
an agent may prepare the recommendation, but the only valid record of "accepted" is the developer's own
verbatim ruling, and a partial or absent ruling is recorded as not performed, never inferred.

**Warning signs:**
- Any prepared summary uses the word "success," "passed," or "accepted" to describe the run's mechanical
  completion rather than the developer's ruling.
- The acceptance-gate packet reports "package sealed" prominently but doesn't put `run_status` and the
  per-state-counts in the first paragraph a reviewer reads.
- The written milestone-close record cites a mechanical outcome as if it discharged `CERTIFY-02`/the
  DEMO-1 acceptance ruling.

**Phase to address:** Phase A (W1 diagnosis) sets the expectation honestly before the run; Phase D
(acceptance certification) is where the failure mode would actually land if unaddressed. Prevention as a
named executable check/record: a schema constraint that the acceptance-gate packet's template has a
required, unformatted field literally named `run_status_and_per_state_counts` populated by a function
call (not typed prose) from the sealed package, so it cannot be omitted or paraphrased away, plus
`test_acceptance_packet_never_asserts_a_ruling_the_developer_did_not_make` (the general
checkpoint-fabrication guard CLAUDE.md already requires, applied specifically to this gate).

---

### Pitfall 7: Agents starting the run, or touching the network, in tests

**What goes wrong:**
This repository's own network block (`tests/aa4_suite_netblock.py`) is explicitly **opt-in**: "a plain
`./.venv/Scripts/python.exe -m pytest -q` never loads this module as a plugin and never installs the
block" (`aa4_suite_netblock.py:25-31`). Only `pytest -q -p tests.aa4_suite_netblock` installs it, and even
then it blocks only 7 in-process socket entry points — it explicitly does **not** cover the subprocess
channel (a spawned `git`/`gh`/`curl` process opens its own sockets untouched by this block) or
`socket.socket.sendmsg`/direct `_socket.socket` use. A new live-transport test file that is run with a
bare `pytest tests/test_new_live_transport.py` (forgetting `-p tests.aa4_suite_netblock`), or that
happens to reach the network through `subprocess` rather than the in-process `socket` module, walks
straight past this block and can make a real network call from inside what everyone believes is an
offline test suite — and, separately, an agent (rather than the developer) invoking the prepared `!`
command, or any code path that calls it programmatically instead of waiting for the developer's own
shell invocation, would violate the explicit start ruling Q4 ("No agent ever holds the token or starts
the run").

**Why it happens:**
The netblock's opt-in nature is a deliberate, documented design choice (D5-10/TEST-04, so as not to
touch `pyproject.toml`'s `addopts`), but that same design choice means every *new* test file for the live
transport must remember to invoke pytest the non-default way, every time, including from a dispatch
prompt or a CI-like sequence an agent runs unattended. Nothing currently fails loudly if that flag is
forgotten for a specific run — the test would simply attempt (and, in an offline dev sandbox, likely
fail with a connection error rather than a clean refusal) or, worse, in an environment where outbound is
reachable, actually reach the target repository from a "test."

**How to avoid:**
Every test file that imports or exercises the live transport must run only under
`-p tests.aa4_suite_netblock`, and — critically, per the module's own documented limit — every live-HTTP
call in the transport must go through the in-process `socket`-based path this block actually covers
(i.e., a standard-library or common HTTP client that ultimately calls `socket.create_connection`/
`socket.socket.connect`), not through a subprocess-spawned `curl`/`gh` call, which this block explicitly
cannot see. Add the new transport test file to whatever list already documents "run only with
`-p tests.aa4_suite_netblock`" (this pattern already exists for `test_demo1a_run_entrypoint.py`'s own
reproduction line, `demo1a_run_entrypoint.py:102-105`). Separately and independently of tests: mechanize
the "who starts the run" ruling — the entry point itself, not just the developer's discipline, should
refuse to proceed past the live-acquisition stage unless invoked in a way that structurally cannot be an
agent's own tool call (e.g., requiring an interactive TTY confirmation, or a credential the agent
process's own environment never has access to, which is already the plan per Q4: the developer supplies
it "in the developer's own environment").

**Warning signs:**
- A new test file under `tests/test_*live*` or `tests/test_*transport*` has no `-p
  tests.aa4_suite_netblock` requirement documented in its own module docstring or in the command an
  agent is told to run.
- The transport module imports or shells out to a CLI tool (`gh`, `curl`) rather than an in-process HTTP
  client — silently exempting it from the one network block this repository has.
- Any part of the run orchestration is invokable without a human-supplied credential already present in
  the calling environment (i.e., the code itself could construct or fetch the credential).
- `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` (`test_aa4_suite_offline.py:559-591`) has not been updated to
  admit the new transport module by name — meaning either the transport doesn't actually import a
  network-capable module yet (fine, pre-build) or the suite-wide import-confinement gate is currently
  failing closed against it (also fine — it should fail until deliberately sanctioned) or, worst case,
  someone added it without a corresponding entry, in which case the test itself would already be failing
  and this is caught mechanically. Watch for anyone "fixing" that failure by weakening the assertion
  rather than sanctioning the specific import.

**Phase to address:** Phase B (transport build) for both the test-invocation discipline and the
sanctioned-import entry; Phase C (the run) for the structural "no agent can start this" property.
Prevention as a named executable check: extend `test_suite_wide_network_capable_imports_are_confined`'s
sanctioned mapping to name the new transport module exactly (a deliberate, reviewed addition — the test
already fails closed against anything not named there); add
`test_live_transport_test_module_is_only_ever_invoked_with_netblock_loaded` (a meta-test reading the
transport test file's own docstring/CI command and asserting the `-p tests.aa4_suite_netblock` flag is
present verbatim, mirroring `test_the_netblock_docstring_names_its_own_target_count`'s self-checking
style); `test_run_entrypoint_refuses_to_reach_the_live_acquisition_stage_without_an_externally_supplied_credential`.

---

### Pitfall 8: Accidental writes to the target (any non-GET verb)

**What goes wrong:**
The authorization is explicit: "Read-only GitHub API access to that repository only" (CLAUDE.md § Scope
amendment). GitHub's REST API is verb-addressed (`GET`/`POST`/`PATCH`/`PUT`/`DELETE`), and a single wrong
call — a client library's convenience method that defaults to `POST` for a "search" or "compare" style
endpoint, an accidental call to an endpoint that *creates* something as a side effect of "checking" it
(e.g., triggering a webhook delivery test, creating a check-run, or — the closest local analog already
named in this repository's own scope language — "workflow dispatch"), or simply a bug where a request
object's method field isn't set and the client library's default is not `GET` — would be an
unauthorized, unrecoverable write to a real external repository the developer does not solely operate
day-to-day tooling against. This is exactly the class of action CLAUDE.md § Scope and the amendment both
name by exclusion: "No push, merge, workflow dispatch, binding activation, evidence promotion or target
mutation."

**Why it happens:**
The existing local git-object reader's read-only guarantee comes from a hand-maintained verb allowlist
(`demo1a_git_reader.ALLOWED_GIT_VERBS`, pinned to exactly `{cat-file, rev-parse, for-each-ref,
merge-base}` and enforced by tests) — that pattern must be *rebuilt from scratch* for HTTP, because
"only call `cat-file`-equivalent verbs" doesn't translate automatically to "only ever issue `GET`
requests" unless someone deliberately builds the analogous allowlist. It is easy to build a transport
around a generic HTTP client and never add the equivalent constraint, trusting instead that "the code
only calls GET-shaped functions" without a check.

**How to avoid:**
Build the exact same discipline the git reader already proves out, ported to HTTP: a single, named
verb allowlist constant (e.g. `ALLOWED_HTTP_METHODS: Final = frozenset({"GET"})`) that every request
construction path is checked against before the request is sent — not just documented, *enforced* at the
call site, so that a caller attempting to construct a `POST` raises before any bytes leave the process.
Wrap whatever HTTP client is chosen in a thin adapter that is the *only* place a request is issued, and
assert, in the adapter itself, that the method is a member of the allowlist. Never call a
convenience/helper method on the underlying HTTP library whose default verb is anything but `GET`
without explicitly passing `method="GET"`.

**Warning signs:**
- Any request call site does not explicitly pass `method="GET"` (relying on a library default).
- The transport module can construct a request from more than one function/class (multiple call sites
  means multiple places the constraint could be missed).
- No test drives a `POST`/`PUT`/`PATCH`/`DELETE` attempt through the adapter and asserts it is refused
  before any socket is touched.
- Any endpoint used has a documented side effect beyond returning data (check GitHub's own docs per
  endpoint — some `GET`-verb endpoints still have side effects, e.g. marking a notification read; this
  needs an explicit per-endpoint review, not just a verb check).

**Phase to address:** Phase B (transport build). Prevention as a named executable check:
`test_the_http_verb_allowlist_is_pinned_to_exactly_get` (structural constraint, `==` comparison, mirrors
`ALLOWED_GIT_VERBS`'s own pinning tests); `test_a_non_get_request_is_refused_before_any_socket_is_opened`
(construct the adapter, attempt each of `POST`/`PUT`/`PATCH`/`DELETE`, assert refusal under
`-p tests.aa4_suite_netblock` so that even a bug in the refusal logic could not reach a real socket
during this specific test); `test_every_endpoint_used_by_this_run_is_documented_as_side_effect_free_for_get`
(a written, per-endpoint citation to GitHub's own docs, reviewed by the developer at the go/no-go gate,
not an agent's assumption).

---

### Pitfall 9: The package being committed or promoted

**What goes wrong:**
`evidence/` is already `.gitignore`d at the repository root (confirmed: `.gitignore:12`), and
`RUN_OUTPUT_ROOT` is `evidence/demo1a_runs/` under `REPOSITORY_ROOT`
(`demo1a_run_entrypoint.py:24-27`) — "D4's gitignored run-output root, off the credential sweep." That
closes the most obvious leakage path (`git add`/`git commit` silently picking it up), but two other
promotion paths remain open: (a) a `git add -f`/explicit path override that bypasses `.gitignore`
deliberately or by habit (this repository's own history shows agents reaching for banned git verbs under
pressure — "Executors reach for forbidden git undo," MEMORY.md — the same reflex could reach for
`git add -f` on a real deliverable that "feels" like it should be committed); and (b) **evidence
promotion** in the non-git sense the charter explicitly forbids — copying the package's contents, or
citing it as authoritative, into any tracked artifact (a certification record, a milestone summary, a
requirements-completed field) in a way that gives fixture-tier trust to live-run data, which is exactly
what "Evidence promotion, including carrying fixture evidence into DEMO-1B" and "the package being
committed or promoted" are guarding against from the other direction — carrying *live* evidence back
*into* the tracked, certified fixture record.

**Why it happens:**
"One local, non-promoted assessment package" (CLAUDE.md § Scope amendment) is an unusual instruction for
this project's own habits: every other milestone's deliverable *is* the tracked commit. The instinct to
treat a sealed package as "the deliverable" and therefore something that belongs in the tracked history
is exactly backwards here, and nothing about the package's own schema or the entry point's own behavior
prevents someone from manually `git add -f`-ing it, or from pasting its `run_status`/`per_state_counts`
into a tracked markdown file as if that made them certified findings.

**How to avoid:**
Verify, as part of Phase C's own go/no-go and closing checks, that `evidence/` really is ignored
(`git check-ignore -v evidence/demo1a_runs/` — or the equivalent from Python, since bare `git` invocation
here must go through the interpreter binding discipline for any Python-side check) and that no commit in
the run's own session added anything under `evidence/` with `-f`. For the "promoted into a tracked
document" failure mode: any tracked document that quotes numbers *from* the live run must cite the exact
package path and `run_id` as its source, and must be reviewed at the acceptance gate (Phase D) as a
distinct question from "is the run package itself acceptable" — never silently absorbed into
`REQUIREMENTS.md`/`ROADMAP.md` prose as if it were as durable as a certified fixture record.

**Warning signs:**
- `git status --porcelain` after the run shows anything under `evidence/` as staged or tracked (it
  should show nothing at all, ignored paths do not appear).
- Any commit message or diff in the session touches `evidence/demo1a_runs/`.
- A tracked markdown file (README, ROADMAP, REQUIREMENTS, a milestone summary) contains a specific
  numeric claim (a control count, a `run_status` value) with no citation back to the package path and
  `run_id`.

**Phase to address:** Phase C (the run itself) for the immediate commit check; Phase D (acceptance
certification) for the "was anything promoted into tracked prose" review. Prevention as a named
executable/command check: `git check-ignore -v evidence/demo1a_runs/<run_id>/package.json` exits 0 (the
named command a reader can run); a post-run session audit,
`test_no_tracked_file_changed_under_evidence_after_the_run` (compare `git diff --stat HEAD` before and
after the run, asserting the diff touches nothing under `evidence/`); and, for the promotion-into-prose
failure mode, a manual developer check item at the Phase D checkpoint naming every tracked file edited
during or after the run and requiring each live-run-derived number in it to carry a citation.

---

## Technical Debt Patterns

| Shortcut | Immediate Benefit | Long-term Cost | When Acceptable |
|----------|-------------------|-----------------|-----------------|
| Skip the preflight/live-acquisition split; treat "developer typed `!`" as the sole consumption boundary | Simpler entry-point logic, less to build before the run | A crash on a typo burns the only authorized run with nothing observed (Pitfall 1) | Never — this milestone has no second run to fall back on |
| Reuse the fixture-path's evidence schema unchanged for live evidence, without a distinct `ACQUISITION_INCOMPLETE` state | Faster to reach the run | A rate limit or truncated pagination silently reads as "no evidence" (Pitfall 4), corrupting the one measurement this milestone produces | Never for the live path; acceptable only for fixtures, which cannot produce partial acquisition |
| Skip building an HTTP verb allowlist because "the client library defaults to GET anyway" | Less code to write and test | One convenience-method call with a non-GET default is an unauthorized target mutation (Pitfall 8) | Never — this is exactly the class of claim CLAUDE.md's threat-model rule forbids without a named enforcing check |
| Let the transport log full request/response objects "for debugging," to be cleaned up before the real run | Faster iteration while building Phase B | Debug logging habits survive into the live run and leak the credential (Pitfall 2) | Only if the debug logging path is provably unreachable in the live-acquisition code path, and a test proves that |
| Treat W1's fixture-measured UNSUPPORTED-everywhere finding as fully explaining the live outcome in advance, and skip re-checking after the run | Saves a review step | Silently converts a real, if unwelcome, live measurement into an assumed one — exactly the "plan-time document treated as a measurement" failure this project's own retrospective names repeatedly | Never; Q1's own ruling is "diagnose first, then gate," which presumes the live run is still measured, not predicted |

## Integration Gotchas

| Integration | Common Mistake | Correct Approach |
|-------------|-----------------|-------------------|
| GitHub REST content/commit endpoints | Omitting `?ref=` or relying on a default branch | Every request explicitly carries the pinned commit SHA; centralize request building in one function with no default for the SHA parameter (Pitfall 3) |
| GitHub REST pagination (`Link` header) | Reading only the first page and treating it as complete | Follow `Link: rel="next"` to exhaustion; record pages walked in the evidence record (Pitfall 4) |
| GitHub REST rate limiting (`403`/`429`, `X-RateLimit-*` headers) | Treating a rate-limited response the same as an empty/absent result | Distinguish `ACQUISITION_INCOMPLETE`/`RATE_LIMITED` from `EVIDENCE_MISSING` in the schema (Pitfall 4) |
| GitHub REST endpoints requiring elevated scope | A `404` from an endpoint the read-only credential can't see, read as "control not present" | Distinguish `FORBIDDEN_ENDPOINT`/scope-insufficient from genuine absence; disclose as a known limitation, matching Q2's "leave the four seamless classes UNSUPPORTED, disclosed" precedent |
| Read-only credential provisioning | Passing the token as a CLI argument in the prepared `!` command | Prepare a command that reads the token from an environment variable already set in the developer's own shell (Pitfall 2) |
| Replay of a live-derived package | Reusing the fixture path's volatile-pointer list unchanged | Re-derive which fields are genuinely volatile for a live response before the run, and prove replay determinism against a recorded fixture first (Pitfall 5) |

## Security Mistakes

| Mistake | Risk | Prevention |
|---------|------|------------|
| Accepting the credential as a plain string argument anywhere in the transport's public API | Any caller, log statement, or debugger session can expose it | Zero-argument seam injection, mirroring the fixture providers' own proven pattern (Pitfall 2) |
| Broad `except Exception` around HTTP calls that re-raises or logs the caught exception's default `str()` | Many HTTP client exceptions embed the request (and its headers) in their default message | Wrap every raised exception in a redaction layer before it can be logged, recorded, or surfaced to the package (Pitfall 2) |
| No verb allowlist enforced at the HTTP adapter layer | A single wrong call becomes an unauthorized write to a real, developer-owned-but-still-real external repository | Pin and enforce `ALLOWED_HTTP_METHODS == {"GET"}` at the one call site (Pitfall 8) |
| Treating "read-only" as a property of the credential's *scope* alone, without an in-process verb check | A misconfigured or overscoped token would still let a bug reach a mutating endpoint | Defense in depth: minimal token scope *and* an enforced verb allowlist *and* a per-endpoint side-effect review (Pitfall 8) |
| No test proves the netblock plugin actually covers the live transport module's own import path | An agent runs a "test" that reaches the real network because the block only patches in-process `socket`, not a subprocess-based client | Build the transport on an in-process HTTP client (not a shelled-out CLI) and add it to the sanctioned-imports list deliberately, with the netblock's coverage re-verified against it (Pitfall 7) |

## UX Pitfalls

| Pitfall | User Impact | Better Approach |
|---------|-------------|-------------------|
| The go/no-go checkpoint packet buries the W1 all-UNSUPPORTED expectation in a footnote | Developer approves the run without registering that the live result is very likely to reproduce 21/21 UNSUPPORTED, and is later surprised or misreads a null result as a bug | State the expected outcome plainly, in the first paragraph the developer reads, sourced from the W1 diagnosis (Pitfall 6) |
| The prepared `! <command>` is long, multi-flag, and easy to mistype | A typo consumes the authorization on a preflight failure if the preflight/live-acquisition split isn't built (Pitfall 1) | Make the command short, and make everything short of the live call safely re-runnable |
| The acceptance-gate packet reports mechanical success ("sealed: true", exit 0) without foregrounding `run_status` | Developer's ruling risks anchoring on "it worked" rather than on the actual measured outcome | Put `run_status` and `per_state_counts` ahead of any success/failure framing, unformatted, pulled by function call not typed prose (Pitfall 6) |

## "Looks Done But Isn't" Checklist

- [ ] **"No network in tests"**: Often missing — the netblock's own documented limit that it does not
      cover a subprocess-spawned client. Verify the new transport module is *not* invoked via
      `subprocess`/shelling out, and that its own test file is only ever run with
      `-p tests.aa4_suite_netblock` (Pitfall 7).
- [ ] **"Read-only by design"**: Often missing an *enforced* verb allowlist — a docstring claiming
      "this module only ever calls GET" is a claim, not a control, per CLAUDE.md's own rule. Verify a
      named test drives a non-GET attempt and asserts refusal (Pitfall 8).
- [ ] **"Proven on fixtures"**: Often missing proof that the fixture proof generalizes to a live
      response's actual shape (headers, pagination, rate-limit fields fixtures never carried). Verify at
      least one recorded-real-response fixture, captured once and replayed, exists before the live run
      is authorized to proceed (Pitfalls 4, 5).
- [ ] **"Import-closure/purity proven"**: Often missing coverage of an injected `Path`-like or
      closure-captured credential — this repository's own docstring names the exact gap: "`assert_pure`'s
      import-closure check does not detect an injected `Path` read" (`demo1a_repository_evidence_provider.py:13-19`,
      "probe R1"). The live transport's credential-holding seam needs the same zero-argument-call-signature
      proof the fixture seams already have, not just an import-allowlist pass (Pitfall 2).
- [ ] **"Single-use, consumed on start"**: Often missing a *written, dated record* of consumption that
      survives a crash — "the developer ran the command" is not itself evidence if the process died
      before writing anything. Verify the consumption record is written at the start of the
      live-acquisition stage, not only at successful seal (Pitfall 1).
- [ ] **"Package sealed, run complete"**: Often conflated with "DEMO-1 accepted." Verify the acceptance
      gate is a distinct, blocking, developer-only checkpoint that is never inferred from a green
      pipeline (Pitfall 6).

## Recovery Strategies

| Pitfall | Recovery Cost | Recovery Steps |
|---------|----------------|------------------|
| Authorization consumed by a crash before any real acquisition happened | HIGH | None available inside this milestone — no second run is authorized. The only path forward is a fresh developer ruling issuing a new authorization in a future milestone, exactly as `AA4-BLUTO-ONE-RUN-002`'s expiry was handled: record the fact honestly, do not retry, do not treat a differently-worded invocation as "not really the same run." |
| Credential leaked into a log, exception, or committed file | HIGH | Rotate the credential immediately (developer action, outside this repository); if it landed in a tracked file, that file's history is permanently compromised — do not attempt to scrub git history under this project's protected-worktree constraint (no `git reset`/`filter` operations authorized); disclose the leak and its scope in writing. |
| SHA drift detected after the run (evidence acquired from the wrong ref) | HIGH | Treat the run as having consumed the authorization without producing valid evidence; do not attempt a second live call under the same authorization (it is already spent); disclose the package as invalid for its stated purpose and record why. |
| Partial acquisition discovered after the package was already sealed and presented at the acceptance gate | MEDIUM | Re-open the acceptance gate with the corrected `ACQUISITION_INCOMPLETE` framing before any ruling is recorded; do not let a prior informal "looks fine" reaction stand in for the ruling once the correction is known. |
| A live-derived number was pasted into a tracked document without citation | LOW | Amend the document forward with a dated correction adding the citation (this project's own established pattern — "amend forward, never edit history," `RETROSPECTIVE.md` v2.1) rather than editing the original prose away. |
| `evidence/demo1a_runs/` accidentally staged with `git add -f` | LOW | Unstage it (`git restore --staged`, or the project's own preferred non-destructive unstage) before any commit; if already committed, this is a protected-worktree violation requiring a developer-directed remediation, not an agent's own `git reset`. |

## Pitfall-to-Phase Mapping

| Pitfall | Prevention Phase | Verification |
|---------|-------------------|-----------------|
| 1. Authorization burned by crash/misconfiguration | Phase B (transport) builds the split; Phase C (run) writes the record | `test_preflight_mode_performs_no_live_network_call`; `test_consumption_record_is_written_before_the_first_live_evidence_call_and_survives_a_mid_run_crash` |
| 2. Credential leakage | Phase B | `test_transport_seam_call_signature_is_zero_argument`; `test_no_credential_value_appears_in_any_raised_exception_or_logged_string`; `test_assessment_package_schema_rejects_a_request_headers_field` |
| 3. SHA drift / ref resolution | Phase B | `test_every_transport_request_names_the_pinned_commit_sha_not_a_ref`; `test_a_response_whose_sha_field_disagrees_with_the_pinned_commit_is_refused`; `test_build_request_has_no_default_for_commit_sha` |
| 4. Partial acquisition mistaken for absence | Phase B | `test_a_403_rate_limited_response_yields_acquisition_incomplete_not_evidence_missing`; `test_a_404_on_an_admin_only_endpoint_yields_acquisition_incomplete_not_evidence_missing`; `test_a_truncated_pagination_walk_yields_acquisition_incomplete_with_pages_observed` |
| 5. Replay non-determinism from live data | Phase B | `test_evidence_record_content_excludes_transport_metadata_fields`; `test_replaying_a_recorded_live_response_twice_yields_byte_identical_evidence_records` |
| 6. 21-UNSUPPORTED reported as acceptance | Phase A (sets expectation); Phase D (gate) | Required, function-populated `run_status_and_per_state_counts` field in the acceptance packet; `test_acceptance_packet_never_asserts_a_ruling_the_developer_did_not_make` |
| 7. Agents/tests touching the network | Phase B | Sanctioned-imports entry in `test_suite_wide_network_capable_imports_are_confined`; `test_live_transport_test_module_is_only_ever_invoked_with_netblock_loaded`; `test_run_entrypoint_refuses_to_reach_the_live_acquisition_stage_without_an_externally_supplied_credential` |
| 8. Accidental non-GET writes to the target | Phase B | `test_the_http_verb_allowlist_is_pinned_to_exactly_get`; `test_a_non_get_request_is_refused_before_any_socket_is_opened`; `test_every_endpoint_used_by_this_run_is_documented_as_side_effect_free_for_get` |
| 9. Package committed or promoted | Phase C (run); Phase D (gate review) | `git check-ignore -v evidence/demo1a_runs/<run_id>/package.json` exits 0; `test_no_tracked_file_changed_under_evidence_after_the_run`; a named developer checklist item at the Phase D checkpoint for citation of any live-derived number in tracked prose |

## Sources

- `.planning/PROJECT.md` § Current Milestone v4.1 (target features, scope amendment binding)
- `CLAUDE.md` § Threat models, § Human checkpoints, § Critical anti-patterns, § Scope amendment —
  v4.1 DEMO-1B one-run acceptance
- `.planning/v4.1-MILESTONE-START-RULINGS.md` (Q1–Q5 verbatim rulings; W1/four-classes/expiry/who-starts)
- `.planning/v4.0-MILESTONE-AUDIT.md` (W1–W5 disclosed integration warnings; nyquist partial phases)
- `.planning/RETROSPECTIVE.md` (cross-milestone lessons: "a check that cannot fail is indistinguishable
  from a check that passes"; "nothing failed is not evidence a control works"; "a digest over shared
  files cannot survive honest bookkeeping"; ground-truth pre-registration; amend-forward discipline)
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` (verbatim
  AUTHZ/SCOPE rulings; "consumed by the first run started under it, whatever its outcome")
- `.planning/phases/27-certification-the-closing-review-gate/27-08-PLAN.md:130` (authorization wording)
- `src/hayes_verify/demo1a_repository_evidence_provider.py` (zero-argument seam discipline; digest
  recomputation-never-trust; "probe R1" import-closure limit; verb-allowlist positioning)
- `src/hayes_verify/demo1a_readonly_proof.py` (layered proof-by-absence discipline; reflog identity
  scrubbing as a credential/PII-adjacent precedent)
- `src/hayes_verify/demo1a_target_resolution.py` (`TARGET_SHA_TOO_SHORT`, `TARGET_REF_MOVED`,
  `TARGET_OBJECT_MISSING` — the local-git analog of the SHA-drift problem, not yet ported to HTTP)
- `src/hayes_verify/demo1a_run_entrypoint.py` (staged-refusal composition; `RUN_OUTPUT_ROOT`;
  `PACKAGE_ALREADY_SEALED`; `EXIT_SEAL_REFUSED`/`EXIT_RUN_CLOCK_REFUSED`; replay contract, D3 volatile
  pointers)
- `src/hayes_verify/demo1a_control_evaluators.py` (`STOP_OUTCOME = "UNSUPPORTED"`, `NO_CONTROL_RESOLVED`,
  evidence-state precedence order)
- `tests/aa4_suite_netblock.py` (opt-in-only network block; explicit non-coverage of the subprocess
  channel and of `sendmsg`/direct `_socket.socket` use)
- `tests/test_aa4_suite_offline.py` (`test_suite_wide_network_capable_imports_are_confined`, the
  sanctioned-exceptions allowlist pattern that any live transport module must be deliberately added to)
- `.gitignore:9,11,12` (`.pytest-temp/`, `generated/`, `evidence/` — confirms the run-output root is
  already outside the credential sweep and outside ordinary `git add`)
- Memory notes on this project's own governance-failure history (relayed-checkpoint poisoning-flag
  false positives; executors reaching for forbidden git verbs under pressure; verifiers probing values
  not missing fields; subset verification hiding regressions) — used to ground Pitfalls 1, 6, 7, 9 in
  documented prior incidents rather than generic advice.

---
*Pitfalls research for: adding a single-use live read-only assessment run to hayes-verify (v4.1 DEMO-1B)*
*Researched: 2026-09-27*
