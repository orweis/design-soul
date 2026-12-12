# Brief: Cerbos (cerbos.dev home page)

Kind of page: story (marketing home for an authorization platform), with a reference tail (links index, "What is Cerbos?") below the ending.

## Material (ten facts)
1. With no policy loaded, the PDP denies everything: quickstart response is all `EFFECT_DENY`, "even the ones that belong to him" (docs, Quickstart).
2. Policies are YAML files, one policy per file: `resourcePolicy`, `derivedRoles`, CEL `condition.match.expr` (docs).
3. A request is principal + resource + actions; the answer is one effect per action (CheckResources API).
4. An explicit `EFFECT_DENY` rule overrides allows (verified: cerbos 0.58.0, our sample policy).
5. "< 1 ms decision time"; "Sub-millisecond" (home page).
6. PDP is open source, stateless, runs in your environment: cloud, on-prem, air-gapped; GitHub 4.7k stars (home page, read 11 Dec 2026).
7. Four parts: Hub (PAP), Synapse (enrichment), PDP (decision), PEP SDKs (enforcement) (home page).
8. Every decision logged: who, what, when, which policy, policy version lineage (home page).
9. Price: PDP free forever; Hub PoC $0/month up to 100 monthly active principals; Development from $25/month; Production from $933/month (pricing page).
10. 4G Capital: "$264k saved per year by switching authorization services" (case study); Utility Warehouse: "millions of times a day" (Rob Crowe).
11. Their CPO co-chairs the OpenID AuthZEN working group; recognised since 2021 (home page).

Native object: **the decision** — one principal, one resource, a row of actions, each answered ALLOW or DENY.
Its states: all DENY (no policy) → answered per policy → one identity revoked by one added rule.
The sentence only they say: "Your IdP authenticates. Your IGA provisions roles. Cerbos controls what identities actually do." Plus the docs' default-deny line.

## Keep
- Mascot in yellow shield (`cerbos-shield.svg`), large on first screen — **amplify** (it becomes the corner of the grid, and is at opening, peak, ending).
- Logo with Christmas hat (`cerbos-xmas.svg`), as live today — carry.
- Yellow #FFC11E, near-black #161616, Poppins, Fira Code — carry.
- Headline "Authorize every identity. Govern every action." — carry, as the grid's own heading.
- The ✓/✗ chip drawing hand from the hero art — amplify: becomes the cell style.
- First-screen controls: ebook banner [x], GitHub 4.7k [x], Solutions/Product/Resources/Pricing [x], Try Cerbos [x], Book a call [x], Book a demo [x], Security/Engineering/IAM tabs → merged into the "for teams" links below ending [x].
- Customer logo strip — carry (real files). Compliance badges — carry (real files). Rob Crowe portrait + quote — carry. Other quotes — below ending. Awards — below ending as text.
- "What is Cerbos?" paragraph and footer link index — carry, below ending.

## True (fact — source)
- All facts above, sources as listed. Sample policy and all three grid states were run on cerbos 0.58.0 locally; the grid shows exactly what it returned.
- Quotes verbatim from home page: Rob Crowe (Utility Warehouse) x2, Steve High (Complex), Karen Kim (Human Managed), Chuck Hardy (Salesroom), Edgar Rivera (4G Capital).
- "Define AI agent and MCP boundaries before they go live. Revoke access in seconds through policy." (home page)

## Art
Opening: mascot shield in the grid's corner cell, large.  Peak: mascot on yellow ground beside the revoked row.  Ending: same corner cell, mascot, answered grid.

## Three lines
The one action: **Book a demo** (/workshop). Old first screen had 11 exits. Try Cerbos (free) stays as a text link beside it; Book a call in nav merged into it.
The alternative / villain: authorization written in-house as if-statements scattered through every service (their words: "Replace scattered if-statements with a single function call"; "Skip the 12 months build time").
The problem — external: rules for who-can-do-what are spread across services, and AI agents now inherit users' permissions.  internal (as copy): "Ask who can approve an expense. If the answer starts with grep, nobody really knows."  philosophical: what an identity may do should be decided in one place, readable, and on record.

## Idea
Three candidates:
- A (material): Cerbos says no until a policy says yes → the page is one decision grid, filled in by a real policy as you scroll.
- B (layout): Cerbos sits between login and action → every section split by a yellow gate column with the mascot in it.
- C (behaviour): policies change without deploys → the page is one YAML file edited section by section.
Chosen: **A.** B's middle frame was a "vs" in a yellow stripe — decoration. C is the page-as-file habit. A's dull middle (generic engines vs Cerbos) stayed a grid and read naturally.
Rules — shape: the grid cell (principal × action).  behaviour: cells answer (deny → allow) as policy lines are added.  limit: no dark ground, no gradient, no icon tiles; mono only for things Cerbos prints.  signal: yellow = allowed (the brand colour means "yes"); red only for a revoked cell.  voice: plain, engineer to engineer — "No policy, no access."

## Signature object
What it is: the decision grid for one expense report (EXP-2291, owner maria): rows Employee (owner) / Manager / Auditor / AI agent acting for maria; columns view / approve / export / delete. Mascot in the corner cell.
Opening state: 16 cells, all DENY, "policies: none".
Decisive state (peak): one added rule (`EFFECT_DENY`, roles `ai_agent`) — the agent row turns red DENY across; on a full yellow ground. A toggle lets the visitor add/remove the rule; static state shows it added.
Answered state (ending): the same grid, same size, answered by the policy; a fifth row "You" whose cells hold Book a demo.
Sameness check: grid of verdicts is the category's obvious demo; kept because it is Cerbos's own register (CheckResources response, its default-deny quickstart), it is light not dark, the headline sits inside the grid rather than left of a panel, and the mascot owns the corner. No 01/02/03, no dark stats band, no logo slider, no closing CTA band (the grid is the close).

## Plan
Six sentences:
Once, login was where security stopped: the IdP said who you were. Every day since, what each identity may do has been decided in if-statements scattered across services, and nobody can say who can approve what. Until AI agents arrived, acting for users and inheriting everything they could do. Because of that, teams moved the decision into one place: YAML policies, a stateless PDP beside every service, every answer logged. Until finally an agent oversteps, and one added rule turns it away everywhere, in seconds. Ever since, every identity and every action has an answer on record — and the next row is yours.

Objections and published counters:
| Objection | Counter | Rung |
|---|---|---|
| Effort: "a rewrite of our auth" | quickstart: one docker command, two YAML files; "five-minute job" (Karen Kim) | 5, 2 |
| Trust/latency: "a network hop in every request" | open-source, stateless, runs beside your service, <1 ms; "call it a hundred times during a request" (Steve High) | 3, 2 |
| Timing: "why now" | AI agents inherit permissions (their published problem list) | 6 |
| Compliance | decision logs with policy version; SOC 2, ISO 27001, HIPAA etc. badges; Rob Crowe quote | 1–3 |
| Price | PDP free forever; Hub $0 PoC; from $25; 4G Capital $264k/yr saved | 1, 3 |

Beat table:
| # | Section | Sentence | Objection | Grid state | Figure | Ground/density | Height |
|---|---|---|---|---|---|---|---|
| 1 | First screen | Once | — | all DENY, policies: none | grid + mascot | white, open | 1 |
| 2 | Logos | Once | trust | logos set in grid cells | logo row | white, calm | 0.3 |
| 3 | Scattered | Every day | effort (why change) | same grid, each cell "?" pointing to a different file | ? grid beside code | warm cream, dense | 1 |
| 4 | Agents | Until | timing | agent row copies employee row (inherited) | agent row | white, open | 0.8 |
| 5 | Policy | Because | effort/fit | YAML beside grid; each rule lights its cells | policy file | white, dense | 1.2 |
| 6 | Path | Because | latency/trust | one check through PEP→PDP→log, four parts as cells | the path | cream, open | 0.8 |
| 7 | **Peak** (turn: ground + working control) | Until finally | control of agents | agent row revoked, red | big grid | **yellow**, full | 1 |
| 8 | Record | Ever since | compliance | each cell becomes a log line | log rows + badges | white, dense | 1 |
| 9 | Price | Ever since | price | plans as a row of cells | price row | cream, calm | 0.6 |
| 10 | Ending | Ever since | — | answered + You row with action | grid + mascot | white, open | 1 |
| below | quotes, use cases, links, What is Cerbos | — | reference | — | — | calm | — |

First and last frames, as a pair: Left/top: "Authorize every identity. Govern every action." over a 4×4 grid of DENY, mascot in corner, "policies: none". Last: same grid, same size, answered; heading "Every identity authorized. Every action governed."; row 5 "You" holds Book a demo.
Reference blocks: comparison table → carried inside §5 as two answers for one row each? → compressed to a 5-row grid in §6; integrations → compressed into §6 line; quotes → one at §6, one at §8, rest below ending; awards, use cases, team links, footer index → below ending.

## Pre-build check
1. Idea: Cerbos says no until a policy says yes, so the page is one decision grid that a real policy answers as you read.
2. Object: the expense-report decision grid — all DENY; agent row revoked by one rule; answered with a "You" row.
3. Action: Book a demo, in the first screen under the headline and inside the "You" row of the last grid.
4. Internal line: "Ask who can approve an expense. If the answer starts with grep, nobody really knows."
5. Middle: §3 effort-why-change: grid of "?" with file paths; §4 timing: inherited agent row; §5 effort: YAML lighting cells; §6 latency: path of one cell; §8 compliance: cells to log lines; §9 price: plans as cells.
6. Pair: 16 DENY + headline ↔ 16 answered + "You" row + action.
7. Brand art: mascot shield in corner at opening, big on yellow at peak, corner again at ending; logo in header.
8. Unlike the rival's page (e.g. a generic policy-engine site): the grid is answered by a real Cerbos policy whose YAML is on the page, starts from Cerbos's documented default deny, and is guarded by its mascot in its yellow.

## Status
final (revised once after outside critique)

## Revision (after critique: "composed")
New order of the beats: first screen (all deny) → logos → today (one grid that merges the old §3 and §4: file paths and "?" for three people, "inherits maria" in the agent row, with the AI problem lines beside it) → one file (YAML plus the grid with rule numbers) → request path (SDK call asks, PDP answers, Synapse feeds context, Hub above) → three quotes → price (the open-source PDP set apart from the Hub plans) → peak (revoke) → record → ending (the "you" row is the last thing before the footer).
Moved or cut: the second Rob Crowe quote is gone. The link columns and the awards line moved into the footer.
Right column: one edge at x=888 in every two-column frame.
The mascot now stands outside the grid as its guard, so the header row is a normal height.
