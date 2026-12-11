# Positioning (obviously-awesome, then StoryBrand, then Made to Stick)

## Positioning Canvas
| Component | Answer (as owner, from public material) |
|---|---|
| Competitive alternatives | 1) Role checks hand-written in each service + a roles table. 2) Policy engines (rule-based, e.g. Rego/Cedar style). 3) Closed hosted authorization services. 4) Do nothing until the first sharing feature. |
| Unique attributes | Zanzibar-style relationship engine; readable modeling DSL with Playground, CLI tests, VS Code/IntelliJ extensions; one API for Check, ListObjects, ListUsers; open source, Apache-2.0, CNCF incubating, RFC governance; runs as server or Go library; Postgres/MySQL/SQLite. |
| Value themes | (a) Permissions you can read and change in one place, not scattered through code. (b) One question from every service, one answer. (c) No vendor owns your authorization. |
| Best-fit customers | Backend/platform engineers at SaaS teams adding sharing, orgs, folders, multi-tenancy, or agent/RAG access, already past a simple role column. Not a fit: single app with 2 roles. |
| Market category | Subcategory: open-source, Zanzibar-style (relationship-based) authorization. |
| Relevant trends | AI agents and RAG need per-document access checks (OpenFGA docs now have agent, RAG, MCP guides). |
| Positioning statement | For engineers whose permissions have outgrown a role column, OpenFGA is the open-source, Zanzibar-style authorization engine that turns who-can-do-what into a readable model every service can ask in one call. |
| Proof points | CNCF incubating; Apache-2.0; adopters on openfga.dev (Canonical, Docker, Grafana, Okta, Auth0, Sourcegraph, Supabase, Headspace, SigNoz, Zuplo, Read AI, Agicap); SDKs in 5 languages. |

## Brand Script (StoryBrand)
- Character: an engineer who wants permissions that are correct and easy to change.
- Problem — external: access rules scattered across services and SQL joins. Internal: dread of touching permission code, fear of leaking a document. Philosophical: who can see what should be written down, not buried. Villain: the `if user.role == ...` copied into every service.
- Guide: OpenFGA. Empathy: "ReBAC can feel odd at first; we'll walk you through it." Authority: CNCF project, built on Google's Zanzibar ideas, adopters.
- Plan (process): 1 Model your types and relations · 2 Write relationship tuples · 3 Ask Check from any service. Agreement: open source, Apache-2.0, run it anywhere.
- CTA: Direct "Get started" · Transitional "Copy the Docker command" / "Learn modeling".
- Failure: each new sharing feature means another rewrite and another audit nobody can do.
- Success: one model your whole team can read; a new rule is a change to the model, not a hunt through services.

## One-Liner
"OpenFGA helps engineers who are tired of permission checks scattered through their code write who-can-do-what as one readable model, so every service can ask a single question and get the same answer."
Cocktail version (chosen): "Write your permissions down once. Every service asks one question."

## Key Messages
| Surface | Message | SUCCESs (S/U/C/Cr/E/St, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| Old hero | "Fine-Grained Authorization" + "open-source authorization solution that allows developers to build granular access control" | 3/2/2/5/1/1 = 14 | -> new hero | replaced |
| H1 | "Permissions you can read." | 8/6/5/5/5/2 | paired with live Check | built |
| Hero demo | "Can anne view new-roadmap? Yes, because she can view the planning folder it lives in." | 8/7/9/8/5/7 = 44 | the signature | built |
| Plan | Model -> Tuples -> Check | 8/3/8/7/3/4 | real DSL code | built |
| Fit | "Roles, relationships and attributes in one model" | 6/4/5/6/2/1 | link to modeling guides | built |
| Stakes | "Without it: one more `if` in every service" | 7/5/7/6/6/4 | | built |

Commander's Intent: Write permissions down once; every service asks one question.
Human-scale stat: none invented. The project's only performance statement ("designed to answer check calls in milliseconds") is quoted as theirs.
