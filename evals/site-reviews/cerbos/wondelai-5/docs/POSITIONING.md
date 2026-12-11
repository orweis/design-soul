# Positioning

## Positioning Canvas (obviously-awesome)
Owner answers, from public material only.
1. **Competitive alternatives:** (a) authorization hand-written in app code (roles + if-statements per service) - the real "do nothing"; (b) general-purpose policy engine (OPA/Rego); (c) relationship-graph services (Zanzibar-style); (d) leaning on the IdP/IGA for roles and hoping.
2. **Unique attributes (true + "only we"-ish):** open-source, stateless PDP (Apache-2.0) that runs inside your infrastructure incl. air-gapped; policies in YAML with tests, not a new language; one engine for users, services and AI agents/MCP; every decision logged with the policy version behind it (Hub); published "< 1 ms" decision time; CPO co-chairs OpenID AuthZEN.
3. **Value themes:** (i) stop writing authorization: change it as policy, not as a release ("a five-minute job now"); (ii) know and prove who can do what, including agents; (iii) it disappears at scale ("millions of times a day... we don't even think about it").
4. **Best-fit customers:** engineering-led B2B SaaS and enterprises with multi-tenant apps, many roles, and AI agents entering production; buyer pair = platform/staff engineer + security/IAM lead. Not a fit: single-role apps; teams wanting a hosted IdP.
5. **Market category:** authorization layer (externalized authorization). Not "authorization management platform".
6. **Relevant trends:** AI agents act on behalf of users via MCP, inheriting permissions.
7. **Positioning statement:** For engineering and security teams whose apps now serve humans, services and AI agents, Cerbos is the open-source authorization layer that decides what each may do in under a millisecond, inside your own infrastructure, and records why. Unlike authorization written into application code, policies change without a release and every decision can be replayed.

**Positioning line (one sentence):** Cerbos is the open-source authorization layer that decides what every user, service and AI agent can do, from policies you can read, with a record of every decision.

## Brand Script (StoryBrand)
| Element | Content |
|---|---|
| Character | An engineering/security team that wants every action in its product to be allowed only when it should be. |
| Problem - external | Authorization logic scattered through services as if-statements; agents and services over-permissioned. |
| Problem - internal | "When the auditor or the CISO asks who can do what, I can't answer with confidence." |
| Problem - philosophical | Knowing *who* someone is should not mean guessing *what* they may do. |
| Villain | Scattered if-statements and standing access. |
| Guide - empathy | "Authorization was always the gap." |
| Guide - authority | Open source (4.7k stars), named customers, AuthZEN co-chair, < 1 ms. |
| Plan (process) | 1. Write the rules as policy. 2. Ask Cerbos from your code. 3. Read every decision. |
| Plan (agreement) | PDP free forever; Hub free to start; go back to open source any time; cancel any time. |
| Direct CTA | Book a demo |
| Transitional CTA | Try it free |
| Failure | An agent does something no one approved, and nobody can say which rule allowed it. |
| Success | Change a permission in minutes, ship features without touching auth code, answer any "who could do what, when" from the log. |

## One-Liner
- Candidates: (A) "Authorize every identity. Govern every action." (current) (B) "Login decides who someone is. Cerbos decides what they can do." (C) "One policy engine for users, services and AI agents."
- Chosen: **B** - passes repeat-after-one-hearing; A does not say what the product is; C is a feature list.
- We help engineering and security teams who struggle with authorization scattered across code and agents to decide every action from one readable policy, and prove it.

## Key Messages
| Surface | Message | SUCCESs (S/U/C/C/E/S, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| Hero H1 | Login decides who. Cerbos decides what. | 9/7/6/6/5/2 = 35 | paired with a live decision: "AI agent for alice - approve invoice $48,000 - DENY" | built |
| Hero sub | One open-source engine decides what every user, service and AI agent can do, in under a millisecond, inside your infrastructure. | 6/3/7/8/3/1 = 28 | uses published "< 1 ms" | built |
| Problem | Your IdP knows who logged in. It has no idea what the agent acting for them should be allowed to do. | 7/7/8/6/7/3 = 38 | - | built |
| Plan | Write the rule. Ask Cerbos. Read every decision. | 9/3/8/6/3/2 = 31 | YAML snippet shown | built |
| Voice | "We rely on Cerbos ... millions of times a day... It just works." (Rob Crowe, Utility Warehouse) | 7/4/8/9/5/6 = 39 | human-scale stat from a named customer | built |

**Commander's Intent:** every action after login gets a decision you can read and replay.
**Human-scale stat:** "you can call it a hundred times during a request and it doesn't matter" (Steve High, Complex) - used instead of an abstract latency chart.
