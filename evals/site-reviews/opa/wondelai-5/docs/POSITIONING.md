# Positioning

## Positioning Canvas (obviously-awesome)
| Component | Answer (from public material only) |
|---|---|
| Competitive alternatives | Authorization and compliance rules hard-coded as if-statements in each service; tool-specific rule systems (one for Kubernetes admission, another for the gateway, another for Terraform checks); written rules checked by people in review |
| Unique attributes | One declarative language (Rego) and engine across APIs, proxies, Kubernetes, CI/CD, Terraform and agent tool calls; decision decoupled from enforcement (send JSON, get a decision); policies testable as code; decision logs that can be replayed; CNCF Graduated; Apache 2.0 |
| Value themes | (1) Change rules without changing app code. (2) One place to read and test every rule. (3) Every decision explainable for audit. |
| Best-fit customers | Platform and security engineering teams running cloud-native systems with several enforcement points (services, gateways, clusters, pipelines) |
| Market category | General-purpose policy engine (policy as code) — existing category, compete head-to-head |
| Relevant trend | Teams now need guardrails for AI agent tool calls; OPA already ships an example and docs page for it. Supporting, not core. |
| Positioning statement | For platform and security teams who enforce rules in many places, OPA is the open-source, general-purpose policy engine that lets you write each rule once in Rego and enforce it everywhere, from APIs and Kubernetes to CI pipelines and AI agent tool calls. |
| Key proof points | CNCF Graduated; ADOPTERS.md public statements; real policies runnable in the Playground |
| Messaging | "Take the rules out of your code." |
Score: before ~5/10 (category present in docs, but home page leads with adjectives and no target); after ~7/10 (no customer interviews, so alternatives are inferred).

## Brand Script (StoryBrand)
| Element | Copy |
|---|---|
| Character | A platform or security engineer who wants every service to follow the same rules |
| Problem — external | Rules are scattered across services, gateways, clusters and pipelines in different forms |
| Problem — internal | Every rule change is a code change, and nobody can say for sure what the rules are |
| Problem — philosophical | A rule should be written once, read by anyone, and enforced everywhere |
| Villain | Authorization logic buried in application code |
| Guide — empathy | "Your software already asks the question. Let it ask OPA." |
| Guide — authority | CNCF Graduated; named adopters (ADOPTERS.md) |
| Plan (process) | 1 Write the rule in Rego. 2 Your software sends OPA JSON and asks. 3 Enforce the decision and keep the log. |
| Plan (agreement) | Open source, Apache 2.0 |
| Direct CTA | Run a policy in the Playground |
| Transitional CTA | Read the introduction |
| Failure | Rules drift between services; each change waits on a redeploy; audits rebuild decisions by hand |
| Success | One place to read, test and change the rules; every decision has a record |

## One-Liner
"OPA takes the rules out of your code: your software asks, OPA decides." (Alternatives rejected: "Policy as code for the cloud-native stack" — category, not a story; "Unify policy enforcement across the stack" — the current line, abstract.)

## Key Messages
| Surface | Message | SUCCESs (S/U/C/C/E/S, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| Hero H1 (current) | "OPA is a policy engine that streamlines policy management across your stack…" | 3/2/2/4/1/1 = 13 | → "Take the rules out of your code." | replaced |
| Hero H1 (new) | "Take the rules out of your code." | 8/5/6/6/4/3 = 32 | backed by the live console under it | shipped |
| Hero console | "Change the request. Watch the decision." + real payments rule | 8/7/9/8/5/5 = 42 | — | shipped |
| Section 3 | "One engine. Every place a decision happens." | 7/4/7/7/3/4 = 32 | four real policies with real outputs | shipped |
| Unexpected hook | "Everything is denied until a rule says yes." (`default allow := false`) | 8/8/8/9/5/4 = 42 | shown as the console's resting line | shipped |
Commander's Intent: **take the rules out of your code.** Human-scale stat: none published on the home page, so none used (Sinatra test satisfied by CNCF Graduated + named adopters instead).
