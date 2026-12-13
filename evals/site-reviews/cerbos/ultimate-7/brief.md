# Brief: Cerbos

Kind of page: story (a product home page). The comparison table and the integrations list are reference blocks inside it.

## Material (ten facts)

1. Every request to Cerbos has the same three parts: a **principal**, an **action** and a **resource**. The answer is an effect, `EFFECT_ALLOW` or `EFFECT_DENY`, with the policy that matched (README; docs).
2. Policies are YAML files, "readable by security teams"; the docs explain them with numbered callouts (docs, resource policies).
3. The company is named after Cerberus: "the one dog nobody gets past"; "Cerberus decided whether you could pass. That is authorization, and it is the job we do." The mascot is Cerbie (About).
4. The decision point is open source, stateless, and answers in under a millisecond ("< 1 ms decision time", home page).
5. Cerbos "makes more than 10 billion authorization decisions a month" and is "in production at thousands of companies" (About).
6. Every decision is logged: who, what, when, which policy and version (home page, audit section).
7. A permission change is "a policy update instead of a code deploy, and access can be revoked on the next request, in seconds" (About).
8. Founded in 2021 by Emre Baran, Alex Olivier and Charith Ellawala, "three people who kept rebuilding authorization at every company they were part of" (About).
9. Four parts: Cerbos PDP (decides), PEP SDKs (enforce), Cerbos Hub (author, test, distribute, audit), Cerbos Synapse (fetches context) (home page).
10. The playground's own line: "Write a policy. Watch it decide." (play.cerbos.dev). The docs draw permissions as a matrix of actions against roles with an x in each allowed cell.

Native object: **the check** — one request, written principal / action / resource, waiting for its effect.
Its states: arriving (effect unknown) → decided (allowed or denied, with the matched policy) → logged (the evidence).
The sentence only they say: "the one dog nobody gets past."

## Keep (amplify or carry; first-screen controls ticked off when built)

- Cerbie, the mascot — **amplify** (from 190 px in a tile to the figure of the first screen).
- The logo, as the real file — carry. (This month's file wears a Santa hat; the plain file `/assets/cerbos.svg` is used.)
- Yellow #FFC11E and black #1B1C1E; pale #FFF0C7 — **amplify**.
- The first-screen art's behaviour: requests marked ✓ and ✕ passing the mascot — **amplify** (it becomes the idea).
- First-screen controls: announcement bar and ebook link; logo; GitHub stars 4.7k; Solutions, Product, Resources, Pricing; Try Cerbos; Book a call; Book a demo; the Security / Engineering / IAM tabs — carry, ranked below the one action.
- Customer marks (Wizeline, 9fin, Blockchain.com, flash, DoorFeed, Refine, Salesroom, Utility Warehouse and the rest), in their own colours — carry.
- Named quotations with faces and companies (Rob Crowe, Chuck Hardy, Karen Kim, Joe Lines, Steve High and others) — carry, fewer and larger.
- Compliance badges (SOC 2, SOC 3, HIPAA, ISO 27001, GDPR, FedRAMP, PCI DSS, NIS2, DORA) and award badges — carry.
- Graphics on the old page (lost-character check, live page only): first-screen Cerbie on a box with pills; "Show salaries" denied card; use-case icon tiles; "after login" flow diagram; audit-log table drawing; integration logo grids; product tiles (Hub, Synapse, PDP, PEP); award laurels; testimonial portraits; the comparison table. Each gets a named place or replacement in the plan at step 5.
- Voice: direct, a little dry, fond of its dog. "We don't even think about it anymore. It just works."

## True (fact — source)

- "more than 10 billion authorization decisions a month" — cerbos.dev/company, read 13 December 2026.
- "in production at thousands of companies" — same.
- "< 1 ms decision time"; "Sub-millisecond" — home page.
- GitHub stars 4.7k; 121 tags; Apache-2.0 — github.com/cerbos/cerbos, 13 December 2026. Latest release v0.58.0 — docs.
- Founded 2021; founders' names; London, fully remote — About.
- SDKs: Go, Java, JavaScript, .NET, PHP, Python, Ruby, Rust — README.
- APIs: CheckResources ("Can this principal access this resource?"), PlanResources — README.
- Conflict rule: if rules for one role disagree, the effect is `EFFECT_DENY` — docs, resource policies.
- Models: RBAC, ABAC, ReBAC, PBAC. Deployment: cloud, self-hosted, on-premise, air-gapped — home page.
- Alex Olivier co-chairs the OpenID AuthZEN working group — home page.
- Awards: API World 2025 (Best in Microservices Infrastructure), API World 2022 (Best in API Security), HackerNoon Startup of the Year 2024, Startups 100 2025, Intellyx Digital Innovator 2023 — About.
- "How 4G Capital saves $264k per year with scalable authorization" — site navigation.
- Quotations, word for word, with names and companies — home page (`before-text.txt`).
- The comparison with generic policy engines, five rows — home page.
- The example request "ai-agent / Show salaries / Database / ✕ View" is Cerbos's own illustration (specimen 06). On the page it is labelled Example: it cannot be run here (no binary or container may be run in this trial).
- Derived: 10,000,000,000 ÷ (30 × 86,400 s) = 3,858 decisions a second, on average, from the About figure.

## Art (the brand's own pictures, and where each appears)

Opening: Cerbie, black, at giant scale (logo file, cropped to the mascot).
Peak: Cerbie's tooth line at full width; the real playground screenshot (specimen 09).
Ending: Cerbie small, as a stamp beside the action; customer marks and badges nearby.

## Three lines

The one action (and how many exits the old first screen had): **Try Cerbos** (the free Hub and playground). The old first screen has 14 exits: ebook link, logo, GitHub, four menus, Try Cerbos twice, Book a call, Book a demo, three tabs. Book a demo stays as the ranked second.
The alternative / villain: authorization written into the application itself — role checks scattered through services as if-statements, rebuilt at every company. (Second alternative: a general-purpose policy engine with its own language.)
The problem — external: nobody can list what each user, service and agent may do without reading the code of every service.  internal (as copy): **"Someone asks what the agent is allowed to see, and nobody in the room can say."**  philosophical: who may do what should be written down where anyone can read it, not buried in code.

## Idea

Three candidates (truth → what the page does):

1. Behaviour — **Every request stops at the dog → each thing on the page arrives at Cerbie's teeth and passes or is turned back.**
2. Layout — Permission is actions against roles → the page is one permission table, filled in as you read.
3. Material — A policy is YAML anyone can read → every section is a rule of one policy, with the docs' numbered callouts.

Chosen, and why by the middle frame: **1.** Sketched 1 and 2 (`sketches/`). On the dullest block, the comparison with generic engines, candidate 2 simply shows the old table again; candidate 1 runs the tooth line down between the two columns so the left column "arrives" and the right "passes", with Cerbie sitting at the foot of the line. The idea is still doing something there. Candidate 2's first screen is also a headline beside a grid, a listed habit. Candidate 3 is the page-as-a-file habit and was not sketched; its numbered callouts are kept as a possible device.

Tests on paper for 1 — Phone: "Every request walks up to a guard dog; you see one stopped, then thousands a second pass, then yours let through." Swap: no rival is named for the dog at the gate, and the line is theirs. Ten questions: table (a gate line between columns), button (the way through), quotation (someone who passed, with what they were allowed to do), number (how many pass in a second), empty state (no rule matches: denied by default), picture (Cerbie), section break (the tooth line), footer (beyond the gate), phone (the gate turns horizontal, requests come down), last screen (your own check, allowed) — ten. Literal: the mascot is identity and is turned into a behaviour, things passing or stopping at a line, not an illustration of a guard.

Rules — shape: the tooth, an equilateral triangle, in a row.   behaviour: things arrive from the left or above and stop at a line of teeth; what is allowed continues past it.   limit: no node diagrams, no glow, no purple, no pill pairs.   signal: yellow means Cerbos is deciding here.   voice: short, dry, sure of the dog: "Nobody gets past the dog."

## Signature object

What it is: **the check at the teeth** — a request slip written principal / action / resource, held at Cerbie's row of teeth.
Opening state (first screen), at full ink: Cerbie at giant scale, cropped by the screen; one slip in his teeth, every line written out: `principal ai-agent`, `action view`, `resource salary_record`, `effect ?`. Headline: "Nobody gets past the dog."
Decisive state (peak), and how its scale or role changes: the dog becomes a line. The teeth run the full width; one second of Cerbos, 3,858 checks, is drawn as small marks arriving at the line, with the example slip among them now decided: `EFFECT_DENY`, matched policy named. From one slip to all of them; from a figure to the structure of the screen.
Answered state (ending), how it changes again, and where the action sits: one slip again, small, and it is the visitor's: `principal you`, `action try`, `resource cerbos`, `effect EFFECT_ALLOW`. The slip is the button's frame; Cerbie is a stamp beside it. Headline: "Unless the policy says so."
Sameness check: the nearest habit is "a panel ending in a large ALLOW or DENY". Here the verdict is not on the first screen at all (it ends in a question), the request is held by the mascot and not shown in a code panel, and the decision is staged at the peak among 3,858 others. A full-bleed colour first screen is used by one peer (Oso, in indigo, centred); ours is the brand's own yellow with the mascot as the figure. No other listed habit is used.

## Look

Do not use (from the category audit and the house looks): see `peers/peers.md`. In short: near-black or indigo first screens; a neutral geometric sans headline; "for the AI era"; text left with a code panel or node graph right; a glowing hub-and-spoke; purple and glows; pill pairs; a centred headline with two buttons; a painted scene; the dark developer-tool kit; the data-journalism kit; the habits in `core.md`.

Specimens (number — what is striking): see `specimens/specimens.md`. The ones the code rests on: 20 (the wordmark's heavy squared slab; the row of five teeth), 14 and 03 (flat black on flat yellow, nothing else), 21 (a full-width yellow bar; numbered callouts), 23 (the ruled matrix with a lowercase x), 06 (a request as a small written card, monospace effect), 04 (✓ and ✕ requests passing the mascot), 12 (Cerbie enormous and cropped), 26 (the name's origin), 07 (the plain audit table), 19 (customer marks in colour).

Design code (rule — specimen):

1. Two inks only for structure: #1B1C1E and #FFC11E, flat, with #FFF0C7 as the one tint. No gradients, no shadows — 03, 14.
2. The tooth is the unit: an equilateral triangle, used in rows — 20, 02.
3. Display lettering is very heavy, lowercase-led, squared — 20 (the wordmark).
4. A request is always written as principal / action / resource / effect, in monospace, on a small slip — 06, 21, 27.
5. Explanations hang off numbered callouts in filled circles — 21.
6. Tables are ruled in black hairlines, with a lowercase x for "allowed" — 23, 07.
7. Cerbie is flat, either ink, never outlined, and may be cropped by an edge — 12, 14.
8. Other people's marks keep their own colours — 19, 30.

Three territories (one sentence each):

- **A. The gate sign** (from the marks: 20, 14, 03, 12): the whole first screen is the yellow of the app icon, lettered in a heavy squared slab like the wordmark (Changa One), with Cerbie black and giant at the edge and a tooth-cut bottom edge. Board: `boards/a.png`.
- **B. The manual** (from the documents: 21, 23, 22, 31): the page is a page of the docs — white paper, the yellow header bar, the docs' Roboto set tall and tight, the check drawn as Fig. 1 with numbered callouts and black hairlines, yellow used only as a highlighter on the undecided line. Board: `boards/b.png`.
- **C. The frieze** (from the name and the illustrations: 26, 05, 04, 02): cream ground, a black band edged with teeth running the full width, a procession of written requests walking along it to a yellow Cerbie, with a carved serif (Young Serif) above. Board: `boards/c.png`.

Chosen, and which test decided: **not yet chosen.** The lead may not choose its own board. Boards are handed back for a blind chooser.

The lead's notes for the record, not a choice: A's figure is the headline, with the mascot crossing the corner; B has two near-equal masses (headline and figure) and the mascot is small, which shrinks a Keep item; C's figure is the band, and the mascot is medium.

## Look block      (template in craft.md) — to be written after the choice
## Ornament block  (template in ornament.md) — to be written after the choice
## Wow             (template in wow.md) — to be written after the choice

## Plan — step 5, not started

## Pre-build check (twelve lines) — step 5, not started

## Status

boards ready
