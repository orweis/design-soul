# Brief: AuthZed (authzed.com home page)

Kind of page: story (a sales home page for a developer infrastructure product), with one list part (use cases) and a link directory (footer).

## Material (ten facts)
1. A relationship is written `document:readme#editor@user:emilia`; groups nest: `document:readme#editor@team:engineering#member` (docs, Relationships).
2. The API verbs on the home page: CheckPermission, LookupResources, WriteRelationships.
3. ZedTokens "guarantee consistent permission reads, so a user who just lost access cannot slip through on a cached result" (home).
4. The New Enemy Problem, quoted from the Zanzibar paper §2.2 in their docs: Alice removes Bob from a folder, then new documents land in it; Bob must not see them (docs, Zanzibar).
5. Consistency is chosen per request: minimize_latency, at_least_as_fresh, at_exact_snapshot, fully_consistent (docs, Consistency).
6. "How ChatGPT enforces permissions across 37 billion documents" (home, OpenAI case study).
7. "Most optimized production deployments achieve sub-25ms permission checks at millions of queries per second" (home).
8. One SpiceDB between your services (Web app, API, Search, AI agents, MCP servers, Admin UI) and your IdPs (Okta, Auth0, Entra ID, Cognito): "Define permissions once; enforce them everywhere." (home).
9. Agent example in their own code: before `agent:support-bot` invokes `tool:search_docs`, check it may (home).
10. Founded by Jake Moshenko, Joey Schorr, Jimmy Zelinskie (met on Google's APIs team in 2010, then founded Quay); "We're 100% focused on authorization." (about). Open source SpiceDB, Apache-2.0; Cloud "Deploy a permissions system for $2/hr*" (pricing).

Native object: **the relationship** — one line of `resource#relation@subject`.
Its states: written · checked · deleted (revoked) · and, for every service, fresh or stale relative to a ZedToken.
The sentence only they say: "a user who just lost access cannot slip through on a cached result."

## Keep (amplify or carry; first-screen controls ticked off when built)
- Logo `authzed-logo-multi.svg`, top left — carry. [ ]
- Gradient orange #ffb370 → pink #f9808a → purple #6242e0 on the headline's second line — **amplify**: it becomes the signal (a relationship that is live).
- Dark plum ground #0c050f / surfaces #16131c — carry.
- Inter for prose, JetBrains Mono for machine text and the letter-spaced uppercase buttons — carry.
- Gradient-outlined pill buttons "BOOK A DEMO" — carry.
- Announcement bar: Base Layer EP 06 "Listen now" + github.com/authzed/spicedb ★ 7270 — carry. [ ] [ ]
- Nav: Platform, Deploy, Use Cases, Resources, Docs, Pricing, What's New, Sign In, Book a demo — carry (dropdowns become direct links to their hub pages). [ ]x9
- Theme toggle — carry (light variant from the brand's own light tokens). [ ]
- Chat bubble (HubSpot widget) — retire, replaced by "Talk to an engineer" contact link in the ending (widget cannot run offline).
- "Learn more" hero button — carry as the secondary "Run SpiceDB locally" + "How it works" anchor.
- Customer marks: OpenAI, Zoom, Workday, National Bank, Modal, Anyscale, Redpanda, Turo, Matillion, Reddit — carry, real files.
- Three case studies (OpenAI 37B, Turo, Redpanda) with named quotations; testimonials Matillion, OpenAI, Reddit — carry.
- The hub diagram (services → SpiceDB ← IdPs) — **amplify**: it is the view of the thing and the signature object's cast.
- The TS code sample (CheckPermission for agent:support-bot) — carry, compressed.
- Six use cases in Collaborate / Govern / Query — carry, set as relationships.
- Managed-cloud feature six (engine, scale, updates, audit, patches, pager) — carry, compressed.
- Badges: SOC 2, CNCF, KuppingerCole Rising Star 2025 — carry, real files.
- Newsletter + full footer directory — carry.
- Voice: plain, engineer-to-engineer, a little dry ("Stop carrying the pager", "No change-window war room") — carry.

## True (fact — source)
- 7270 GitHub stars — home page announcement bar (capture, Dec 2026).
- 37 billion documents, ChatGPT — home, /customers/openai.
- sub-25ms checks at millions of QPS (most optimized deployments) — home.
- Quotations: OpenAI MTS ×2, Adam Safran (Turo), Santiago Jimenez Giraldo (Redpanda), Gautam Pachnanda (Matillion), Braden Groom (Reddit) — home, verbatim.
- New Enemy Problem, Alice/Bob/Charlie — docs /docs/spicedb/concepts/zanzibar, quoting Zanzibar §2.2.
- Consistency levels and ZedTokens — docs /docs/spicedb/concepts/consistency.
- "$2/hr" deploy — /pricing (with asterisk; not used on page).
- Founders, "100% focused on authorization" — /about.
- Apache-2.0 — /pricing.
- Badges — real files from home footer.

## Art (the brand's own pictures, and where each appears)
The brand has no illustrated world: its art is the gradient mark, the gradient headline and its own diagrams (hub diagram; AI request flow User → Agent → MCP → RAG → App backend). No generated pictures.
Opening: the hub, drawn as the revocation board, with the gradient on the live relationship.   Peak: the same board, full width, stale vs fresh — the one red.   Ending: the board again, every service agreeing, logo mark in the closing line.

## Three lines
The one action (old first screen had ~16 exits: Listen now, GitHub, logo, 6 nav, What's New, theme, Sign In, Book a demo ×2, Learn more, chat): **Book a demo**. Secondary, ranked below: Run SpiceDB locally (open source).
The alternative / villain: authorization code rebuilt inside every service, each with its own permission cache — the stale cache that still says yes.
The problem — external: permission logic copied across web app, API, search and now AI agents.   internal (as copy): "The bug you lose sleep over is the one where someone you removed still gets in."   philosophical: revoked should mean revoked — everywhere, at once.

## Idea
Three candidates (truth → what the page does):
- A (behaviour): Removed access must be removed everywhere at once → the page follows one revocation until every service refuses together.
- B (material): Every permission is a written relationship → the page is written in relationships; each section adds one, and the last check walks them.
- C (layout): Define once, enforce everywhere → the page is the hub; each section is another service plugged into the same SpiceDB.
Tests: phone — all three sayable. Swap — C fits any central authz vendor (Permit, Oso): style. B fits OpenFGA (same Zanzibar tuples) half way. A is the strongest swap: ZedTokens and "a user who just lost access cannot slip through on a cached result" are AuthZed's own words. Ten questions — A: table (services × fresh/stale), button (the next write), quotation (said at a moment on the timeline), number (37B as the number of checks that must agree), empty state (service not yet answered: "…"), picture (the board), section break (a ZedToken stamp), footer (last token), phone (board stacks as a column), last screen (all six agree) — 10. B — 8. C — 6.
Chosen, and why by the middle frame: **A**. Its dullest frame (the six managed-cloud features) became the revocation's path through AuthZed Cloud, one feature per stop, and still reads as the same object. B's middle turned into a mono list of tuples (the "page as a file" habit), needed invented relation names for every use case, and its ending ("Yes.") was the single-word habit. B's one good move — a use case is one relationship changing — is carried into A's use-case section.
Rules — shape: one relationship line on top, the six services as columns beneath it (the board).   behaviour: relationships are written or struck; the services answer underneath, together, at one ZedToken.   limit: no icon cards, no sliding logo belt, no stat band, no left-edge timeline; mono only for what a machine prints (relationships, tokens, service names) and the brand's buttons.   signal: the brand gradient = a live relationship and the one action; teal (their own diagram "hit" colour) = a correct refusal; red (their diagram "miss") = a stale yes, used only at the peak.   voice: dry, engineer to engineer, present tense — "Bob is out. Every service knows." 

## Signature object
What it is: the revocation board — one relationship line set large, struck when deleted, with the six real services from the home-page hub beneath it, each showing its answer to "can bob view the new file?".
Opening state (first screen): the line `folder:finance#viewer@user:bob` just struck; six services, answers pending ("…").
Decisive state (peak): New Enemy staged: a new document lands in the folder. Left half, a homegrown cache: three services still answer yes (the only red on the page). Right half, SpiceDB at the ZedToken: six no.
Answered state (ending): the first screen's board at the same size, six "no" at one ZedToken, and the next line to write is the visitor's — "Book a demo" sits as that line.
Sameness check: considered "text left / dark panel right ending in DENY" — avoided: the board is full width under the headline, and its verdict is six services agreeing, not one DENY. "Page as file in monospace" — avoided: prose in Inter, mono only for relationships, tokens and service names (as on their site). "Hard cut to dark at the turn" — the ground is already dark (brand); the turn is a change of *viewpoint* (from SpiceDB's to a homegrown cache's), not of ground. "Centred headline two buttons" — headline is left on a two-line grid. "Dark band of stats / 3 boxed cards / logo strip" — logos carried as a static row of real marks inside the proof frame, not sliding.

## Plan
Six sentences:
1. Once, your product's permissions lived in the code of each service that needed them.
2. Every day, each copy (web app, API, search, and now agents and MCP servers) keeps its own cache, and the bug you lose sleep over is the one where someone you removed still gets in.
3. Until you write each relationship once, to SpiceDB, and every service asks it the same question.
4. Because of that, agents, RAG pipelines and tenants inherit the same answers; and AuthZed runs it, so your team stops carrying the pager.
5. Until finally, the hardest case, Zanzibar's New Enemy, is answered: a user who just lost access cannot slip through on a cached result.
6. Ever since, removed means removed, everywhere at once, and the next relationship to write is yours.

Objections and published counters:
| Objection | Counter (published) | Rung |
|---|---|---|
| "We can build this ourselves" | OpenAI MTS: "We decided to buy instead of build early on…"; six out-of-step copies drawn beside one store | 2, 5 |
| "How hard is it to wire in?" | the real CheckPermission sample from the home page; IdP-agnostic (Okta, Auth0, Entra ID, Cognito) | 5 |
| Fit for AI | "How ChatGPT enforces permissions across 37 billion documents" + OpenAI quotation | 1, 2 |
| "Is it correct under load?" | New Enemy / ZedTokens (Zanzibar paper, docs); "sub-25ms … millions of queries per second" | 5, 1 |
| "Who runs it?" | Turo, Adam Safran: "not carrying the pagers"; SOC 2 badge | 2, 3 |
| Lock-in / price | Redpanda quotation on openness; SpiceDB Apache-2.0, free self-hosted; Pricing link | 2, 3 |

Beat table:
| # | Section | Sentence | Objection | Board state | Figure | Ground, density | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|
| 1 | First screen | 1/3 | — | opening: line struck, six answers "…" | the struck relationship | plum, open | 1 | columns continue |
| 2 | Six copies | 2 | build it ourselves | villain: each column its own copy, each a different age | six caches out of step | surface, dense | 1 | columns converge |
| 3 | One SpiceDB | 3 | effort | six columns meet one line (SpiceDB), IdPs beyond; real code compressed | the hub as the board | plum, open | 1 | AI columns lit |
| 4 | For AI | 4 | fit for AI | agent + MCP columns ask; 37 billion alone | "37 billion" | surface, open | 1 | — |
| 5 | **Peak**: New Enemy | 5 | correctness | decisive: stale cache yes (only red) vs SpiceDB no ×6; Replay | two lanes, full bleed | plum, densest, rule broken | 1.3 | struck line again |
| 6 | We run it | 4 | ops | the revocation's path through Cloud, features as stops | the path | surface, open | 0.8 | Turo quote |
| 7 | Use cases | 4 | fit | each use case = one relationship written or struck | six lines | plum, dense | 1 | — |
| 8 | Open source + company | 4 | lock-in, trust | SpiceDB mark, voices, marks in the board's grid | Redpanda quotation | surface, open | 1 | — |
| 9 | **Ending** | 6 | — | answered: six "no" at one ZedToken; Book a demo is the seventh column | the board | plum, open | 1 | footer |
Turn: section 5, viewpoint (from SpiceDB's side to a homegrown cache's) plus time (three moments). Peak kind: the thing the visitor can work (Replay), complete when still. Grounds alternate plum/surface; no hard cut. Silent beat dropped (optional).

First and last frames, as a pair:
- First: "Authorization infrastructure for the AI era" · "Bob just lost access to the finance folder. Does every service know?" · `folder:finance#viewer@user:bob` struck · six columns "…" · BOOK A DEMO / Run SpiceDB locally.
- Last: "Removed means removed. Everywhere, at once." · the same line struck, ZedToken shown · six columns "no" · a seventh column: BOOK A DEMO. Same type size and share of screen.

Reference blocks — carried: hub (as board), managed-cloud features (as path), use cases (as relationships), quotations (one alone; two in the grid), customer marks (static rows in the grid). Compressed: code sample. Moved below ending: mission/careers line, newsletter, badges, full footer directory.

## Pre-build check (eight lines)
1. Idea: removed access must be removed everywhere at once, so the page follows one revocation until every service refuses together.
2. Object: the revocation board. Opening: struck relationship, six answers pending. Decisive: stale cache yes vs SpiceDB no at the New Enemy. Answered: six no at one ZedToken.
3. Action: Book a demo, on the first screen beside the board, and as the seventh column of the answered board.
4. Internal line: "The bug you lose sleep over is the one where someone you removed still gets in."
5. Middle: 2 → six out-of-step copies; 3 → the columns meet one store + real code; 4 → agent/MCP columns + 37 billion; 6 → features as stops on the path; 7 → use cases as relationships; 8 → open-source mark and named voices in the board grid.
6. Pair: above.
7. Brand art: logo and gradient at the opening (headline, live line); the gradient broken by the one red at the peak; the gradient button inside the answered board at the ending. Their hub diagram is the board.
8. A rival built this way (OpenFGA, Permit) would show one tuple and one ALLOW/DENY; this page shows six of the visitor's services agreeing at one ZedToken against a stale cache — consistency, AuthZed's own claim and its own word.

## Revision (after outside critique, word "composed")
New order: 1 first screen → 2 six copies → 3 one SpiceDB → 4 PEAK New Enemy → 5 37 billion, then the agent request drawn as the board (the old AI diagram restored: User → AI agent → MCP server → RAG retriever → App backend, each edge a SpiceDB call) → 6 we run it: Bob's one relationship in three true stops (written, checked, logged) + one sentence for migrations/patches/pager + Turo → 7 use cases on one six-column grid with Learn how links → 8 open source + Redpanda/Matillion/Reddit voices (logo wall cut; marks moved beside quotes; Anyscale into the first-screen row) → 9 ending.
Peak now sits at about 30% down, earlier than the 50–75% rule: the critic's order wins (process.md).
Gradient type only on the first and last headlines. Grounds: bg, alt, bg, alt (peak), bg, alt, bg, alt, bg.

## Status
final
