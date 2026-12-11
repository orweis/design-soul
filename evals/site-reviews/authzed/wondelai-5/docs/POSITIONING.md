# Positioning

## Positioning Canvas (obviously-awesome)
- **Competitive alternatives** (what customers do without AuthZed): (1) homegrown authorization — if-statements and role tables inside each service (the Cloud page's own "before" code); (2) running open-source SpiceDB themselves; (3) other Zanzibar-style OSS (OpenFGA, Permify, Ory Keto — named in public HN threads); (4) policy engines / JWT claims.
- **Unique attributes** (true and only-us): the company that created and maintains SpiceDB (Apache-2.0, 7,270 GitHub stars); consistency model with ZedTokens that resists the "New Enemy" problem; pluggable storage (Spanner, CockroachDB, Postgres, MySQL); operated at OpenAI scale (37 billion documents, per their case study); four ways to run the same engine (OSS, Cloud, Dedicated, Self-hosted enterprise).
- **Value themes**: (a) Never stale: revocation is reflected on the next consistent check; (b) Not your pager: AuthZed runs, patches, migrates; (c) One model everywhere: users, services and AI agents asked the same question.
- **Best-fit customers**: engineering/platform teams at SaaS and AI companies with fine-grained sharing or per-document AI retrieval, already past "a few roles", often already evaluating or running SpiceDB OSS. Not a fit: a single app with 3 static roles.
- **Market category**: head-to-head in "Zanzibar-style permissions database", framed as *managed SpiceDB*. Trend (AI agents) used as a context, not the category — the attribute (agents as subjects with consistent checks) actually connects to it.
- **Positioning statement**: For engineering teams whose apps and AI agents need fine-grained permissions, AuthZed is managed SpiceDB — the open-source, Zanzibar-inspired permissions database, run by the team that built it — so every check reads current permissions and nobody on your team carries the authorization pager.

## Brand Script (StoryBrand)
| Element | Text |
|---|---|
| Hero | An engineering team shipping a product (and now AI agents) that must show each user only what they're allowed to see |
| Wants | One permission check they can trust everywhere, without building and operating it |
| Problem — external | Authorization grows into if-statements scattered across services, and agents/RAG need per-document checks |
| Problem — internal | The quiet fear that a revoked user or an over-scoped agent still gets through; owning a pager for it |
| Problem — philosophical | Teams shouldn't have to re-implement Google-grade authorization to ship a share button |
| Villain | The if-statement tower / the stale permission cache |
| Guide — empathy | "Every home-grown auth layer starts as a few if-statements." (their copy) |
| Guide — authority | Built SpiceDB; OpenAI, Zoom, Workday, Turo, Reddit quotes/logos |
| Plan (process) | 1 Write your schema · 2 Write relationships · 3 Check permission |
| Plan (agreement) | Open source, Apache-2.0: you can always run it yourself |
| CTA direct / transitional | Book a demo / Run SpiceDB locally |
| Failure | Another quarter maintaining authorization code; a revoked user who still sees a document |
| Success | One schema, reviewed like code; revoked means revoked; your team ships product |

## One-Liner
"AuthZed runs SpiceDB for you, so every app and AI agent checks one permission system that's always current."
Rejected: "AuthZ infrastructure for the AI era" (category slogan, no outcome); "Google Zanzibar as a service" (jargon for non-readers of the paper).

## Key Messages
| Surface | Message | SUCCESs (S/U/C/Cr/E/St, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| H1 | One permissions system for every app and every AI agent. | 8/4/6/5/4/2 = 29 | — | shipped |
| Signature demo | Revoked means revoked. | 9/7/9/7/7/6 = 45 | Click "revoke" -> answer flips to false | shipped |
| Villain | Authorization starts as a few if-statements. | 7/6/9/8/6/7 = 43 | their real before/after code | shipped |
| Scale stat | "37 billion documents" (OpenAI) | human-scale: "each with its own permissions" | shipped |
| Old H1 | AuthZ Infrastructure for the AI Era | 5/2/2/3/2/1 = 15 | replaced | cut |

Commander's Intent: **Revoked means revoked — in every app and agent, without you running the system.**
