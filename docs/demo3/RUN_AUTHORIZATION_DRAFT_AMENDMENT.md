**AGENT DRAFT -- NOT ADOPTED.**

This text is a draft prepared by an agent for the GATE-02 checkpoint. It is not part of CLAUDE.md, no answer at GATE-02 applies it, and it authorizes no run. Applying an adopted amendment belongs to a later milestone's opening, append-only.

This request, the draft Scope amendment and the review packet authorize no run. CLAUDE.md Section Scope governs unamended.

Draft id: DEMO3-SCOPE-DRAFT-001

Request record: docs/demo3/RUN_AUTHORIZATION_REQUEST.json sha256 7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0

## Scope amendment -- DEMO-3 one-run request (draft DEMO3-SCOPE-DRAFT-001)

**Would permit, exactly once.** One run of candidate <RUN as ruled> against <TARGET as ruled> at <SHA as ruled>, owner approval evidenced by "<OWNER as ruled>", under "Full profile: 21 controls" and "All six classes".

**Proposed values, not ruled.** Target https://github.com/oscarmackjr-twg/RiskMVP at 42aa362c76980a934fbaa470e603b48c7ef4b0b7. Pinned on 2026-09-27. No agent has checked whether it is still the commit the developer would want. No agent has looked up, resolved, contacted or verified this repository or this commit. A different value given at GATE-02 is recorded verbatim and unverified.

**Endpoints.** Read-only GitHub API access over GET on api.github.com, limited to the built paths of List A: <api_base>/repos/<owner>/<repo>; <api_base>/repos/<owner>/<repo>/commits/<40-hex sha>; <api_base>/repos/<owner>/<repo>/git/trees/<40-hex sha>\?recursive=1; <api_base>/repos/<owner>/<repo>/git/blobs/<40-hex sha>. List A is valid for oscarmackjr-twg/RiskMVP only: the owner and the name are inside every ruled pattern. A target naming another repository is not served by List A and needs transport work that v5.0 does not do.

**Not permitted by this draft.** The sources of List B are NOT BUILT: GITHUB_GRAPHQL_PULL_REQUESTS, GITHUB_REST_BRANCH_PROTECTION, GITHUB_REST_COMMUNITY_PROFILE, GITHUB_REST_DEPENDENCY_GRAPH_SBOM, GITHUB_REST_ENVIRONMENTS, GITHUB_REST_LICENSE, GITHUB_REST_REPOSITORY_METADATA, GITHUB_REST_RULESETS, GITHUB_REST_VULNERABILITY_ALERTS. A run that needed one would need its own transport work and its own wording. Named exception (D38-11): this source needs a method the transport refuses today; ALLOWED_HTTP_METHODS is exactly GET. A future amendment would have to say so explicitly. It is not folded into read-only API access. Whether to allow it is not decided in Phase 38 and is not a gate item.

**Classes.** EMS_APPLICATION_EVIDENCE, EMS_EMS_EVIDENCE, EMS_ORGANIZATIONAL_EVIDENCE, EMS_PLATFORM_EVIDENCE, EMS_REPOSITORY_EVIDENCE, EMS_SERVICE_EVIDENCE. Each of these four controls needs an artifact the developer supplies. (EMS-CTRL-030, EMS-CTRL-052, EMS-CTRL-062, EMS-CTRL-075; SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075.)

**Pre-registered outcome.** live_reachable 0 of 21 (docs/demo3/EXPECTED_COUNTS.json, sha256 ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e) and 0 of 21 (docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json, sha256 8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229). Run A: 21 of 21 controls refused with EMS_NOT_APPLICABLE_RULE_ABSENT; live_reachable 0 of 21. Run B: Not known. The figure after an EMS answer is not known, because Hayes may not assume an EMS value. The pre-registered live_reachable count stays 0 until EMS answers. Hayes sets and assumes no EMS value.

**Bounds.** Carried over from the v4.1 amendment, not newly drafted: No push, merge, workflow dispatch, binding activation, evidence promotion or target mutation. The authorization is consumed by the first run started under it, whatever its outcome. Everything else § Scope forbids stays forbidden, including any second run.

**Expiry.** To be set by the developer.

**Milestone.** To be set by the developer.

**Who would start it.** Carried over from the v4.1 amendment, not newly drafted: The developer runs the agent-prepared command with `! <command>`, supplying the read-only credential in the developer's own environment. No agent holds the credential or starts the run, and no run starts before the blocking go/no-go checkpoint is performed by the developer.

**Build work first.** No live entry exists for the demo3 layer: the Phase 37 entry wires fixture providers only (D37-12), and v5.0 added no network-capable import. Either candidate run needs build work in a later milestone before it could start.
