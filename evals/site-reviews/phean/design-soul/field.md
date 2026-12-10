# Field: Phean

Scout: done by the lead in sequence (no subagents). Self-review.
Captured 10 December 2026 with `scripts/capture.js` (1440 and 390) unless noted.

## Capture paths
Subject (`captures/subject/`):
- Home: `../before/before-*.png`, `before-text.txt` (9 Dec). Reduced-motion section crops: `sec-d-*.png`, `sec-m-*.png`, `sec2-hero.png`, `sec2-timetable.png`. Note: the full-page `before-desktop-full.png` shows long blank bands where scroll reveals never fired; the section crops are the reliable view.
- Docs overview `docs-*`, Getting started `docs-getting-started-*`, Security `docs-security-*`, Blog index `blog-*`, Founder post `blog-introducing-phean-*`, Sign-up `sign-up-*`, `llms.txt`, `connect.md`, `phean-icon.svg`, `hero-light-1600.webp`, `decisions-800.webp`.
- No pricing page exists in the nav (none found). No about or careers page. GitHub repository not reachable (github.com not on the allowlist): readme not seen.

Cohort (`captures/cohort/`): `permit.io-*`, `okta.com-*`, `cerbos.dev-*`, `openfga.dev-*`.
Unreachable (refused by the network, not described): linear.app, asana.com, humanlayer.dev, trello.com. These are the nearest competitors and substitutes for an agent task ledger (a tracker, a human-in-the-loop approval tool). Their absence is the biggest hole in this map.

## Which cohort, honestly
The reachable sites are agent-governance and authorization neighbours, not task ledgers. They are the cohort in the sense that matters here: the same founder's family (Permit.io, tier 4) and the security/identity vendors now selling "control over AI agents" to the same technical buyer. They answer "who else claims to put a person in charge of agents?" They do not answer "what does a task tracker page look like." The substitute (ten agents in ten chat windows, doing nothing) cannot be captured; the subject itself describes it.

## Cohort table
| Site | First-screen claim (verbatim) | Main action | Hero shows | Ground / accent / type / image | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| permit.io (family) | "Runtime Access Control for the AI Era." | Start building; Talk with our engineers | Generated photo-illustration: a shiba before a castle town | dark photo / violet-purple gradient button / geometric sans, one coloured line / generated illustration | GitHub stars in nav, SOC 2 line, "Shipped by developers at…" logos | the dog mascot in a fantasy scene |
| okta.com (incumbent) | "Bring agents out of the shadows" | Dive deeper; Contact sales | Staged photo of two people at a desk, neon star shapes | deep blue-violet / electric blue / light sans / stock-style photo with glow stars | coalition, product tabs, phone number | sheer scale of nav, a phone number at the top |
| cerbos.dev (challenger) | "Authorize every identity. Govern every action." | Book a demo; Try Cerbos | Centred head, tabbed product card with a mascot | white / black buttons, pale yellow wash / grotesk / mascot plus UI card | GitHub stars, tabs for Security/Engineering/IAM | a black cat-like mascot in yellow |
| openfga.dev (open source) | "OpenFGA, Fine-Grained Authorization" | Quick start; Join us on GitHub | A neon dot-matrix diagram | near-black / neon green / geometric sans / abstract geometry | GitHub count, "Adopted by teams at" | runs in Docker in the first scroll |
| **phean.ai (subject, put last)** | "AI agents do the tasks. You make the calls." | Create a workspace; See how decisions work; copy `claude mcp add …` | A claymation-style generated scene: three lilac figures push an ember boulder up a hill, with the product's Decisions page floating below | bone paper `#f3efea` / periwinkle `#414c9c`, apricot `#f7a55f` / Bricolage Grotesque over Inter / generated 3D illustration plus built product panels | none: no logos, no numbers; an MCP command to copy | the command line in the hero; the name story (Sisyphean) told straight |

## Sameness map (counts of the 4 reachable cohort sites; subject noted separately)
| Convention | Count | Reason it exists | Load-bearing or habit | Subject |
| --- | --- | --- | --- | --- |
| Two buttons in the hero, one "talk/book/contact" | 4 of 4 | enterprise sales motion | habit for an MIT open-source product sold self-serve; load-bearing for the vendors | two buttons plus a command (self-serve) |
| A picture that is not the product (illustration, staged photo, geometry) as the hero's mass | 4 of 4 | AI and security are invisible, so a symbol stands in | habit | yes (the boulder scene) |
| A mascot or character | 2 of 4 (Permit dog, Cerbos cat) | warmth in a cold category | habit, but invested equity where it exists | yes (lilac figures, robots, an anime character) |
| Violet/indigo or electric blue as the brand signal | 3 of 4 | "tech" and "AI" coding | habit | periwinkle accent |
| Dark or saturated-dark first screen | 3 of 4 | "serious security" | habit | light (bone) first screen, dark middle band |
| Proof row (logos, GitHub stars, SOC 2) under or in the hero | 4 of 4 | buyer safety | load-bearing for vendors; the subject has no such proof | absent |
| "AI agents" named in the headline | 3 of 4 | the season's keyword | habit | yes |
| Product UI shown on the first screen | 1 of 4 (Cerbos card) | developers want to see the thing | load-bearing | yes, below the fold line at 1440 |
| Navy/neon glow and blurred halos | 2 of 4 | "future" | habit (spent) | soft violet/ember halos behind panels |
| Generated baseline (below) | n/a | | | |

## The generated baseline
What a model makes from "landing page for Phean, a decision center for AI agents, MCP": a pale or near-black ground with a violet-to-blue glow; a centred or split hero saying "The command center for your AI agents"; a floating dashboard mock with cards, a glowing orb or sparkle; a logo row of AI tools; three feature cards (Capture / Claim / Decide) with icons in tinted tiles; 01/02/03 steps; a code block in mono; a testimonial; a dark closing band "Ready to put your agents to work?"; a four-column footer. The current phean.ai already avoids the testimonial and the logo claims, but shares the split hero with illustration, the 01/02/03 steps, the bento feature grid and the floating panels with halos.

## Self-portrait (inference.md, one line each)
| Looked at | Observed (quote) | Reading | Tier / confidence |
| --- | --- | --- | --- |
| Largest type | "AI agents do the tasks. You make the calls." | the split of labour is the product | 2 observed |
| Nav order | Product, Use cases, Agents, Docs, Blog / GitHub, Sign in, Get started. No pricing. | self-serve, open source; not selling to procurement | 2 observed; inferred-high on "not enterprise" |
| Main verb | "Create a workspace", plus a `claude mcp add` command in the hero | a sale starts when an agent connects; the agent may be the first visitor (`llms.txt`, `connect.md`, "agents read /connect.md") | 2 observed; inferred-high |
| Customers shown | none | too new (launched 20 Nov 2026) | 2 observed |
| Docs vocabulary | "capture, claim, ask, complete, remember", "request_input", "handBack", "swimlanes", "stages" | the audience writes and runs agents; expert | 2 observed |
| What the blog celebrates | "The agent proposes; the human disposes." "Why are we still the data-entry clerks?" "the server enforces it, not a prompt asking nicely" | the pride is the split and its enforcement | 2 observed |
| Least polished writing | founder post: "questions, comments, insults, whatever comes to mind" | a dry, plain-spoken engineer; jokes once (Camus line) | 2 observed |
| What is shown | built product panels with sample data; generated clay scenes of a boulder | trusts the product, but leans on the myth for warmth | 2 observed |
| On every page | mark (ember ball on a slope), periwinkle button, bone paper, Bricolage heads | candidate equity | 2 observed |
| Only this site, even badly | an MCP command and an agent-readable `connect.md` offered on the first screen; a timetable where "Late work is loud" | the agent is a reader of the site too | 2 observed |
| Conspicuously absent | logos, stars, numbers, pricing, "book a demo" | a refusal worth keeping: no invented proof | 2 observed |

**The gap.** The site says Phean is a "decision center" and spends its first screen on a myth illustration and five floating panels. The evidence (docs, founder post, the Decisions page itself) says the product is narrower and sharper: a ledger agents write, and one page where a person answers one question at a time, with options, facts and a recommendation, by number key. The page describes the call; it never lets you make one where the eye lands. That gap is the commission.

## Equity audit (proxy for equity, not measured)
| Asset | Persistence | Prominence | Cohort uniqueness | Keep? |
| --- | --- | --- | --- | --- |
| Mark: ember ball on periwinkle slope | nav, footer, favicon, product chrome | small, every page | unique | keep, as captured |
| Name story: "Phean is short for Sisyphean" | home section, founder post, footer link "Why Phean" | a full band | unique | keep, restaged |
| Headline "AI agents do the tasks. You make the calls." (and variants) | hero, blog title, footer, meta, llms.txt | the largest type | phrase is ownable; "AI agents" opener is common | keep the words |
| Periwinkle `#414c9c` + apricot `#f7a55f` signal | buttons, Decisions badge, chips | high | Permit and Okta use violet/blue; apricot as the "waits on you" signal is particular | keep, with the apricot given a job |
| Bricolage Grotesque display | every head | high | Hallmark catalog uses it (Editorial); no reachable peer | keep (wordmark and display; see soul.md) |
| Bone paper `#f3efea` | site and docs | ground | unique in this cohort | keep |
| Clay illustration figures and boulder | home only (5 to 7 scenes), not in docs | large | mascot-like; peers have mascots too | not lead; see verdict |
| Numbered option chips "1 2 3" on decisions | home Decisions renders, product | medium | unique; also a real keyboard affordance | keep and promote |
| The MCP command in the hero | home | medium | unique | keep |
