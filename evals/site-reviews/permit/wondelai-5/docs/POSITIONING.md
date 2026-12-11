# Positioning

## Positioning Canvas (obviously-awesome)
| Component | Answer (owner's view, from public material) |
|---|---|
| Competitive alternatives | 1) Homegrown: a roles table and if-statements in app code (the company's own origin story). 2) Running an open policy engine yourself (OPA or Cedar plus your own data sync). 3) Zanzibar-style relationship stores (SpiceDB, OpenFGA). 4) Other authorization services (Oso, Cerbos are named next to Permit on HN). |
| Unique attributes | Control + data + enforcement plane in one product; PDP runs in your network (sidecar or Nexus); built on OPA, Cedar and OPAL, and Permit maintains OPAL; RBAC, ABAC and ReBAC behind one check API; no-code policy editor that writes policy as code to Git; embeddable Elements; agents are subjects in the same model, with an MCP Gateway. |
| Value themes | 1) Stop rebuilding permissions (time back to the product). 2) Decisions stay fast and local (latency, availability, data never leaves). 3) One policy for humans and agents (no second permission system). |
| Best-fit customers | Engineering teams at B2B SaaS and regulated software companies that have outgrown a roles table (tenants, enterprise customers asking for custom roles), now adding AI agents. Not a fit: single-tenant apps with two roles. |
| Market category | Subcategory: **authorization as a service** (fine-grained authorization). Not a new category. |
| Relevant trend | AI agents act for users and call the same APIs. Supporting, not core. |
| Positioning statement | For engineering teams that have outgrown a roles table, Permit is the authorization service that answers every permission check, for users, services and AI agents, from a policy engine running in your own network. |
| Key proof points | Nexus PDP benchmark (5.6 ms P99 RBAC, 11.3 ms P99 3-hop ReBAC, one 2 CPU pod, Oct 2026); SOC 2 Type II; customer logos and quotes (Rivulis, Buzzer, Maricopa County); OPAL open source; CNCF Silver Member. |
| Sales narrative | Roles table -> tenants -> attributes -> graphs -> agents. Old way: rewrite every quarter. New way: one check, policy outside code. Proof. |
| Messaging | "One check for every user, service and AI agent." |

Score before: 5/10 (components exist on the page but the hero frames a new category from a trend). After: 8/10 (all five components chosen; best-fit untested).

## Brand Script (StoryBrand)
- Character: an engineering team that wants to ship permissions once and get back to the product.
- Problem: external: authorization logic scattered in app code; internal: dread every time a customer asks for a new role, a new tenant rule or an agent; philosophical: access control is infrastructure and should not be rewritten every quarter. Villain: the roles table and its pile of if-statements.
- Guide: Permit. Empathy: "We built it after writing IAM again and again" (about page). Authority: SOC 2 Type II, customer logos, Nexus benchmark, OPAL.
- Plan (process): 1 Model the policy (editor or Git). 2 Run the PDP beside your service. 3 Call permit.check(); every decision is logged. Agreement: free forever on Community; all features on every tier.
- CTA: Direct "Start building free". Transitional "Read the quickstart".
- Failure: another quarter rewriting the roles table, and agents running with the developer's tokens.
- Success: permissions become a line of code and a policy in Git; security can read it; agents inherit it.

## One-Liner
"Permit gives your app one permission check, and runs it in your network, for every user, service and AI agent."
Alt (rejected): "We help engineering teams who keep rewriting permissions to ship fine-grained access control once." (clearer formula, weaker image.)

## Key Messages
| Surface | Message | SUCCESs (S/U/C/Cr/E/St, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| Hero H1 (before) | Runtime Access Control for the AI Era | 5/3/2/3/3/1 = 17 | -> One check for every user, service and AI agent. | replaced |
| Hero H1 (after) | One check for every user, service and AI agent. + the live permit.check() line | 8/6/9/6/4/5 = 38 (strong) | the code line is the concrete | live |
| Problem | It starts with a roles table... then tenants, attributes, graphs, agents | 7/5/8/6/6/7 = 39 | kept from current page, it was the best copy there | live |
| Proof stat | "we would waste 30% of our valuable development time on managing permissions" (Rivulis) | 7/5/8/8/6/5 = 39 | human-scale: a third of the week | live |
| Agents | The same check follows an agent to every tool it calls | 7/6/7/6/5/6 = 37 | four enforcement points drawn | live |

Commander's Intent: **One check. Every caller.**
