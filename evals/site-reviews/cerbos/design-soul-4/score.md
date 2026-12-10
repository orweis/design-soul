# Score: Cerbos (cerbos.dev home page)

Opens with: a promise (with the product's own decision shown working beside it)
Body: story with a list inside
Scope: rebuild
Copy: may be rewritten (but every claim and quotation is the site's own, from the True list)

## 1. Look

`look.js` on https://www.cerbos.dev, 2026-12-10: page is 12,897 px tall, 13 frames, value range 0.06 (white all the way, one pale-yellow wash at the end), density range 0.18, section height variation 0.38, 12 lists with a rule on every row (109 ruled rows), 5 boxes per screen, centred headline, one family (Poppins). Phone header 114 px. The page is a sequence of centred heading + grid-of-cards sections; the only thing that moves is the yellow mascot, which appears in the hero, the use-case shield, the "Why Cerbos" diagram and the comparison table.

### Material (ten facts, no adjectives)

1. Cerbos PDP is an open-source policy decision point: it evaluates a request against policies and returns a decision (docs index).
2. A check request names a principal (id, roles, attributes), a resource (kind, id, attributes) and the actions asked for; the answer is `EFFECT_ALLOW` or `EFFECT_DENY` per action (API docs, CheckResources example: alice / leave_request XX125 / `view:public` allowed, `approve` denied).
3. Each answer can carry the policy that matched it: `matchedPolicy: resource.leave_request.v20210210/acme.corp` (API docs).
4. Policies are YAML files: `resourcePolicy`, `resource: "album:object"`, `rules:` with `actions`, `effect`, `roles`, `condition: match: expr:` (resource policy docs).
5. A "plan" call answers the other question: which resources may this principal act on; it returns a filter condition such as `request.resource.attr.status == "PENDING_APPROVAL"` (API docs, PlanResources).
6. The platform is four parts that can be adopted separately: Hub (policy administration), Synapse (enrichment), PDP (decision), PEP SDKs (enforcement) in JavaScript, Go, Python, Java, .NET, Rust, PHP, Ruby (docs index).
7. The site states "< 1 ms decision time" and that the PDP is stateless and scales horizontally (home page).
8. Every decision is logged: who, what, when, which policy, with policy version lineage (home page).
9. The GitHub repository shows 4.7k stars on the home page (read 2026-12-10).
10. The mascot is a black horned creature with yellow teeth on a yellow tile; in the "Why Cerbos" diagram it stands between identities (Customer, Auditor, AI agent) and actions (Account view, Report publish, Transfer approve), two arrows ticked and one crossed (home page).

Native object: **the decision**: one principal, one action, one resource, answered allow or deny, with the policy that answered it.
Its states: allowed (`EFFECT_ALLOW`), denied (`EFFECT_DENY`), conditional (a plan: "only where status is PENDING_APPROVAL"), logged.
The sentence only they say: "Your IdP authenticates. Your IGA provisions roles. Cerbos controls what identities actually do." (and "Replace scattered if-statements with a single function call.")

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The mascot (black creature on yellow tile), its yellow | **amplify**: it is the decision point in the one drawing, and it stays at the centre of every section's lane |
| Wordmark `cerbos.svg` in the header | carry (the site currently shows a Christmas-hat variant; I use the plain wordmark file from the same site) |
| GitHub star count beside the logo (4.7k) | carry, in the header, dated in the footer |
| Nav: Solutions, Product, Resources, Pricing; Try Cerbos, Book a call | carry, all six, one row |
| Announcement bar (CISO benchmark ebook) | carry, as a quiet line above the header |
| Hero promise "Authorize every identity. Govern every action." | carry, word for word |
| Book a demo / Try Cerbos | carry |
| Tabs Security / Engineering / IAM (three audiences, three benefits each) | compress: the three audiences become the three principals whose questions the page answers; the nine benefit lines are kept as one three-column block in the story's "every day" beat |
| Customer logo belt (Captify, Wizeline, 9fin, Blockchain.com, flash, DoorFeed, Refine, Salesroom) | carry as real files, still, one row under the first screen, no scrolling |
| The four problems (over-permissioned, blurred identity, standing access, no kill switch) | amplify: they become the "until" beat, each a real request that should have been denied |
| Use cases (AI 4 + enterprise 4) and the chip cloud (RBAC… Workloads) | compress into one list, each use case written as a principal / action / resource line |
| "Why Cerbos? To control what happens after login" diagram | **amplify**: it becomes the page's one drawing |
| Four product cards (Hub, Synapse, PDP, PEP) | carry, re-ordered as the stages of one request |
| Audit logs panel and compliance badges (SOC 2, SOC 3, HIPAA, ISO 27001, GDPR, FedRAMP, PCI DSS, NIS2, DORA) | carry, real badge files; the audit log is drawn from the request this page follows |
| Integrations (gateways, AI infra, SDK languages, IdPs) | compress: placed where the request touches them (IdPs at the principal, SDKs at enforcement, gateways at enforcement) |
| Awards (Hackernoon, Startups 100, API World, Intellyx) and AuthZEN co-chair line | carry, compressed with the open-source fact |
| Quotations with portraits and company marks (Hardy, Kim, Crowe, Lines, High, Attar, Rivera, Arnold, Workman, Bou Ncoula) | carry six with real portraits and logos; the rest behind "More success stories" |
| Comparison table (generic policy engines vs Cerbos) | carry, compressed, below the ending's question as reference |
| Final CTA band in yellow | carry: it is the ending |
| Footer with four link groups and "What is Cerbos?" paragraph | carry |
| Cookie banner, chat bubble | retire on the concept (live-site widgets, not design) |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Authorize every identity. Govern every action." | home page | 2026-12-10 |
| "Enforce fine-grained, contextual, and continuous authorization across applications, gateways, workloads, and AI agents." | home page | 2026-12-10 |
| 4.7k GitHub stars | home page header | 2026-12-10 |
| < 1 ms decision time; stateless; scales horizontally | home page (PDP card) | 2026-12-10 |
| RBAC, ABAC, ReBAC, PBAC; cloud, self-hosted, on-premise, air-gapped | home page | 2026-12-10 |
| Audit-ready for SOC 2, ISO 27001, HIPAA, GDPR, NIS2, DORA, FedRAMP; badges SOC 2, SOC 3, HIPAA, ISO 27001, GDPR, FedRAMP, PCI DSS, NIS2, DORA | home page | 2026-12-10 |
| Four problems text (over-permissioned access, AI agents blur identity lines, standing access never expires, no fine-grained kill switch) | home page | 2026-12-10 |
| Use cases: AI agent guardrails, MCP server security, RAG authorization, AI gateway governance; application permissions, multi-tenant SaaS access control, programmatic permission management, legacy application authorization | home page | 2026-12-10 |
| Hub / Synapse / PDP / PEP descriptions | home page + docs index | 2026-12-10 |
| SDK languages JavaScript, Go, Python, Java, .NET, Rust, PHP, Ruby | docs index | 2026-12-10 |
| Synapse works with Envoy, Kafka, Trino | docs index | 2026-12-10 |
| Check request/response example: principal alice, role employee; resource leave_request XX125; `view:public` EFFECT_ALLOW, `approve` EFFECT_DENY; matchedPolicy `resource.leave_request.v20210210/acme.corp` | docs, API page | 2026-12-10 |
| Plan example filter `request.resource.attr.status == "PENDING_APPROVAL"` | docs, API page | 2026-12-10 |
| Resource policy YAML shape (`apiVersion: api.cerbos.dev/v1`, `resourcePolicy`, `rules`, `effect: EFFECT_ALLOW`, `roles`, `condition.match.expr`) | docs, resource policies | 2026-12-10 |
| Benefit lines: 100x faster launch; Enable AI adoption safely; Skip the 12 months build time; Audit-ready logs | home page | 2026-12-10 |
| Awards: Hackernoon Startup Awards 2025, Startups 100 Index 2025, API World 2025 Awards, Intellyx Digital Innovator 2023; "recognized … since 2021"; CPO Alex Olivier co-chairs the OpenID AuthZEN working group | home page | 2026-12-10 |
| Quotations: Chuck Hardy (Salesroom), Karen Kim (Human Managed), Rob Crowe (Utility Warehouse), Steve High (Complex), Henry Arnold (Nook), Edgar Rivera (4gcapital); text verbatim | home page | 2026-12-10 |
| Customer marks: Captify, Wizeline, 9fin, Blockchain.com, flash, DoorFeed, Refine, Salesroom, Utility Warehouse, Nook, Debite, 4gcapital, Human Managed, Complex | home page asset files | 2026-12-10 |
| Comparison table text, five rows | home page | 2026-12-10 |
| Announcement: "New: A CISO's benchmark for authorization maturity, Download the ebook" | home page | 2026-12-10 |

Example requests on the page that go beyond the docs' own examples (e.g. an AI agent asking to `transfer` an `account`) are written in Cerbos's request vocabulary and labelled on the page as examples. The "Why Cerbos" diagram on the site itself uses Customer / Auditor / AI agent and Account view / Report publish / Transfer approve, so I keep those nouns.
