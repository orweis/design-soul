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

## 2. The idea

The one fact true here and of no rival: Cerbos's own diagram of itself is a creature standing *between* identities and actions, answering each arrow with a tick or a cross; the product is that position ("Your IdP authenticates. Your IGA provisions roles. Cerbos controls what identities actually do"), and the home page headline is already split in two along it: *Authorize every identity. / Govern every action.*

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Cerbos stands between who and what → every section is a lane: who on the left, the gate in the middle, what happens on the right. | layout | "Every screen is split by the little yellow monster: the people and agents on one side, what they're allowed to do on the other." | No: the mascot is the gate, and the split is the site's own headline. Oso or OPA would need a different creature and a different sentence. | 9 (table, button, quotation, number, empty state, picture, break, phone, last screen; footer weak) |
| B. Every decision is principal, action, resource → every block, from use case to quotation, is written as one real check with its answer. | material | "Everything on the page is written like an authorization request." | Partly: any policy engine (OPA, Permit) has requests. | 7 |
| C. Access is granted per action and revocable in seconds → things on the page are granted and then revoked down the scroll. | behaviour | "Stuff on the page gets switched on and off." | Yes, any access product. | 5 |
| D. One request travels the platform → one check drawn once and redrawn at each stage (request, context, policy, decision, log). | one drawing | "You follow one request from the app to the log." | Partly: a pipeline diagram fits any engine. | 8 |

This skill's habits the chosen idea uses (file or log in mono, left line with dots, dark cut, giant word, struck list, no pictures), and the subject's reason for each:
- Mono: only for things Cerbos itself prints (request, policy, decision log). Prose, headings and navigation are Poppins.
- A log appears once, at the peak, because "every decision is logged with the policy behind it" is a headline feature and the site already shows an audit-log panel. It is not the page's shape.
- No left line, no dark cut (the turn is a viewpoint change into the gate, on the brand's yellow), no giant word, no struck list. Pictures: the mascot, a real Hub playground screenshot, real badges, logos and portraits.
Hallmark "Spent" checked: "a pale ground with one timid accent" is the nearest; Cerbos's yellow is its own and not timid, and it carries one meaning (the decision point). "A drawing of the thing" is avoided: the gate is not a picture of a gate, it is the column where decisions happen.

Two-frame sketches made for: A (lane) and D (one request). `design-soul-4/sketches/A.png`, `D.png`.
Chosen, and what it did with the middle frame: **A**. In the middle frame (the integrations list, the dullest block on the old page), A sorts the integrations without any extra device: identity providers stand on the left (where *who* comes from), SDKs, gateways and AI infrastructure stand on the right (where the answer is enforced), and the PDP sits in the gate. D's middle frame became a five-column stage table: a ledger, and on the Spent list. D's one useful thing (a single request followed through) is folded into A's turn.

## 3. The rules

- Shape: **the lane** — three columns, *who* | the gate | *what*, the gate being a yellow band with the mascot. Its width and position change per section; the three-part order never does.
- Behaviour: things **cross the gate** left to right and come out answered: allowed (green tick) or stopped at the gate's edge (red cross, the line ends at the band).
- Limit: Poppins (the site's face) for all words; one mono (JetBrains Mono) only for what Cerbos prints. No cards, no icon tiles, no tabs, no carousel, no gradients, no shadows, no eyebrows. A box only around code and the one screenshot.
- Signal: yellow = Cerbos, the place a decision is made; nothing else is yellow. Green tick = allowed, red cross = denied; used only on decisions. Buttons stay the brand's black.
- Voice: plain present tense, who-does-what, like a check: "An AI agent asks to approve a transfer. The policy says no."
- The one place the rules break: the peak. The gate, vertical everywhere else, lies down and runs the full width of the page as the decision log: every request the page has shown, now on the record.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The headline split by the gate: "Authorize every identity." on the who side, "Govern every action." on the what side; three principals enter, three actions leave, ✓ ✓ ✕ |
| Navigation and its smallest control | One row; the star count sits beside the wordmark; the primary button "Book a call" is black; focus ring is yellow (the gate's colour = "you are here") |
| Where-you-are marker (long pages) | A thin yellow tick on the left of the header that fills as you scroll? No: dropped as decoration. The gate column itself is the constant you find in every section. |
| Section headings | Set on the who or the what side of the gate according to whose question they answer |
| Break between sections | The gate band continues across the boundary (shared line), narrowing or widening |
| List or table row | who → (gate notch) → what + effect; use cases and integrations are rows in this form |
| Buttons and links | Black brand button; hover moves a small ✓ in from the left (the action allowed); links underline yellow on hover |
| Numbers and data | Sit in the gate: "< 1 ms" and "4.7k" are the PDP's numbers, set inside the band |
| Pictures | The mascot in the gate; the real Hub playground screenshot at the turn (inside the gate); portraits stand on the who side |
| Quotations and proof | Speaker (portrait, name, company mark) on the who side; their words on the what side; customer marks are principals in one still row |
| Footer | Link groups as the "what" side of a last lane; "What is Cerbos?" paragraph kept; unofficial-concept line |
| Phone layout | The lane turns vertical: who above, the gate as a horizontal yellow strip, what below; header one row |
| Last screen | The visitor is the principal: "You" on the who side; Try Cerbos, Book a demo, Read the docs on the what side, all ✓ |

## 4. The score

### The story

1. Once, your identity provider said who someone was and your IGA gave them roles, and that was meant to be enough.
2. Every day, customers, auditors, services and now AI agents ask your software to do things, and the answer lives in if-statements scattered through every service.
3. Until AI agents arrived, acting for users with standing, over-broad access and no way to stop one action in seconds.
4. Because of that, Cerbos puts one decision point between every identity and every action: policies in Hub, context from Synapse, a decision from the PDP, enforcement in your SDK; and inside it is a policy you can read and an answer in under a millisecond.
5. Until finally, every decision is on the record with the policy that made it, so you can prove who did what and revoke an agent through policy in seconds.
6. Ever since, teams have stopped thinking about authorization ("It just works"), and the gate is open to you.

Source sections cut or merged, and why:
- Hero tabs (Security / Engineering / IAM) + "See how Cerbos works for your team" (4 team cards): merged into beat 2 as three columns of three lines (one per team), the team cards' links kept as the column heads' links.
- "Authorization was always the gap" (4 problems): carried as beat 3, the gate missing.
- "Access control for every use case" + chip cloud: compressed into one lane list inside beat 4 (use cases on the what side, models and deployment on the who side).
- "Authorization loved by engineers and leadership" (Rob Crowe + 4 benefit stats): the 4 benefit lines merge into beat 2's team columns; Rob Crowe's quotation moves to beat 6.
- "Why Cerbos? … after login" diagram: becomes the first screen.
- "Be compliance-ready" + audit logs + badges: the peak (beat 5).
- "Works with your existing tools" (integrations) + "Integrations with industry leading technologies" logo wall: merged into beat 4, placed by side of the gate.
- "End-to-end authorization platform" (4 product cards): beat 4, placed on the lane.
- Awards + AuthZEN: compressed into beat 6 under the quotations.
- "Why teams choose Cerbos" (quotation carousel, 3x repeated): beat 6, six quotations, still.
- Comparison table: below the ending.
- Final CTA band: the ending.

Reference blocks (table, list, wall, quotations): integrations wall carried in the idea's shape (sorted by side of the gate); use cases compressed into one lane list; logo belt carried still under the first screen; quotations carried in lane form; comparison table moved below the ending, compressed; compliance badges carried at the peak.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Once | promise | Gate introduced: three in, three out, ✓ ✓ ✕ | Mascot in the yellow gate between the two halves of the headline | Above and below both halves; about 40% | light | open | wide | 1 | Gate band runs down into the customer row |
| 1b | (proof) | orient | Customers as principals, a still row on the who side of the line | 8 customer marks | Wide margins | light | open | medium | 0.25 | Shared gate line |
| 2 | Every day | show | Gate at its thinnest (a hairline): scattered if-statements on the left, one call on the right; three teams' needs beneath | The two code fragments | Right third under the call | light | dense | medium | 1.2 | Gate hairline continues |
| 3 | Until | compare | Gate missing: dashed empty slot; four requests sail straight through | Four arrows crossing an empty gate | Inside the empty slot | light | open | medium | 1 | The empty slot fills yellow as the next section starts (crossing) |
| 4 | Because of that | show | Gate restored and labelled: Synapse and IdPs on the who side, Hub above, PDP in the gate (< 1 ms, 4.7k ★), PEP SDKs, gateways and AI infra on the what side; use cases as lane rows | The platform lane with real integration marks | Below the platform drawing, left of the use-case rows | light | dense | wide | 1.5 | Gate widens across the boundary |
| 5 | Because of that | **turn** | Inside the gate: the band widens to fill the screen; a policy (YAML), a request and the real Hub playground screenshot answering EFFECT_ALLOW | Hub playground screenshot | Left margin beside the policy; about 25% | **yellow** (the gate's own colour) | dense | close | 1.3 | Hard cut back to white (counted, 1 of 2) |
| 6 | (silent) | turn | One sentence, set large where the gate stood: "Revoke an agent in seconds. Through policy, not a restart." | The sentence | The rest of the screen | light | silent | close | 0.6 | The sentence's ✕ is the first mark of the log |
| 7 | Until finally | prove | **Rule broken: the gate lies down** and runs full width as the decision log of every request the page showed, now with matched policy; nine compliance badges beneath | The full-width log band | Above the log; narrow | light with a full-width yellow band | dense (fullest screen) | wide | 1.2 | Log's last row names a customer → quotations |
| 8 | Ever since | prove | Speakers on the who side, words on the what side; awards and AuthZEN compressed | Rob Crowe's quotation, largest | Between quotation groups | light | open | medium | 1.4 | Gate band reappears, widening into the ending |
| 9 | Ever since (ending) | return | Gate resolved: one principal, "you"; three actions, all ✓ | Mascot in the gate, same size as opening, headline restated | Same as opening | yellow (kept from the old page's closing band) | open | wide | 1 | Hard cut (site's own band, not counted) |
| 10 | (reference) | compare | Comparison as two sides of the gate: generic engines left, Cerbos right | The five-row comparison | Wide margins | light | dense | medium | 0.8 | Footer |

Turn is beat: 5            Kind of turn: viewpoint (from outside the gate to inside it: the policy, the request and the real playground answer), on the gate's own yellow.
Peak is beat: 7            Kind of peak: the fullest screen after a run of open ones (the whole decision log, full width, with the badges).
Silent beat: 6, just before the peak.
First frame and last frame, as a pair, at the same weight: Opening: Customer / Auditor / AI agent → gate → account:view ✓, report:publish ✓, transfer:approve ✕, under "Authorize every identity. | Govern every action." Ending: You → gate → try ✓, book a demo ✓, read the docs ✓, under the same two halves now joined: "Every identity authorized. Every action governed." Same mascot size, same headline size, same three-row lane.

Tempo check: ground light, light, light, light, light, **yellow**, light, light+band, light, **yellow**, light: the brand forbids a dark band; tempo is carried on density (open, open, dense, open, dense, dense, silent, dense, open, open, dense: dense pairs at 4/5 are split by a ground change; 5 then silent 6 is compression → release) and on view (wide, medium, medium, medium, wide, close, close, wide, medium, wide). Heights 1, .25, 1.2, 1, 1.5, 1.3, .6, 1.2, 1.4, 1: no three within a quarter screen in a row (1.5, 1.3, .6 break). Motif state: introduced (1), thin (2), missing (3), restored (4), entered (5), lying down (7), resolved (9).
