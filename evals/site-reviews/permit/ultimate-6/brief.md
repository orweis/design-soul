# Brief: Permit.io (home page)

Kind of page: story (a product home page). The footer index and the teams list are reference blocks below the ending.

## Material (ten facts)
1. The check is one call: `permit.check()` with a user, an action and a resource. The quickstart's example: sam@permit.io, `publish`, `Document` returns true and appears in the audit log.
2. Every decision passes five steps: identity, request, policy decision point (PDP), decision, audit. "Allow or deny, returned to your code with the reason attached."
3. The PDP runs in the customer's network ("Decisions run in your network"; "No network in the decision path").
4. Their own example decision: agent:invoice-assistant for user:dana@example.com, approve, invoice:8841 (tenant example-co); reason "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit"; decided by PDP in your VPC.
5. One agent action meets four enforcement points, each asking its own question of the same policy: MCP gateway, API gateway, application, database.
6. "Revoke the human, and every agent acting for them stops."
7. Nexus PDP, measured server-side Oct 2026 on one 2 CPU pod: P99 5.6 ms RBAC check, 11.3 ms three-hop ReBAC check, 658 RBAC checks/s.
8. RBAC, ABAC, ReBAC (and PBAC) in one engine; built on OPA, Cedar and OPAL.
9. Community plan: free forever, 1,000 MAU, 20 tenants, all features ("No Blackout Features").
10. The brand's world: an Akita guardian with a purple collar whose tag is a check mark, painted at castles, gates and portals; agents drawn as glowing figures passing the gate.

Native object: the permission check, a question with blanks: can [this identity] [do this action] on [this resource], right now?
Its states: asked (pending) → evaluated at each enforcement point → answered allow/deny with its reason → logged. Also: revoked (deny for every delegated agent).
The sentence only they say: "Revoke the human, and every agent acting for them stops." (and "Authentication says who. Permit decides what.")

## Keep (amplify or carry; first-screen controls ticked off when built)
- Akita mascot filling the first screen: **amplify** (gate video frame as the first screen's figure; mascot at opening, peak, ending) [x]
- Dog-head logo mark (real SVG) + "Permit.io" set in Manrope: carry [x]
- Deep navy ground #050816, brand purple #974EF2, orange #F76808/#FF953F demo button, purple→orange "AI Era" gradient: carry [x]
- Manrope and IBM Plex Mono: carry [x]
- Announcement bar "NEW Software Factory Security… Learn more": carry [x]
- Nav: Products, Solutions, Developers, Resources, Trust, Pricing: carry [x]
- GitHub 5.5k star pill: carry [x]
- Theme toggle (light/cream theme exists, #FEF8F4): carry, working [x]
- Get Started, Book a demo (orange): carry [x]
- Start building (purple, primary): amplify as THE action [x]
- Talk with our engineers: carry as text link [x]
- "Securing AI coding agents? See how": carry [x]
- Tagline "Runtime Access Control for the AI Era." with gradient: carry [x]
- Customers' marks (14 real SVGs): carry as one calm mass [x]
- Badges: SOC 2 Type II, HIPAA BAA, GDPR, CCPA, CNCF Silver Member: carry [x]
- The example decision (Dana's invoice): amplify into the signature object [x]
- Brand paintings: chaos (dog in fire), delegation (dog with magnifier), portal sunrise: carry at problem, peak, ending [x]
- Footer link index, all columns: carry below the ending [x]
- Uppercase eyebrow labels (NEW · SOFTWARE FACTORY SECURITY): carry in the brand's manner [x]

## True (fact — source)
- All of facts 1–10 above — permit.io home page (captured), /about, /pricing, docs.permit.io/quickstart.
- GitHub star pill "5.5k" — home page capture; shown as the brand shows it.
- Customers: bp, Cisco, Foxit, Granulate, Honeycomb, Intel, Nebula, OEC, Palo Alto, Rhapsody, RiskSmart, Salt, Stigg, WingWork — logo files served by permit.io under "Shipped by developers at the world's leading products".
- SOC 2 Type II; HIPAA BAA available; GDPR; CCPA; CNCF Silver Member — home page footer.
- "Permit.io was founded after we found ourselves building IAM mechanisms again and again…" — /about.
- "Most products start with a roles table and a pile of if statements. Then tenants show up. Then attributes. Then relationship graphs. Then agents acting on behalf of users." — home page.
- Four enforcement-point questions, verbatim — home page.

## Art (the brand's own pictures, and where each appears)
Opening: the Akita at the gate, agents passing (frame and loop of the brand's own hero video city-loop.mp4).
Peak: the Akita with the magnifying glass inspecting a holographic person (delegated-access-identity.png).
Ending: the Akita at the open portal at sunrise (cta-portal-sunrise.png).
Problem section: the Akita in the burning server room (legacy-iam-chaos-new.png).
No generated pictures needed: the world is already rich.

## Three lines
The one action (old first screen had ~14 exits: bar link, 6 nav, GitHub, theme, Get Started, Book a demo, Start building, Talk with engineers, agents link): **Start building** (free Community plan). Book a demo stays orange in the header; Talk with our engineers is a text link.
The alternative / villain: permissions written by hand in application code — the roles table and the pile of if-statements, rewritten every time tenants, attributes, relationships or agents arrive. For agents: running as the developer with the developer's tokens.
The problem — external: every new tenant, attribute or agent means rewriting authorization code. internal (as copy): "Permissions are the code everyone is afraid to touch — and now agents run through it." philosophical: you should not have to rebuild access control in every product, and an agent should never hold more than the human who sent it.

## Idea
Three candidates (truth → what the page does):
A. (material) Every decision is one question with blanks → the page asks Dana's question, walks it through every checkpoint, and answers it.
B. (one drawing / brand world) The Akita guards the gate that every agent passes → the page is the gate: requests queue, one is turned away, the gate opens for you.
C. (layout) Every decision is logged with its reason → the page is the decision log, one entry per section. (Sibling habit: page-as-log. Dropped before sketching.)
Chosen: **A**. In the middle frame (the dull block: compliance and customers), A turns into "Can Permit.io pass your security review?" with the badges as the reason — still the question. B's middle frame had nothing to do but repeat the painting beside a list. B's best part (the gate art) is carried inside A as the opening/ending art.
Rules — shape: a sentence with underlined slots (subject · action · resource), each slot labelled small below.
behaviour: slots fill, then the verdict resolves, with its reason attached.
limit: no icon-card grids, no 01/02/03 cards, no stat band, one button style for the action.
signal: purple = a slot/pending question; the check-mark tag = answered; orange only for Book a demo and for the one deny at the peak.
voice: plain developer English, short. "Ask once. Get the answer, and the reason."

## Signature object
What it is: Dana's check — "Can **invoice-assistant**, acting for **Dana**, **approve** **invoice 8841**?" set large as a sentence with slots, the verdict slot beside it, and the Akita's check-mark tag as its answered mark.
Opening state (first screen): the question set huge, verdict slot pending ("…  asking the PDP in your VPC"), beside the gate painting. Start building under it.
Decisive state (peak): the same question after Dana is revoked → **deny**, set enormous in orange, reason "dana's access was revoked — every agent acting for her stops." Four enforcement points above it each answering. The only orange verdict and the only rule break.
Answered state (ending), and where the action sits: same composition, same size: "Can **you** **start building** on the **Community plan**?" → verdict slot holds **Yes** and the Start building button; Akita at the open portal.
Sameness check: considered "text left / dark panel right ending in ALLOW" — avoided: the question IS the headline, no code panel; the verdict is held back to the peak. "Full-bleed painting with headline in sky" — the old page did this; here the painting is the right-hand figure because the mascot is the brand's and must keep its size. "Serif headline with italic second line" — no (brand sans). "Cut to dark at the turn" — no cut: brand ground is dark throughout; the turn is a change of speaker (the agent) not of ground. "01/02/03 cards, stat band, logo strip, CTA band" — the four software-factory cards become four checkpoint rows of one sentence; Nexus numbers become bars to scale; ending is the first screen answered.

## Plan
Six sentences:
1. Once, permissions were a roles table and a few if-statements. (problem)
2. Every day, tenants, attributes, relationships and now agents get added, and the code everyone is afraid to touch gets rewritten. (internal line)
3. Until you ask the question outside the code: authentication says who, Permit decides what — one check, one PDP in your network. (fit, models)
4. Because of that, the same question gets answered in milliseconds next to your service, in RBAC, ABAC or ReBAC. (latency)
5. Until finally an agent acts for Dana, at four checkpoints — and when Dana is revoked, every agent acting for her stops. (peak)
6. Ever since, your team ships permissions without rebuilding them; start free. (ending)

Objections and published counters:
| Objection | Counter (published) | Rung |
|---|---|---|
| Fit: "we already have an IdP / roles table" | "Keep your IdP. Add authorization."; five steps identity→audit; RBAC→ABAC→ReBAC without changing the check API | 5 (the thing shown) |
| Effort: "how hard to adopt?" | one `permit.check()` call; SDKs, CLI, Terraform, GitOps; quickstart example | 5 |
| Latency/dependency: "an outside service in my request path" | local PDP in your VPC; Nexus P99 5.6 ms / 11.3 ms, 658/s on one 2 CPU pod (Oct 2026, benchmark docs) | 1 |
| Agents: "agents need a second permission system" | same policy at MCP gateway, API gateway, app, database; delegation; revoke the human | 5/6 |
| Trust: "can we rely on you?" | SOC 2 Type II, HIPAA BAA, GDPR, CCPA, CNCF Silver; OPA/Cedar/OPAL; 14 customers' marks | 3 |
| Price | Community free forever: 1,000 MAU, 20 tenants, all features | 1 |

Beat table:
| # | Section | Sentence | Objection | The idea here | Figure | Ground, density | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|
| 0 | Bar + header | — | — | — | logo | dark | 0.1 | — |
| 1 | Opening | 1 | — | question pending | the question + gate painting | dark, open | 1 | customers' marks sit on the fold line |
| 2 | Shipped by | 1 | trust (early) | marks in one calm row | 14 marks | dark, dense | 0.3 | — |
| 3 | Problem | 2 | "why not keep doing it ourselves" | the same question answered the old way: an if-pile that grows four times | the if-pile beside the fire painting | slightly lighter surface, dense | 1 | the if-pile collapses into one `permit.check()` line |
| 4 | Who / what | 3 | fit + effort | the sentence with each slot traced to where it comes from: IdP → request → PDP → decision → log | the annotated sentence | dark, open | 1 | the reason line becomes three reasons |
| 5 | Models | 3 | fit (complex models) | one question, three reasons: RBAC, ABAC, ReBAC | three reason lines under one question | surface, medium | 0.8 | timing appears |
| 6 | Speed | 4 | latency | the question with its time: bars to scale 5.6 / 11.3 ms | two bars | dark, open | 0.7 | — |
| 7 | PEAK: agents | 5 | agents | four checkpoints each answer allow; Dana revoked → DENY enormous | DENY + delegation painting | dark with orange, full | 1.4 | — |
| 8 | Trust | 5 | trust | "Can Permit.io pass your security review?" reason = badges + open standards | the question with badges as reason | cream/light (theme surface), open | 0.7 | — |
| 9 | ENDING | 6 | price | "Can you start building…?" → Yes + button | answered question + portal painting | dark, open | 1 | — |
| 10 | Below ending | — | — | teams list, compressed | text columns | dark dense | 0.4 | — |
| 11 | Footer | — | — | index | links | dark dense | 0.6 | — |
Turn: section 7 — change of speaker: the subject of the sentence becomes the agent. Peak kind: the one word (DENY) alone — the subject has such a word. One ground cut: section 8 to the brand's own cream (its light theme).

First and last frames, as a pair:
| First | Last |
|---|---|
| "Can invoice-assistant, acting for Dana, approve invoice 8841?" | "Can you start building on the Community plan today?" |
| verdict: … pending | verdict: Yes — [Start building] |
| Akita at the gate, agents passing | Akita at the open portal |
Reference blocks — carried: customers' marks (row on the fold), badges (in trust). Compressed: Teams (developers, architects, security, product), Monitor/Detect/Recommend, Elements/GitOps. Moved below ending: teams + footer index. Cut: duplicate "Control, data and enforcement" and "Keep your IdP" sections (merged into 4), repeated CTA pairs after every section.

## Pre-build check (eight lines)
1. Idea: every decision is one question with blanks; the page asks one real question, carries it through every checkpoint, and answers it.
2. Signature object: Dana's check — pending on screen one; denied after revocation at the peak; answered "Yes" for the visitor at the end.
3. Action: Start building; on the last screen it sits inside the verdict slot after "Yes".
4. Internal line: "Permissions are the code everyone is afraid to touch — and now agents run through it."
5. Middle: problem = the question answered by an if-pile; fit = the question traced slot by slot; models = one question three reasons; latency = the question timed, drawn to scale; trust = the question asked of Permit itself.
6. First/last pair: question pending beside the gate ↔ question answered "Yes, start building" beside the open portal, same grid.
7. Art: gate (opening), magnifier/delegation (peak), portal sunrise (ending), fire (problem).
8. Unlike a rival's page made by this skill: a rival's verdict panel would show its own graph or file; this one is Permit's own published example (Dana's invoice), its delegation rule ("revoke the human"), its four enforcement points and its Akita world.

## Revision (after the critic: "composed")
Plan changes made before the page:
- Opening state is now *answered for Dana* (allow, with the published reason), not pending; the question outweighs the Akita (text column 1.45fr, larger question); on the phone the question comes first and the Akita follows on the same screen.
- Peak: the event ("Then Dana's access is revoked.") now sits above the four checkpoints, each shown as struck "allow" -> "deny"; Deny pulled up under them.
- Ending is the last section: the teams row is cut and folded into one sentence in section 3.
- Trust: logo wall unboxed; problem section: brand fire painting kept (brand art) but reduced so the code pair is the figure.

## Status
final
