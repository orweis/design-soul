# Score: AuthZed (authzed.com home page)

Opens with: a promise (headline and a figure: one check walked through the graph)
Body: story with a list inside (the six use cases, carried as six paths)
Scope: rebuild
Copy: may be rewritten (owner's quotations and product names kept verbatim)

## 1. Look

`look.js` on https://authzed.com, 10 December 2026: 10 screens, 9 sections, dark ground all the way (value range 0), density range 0.13 (one texture), 11 boxes in the first two screens, 5 rows of equal items, worst frame 6 left edges, phone header 145px (announcement bar + nav). The page is the category's uniform: dark, gradient headline ("for the AI Era" in orange-pink-purple), boxed logo strip, glowing code panel, grids of equal cards, a gradient-bordered closing band.

### Material (ten facts, no adjectives)

1. SpiceDB stores permissions as relationships, written `document:readme#editor@user:emilia` (resource type:id, relation, subject type:id). (docs, Relationships)
2. A schema declares definitions, relations and permissions computed from them: `permission view = reader`, where `reader: user | team#member`. (docs)
3. A check (CheckPermission) answers whether a subject has a permission on a resource; the other two APIs named on the home page are LookupResources and WriteRelationships. (home page)
4. ZedTokens guarantee consistent permission reads, "so a user who just lost access cannot slip through on a cached result" (the New Enemy problem). (home page; spicedb page)
5. SpiceDB is inspired by Google's Zanzibar paper; "built on the same principles that power Google Drive and Cloud IAM." (home page)
6. SpiceDB is open source, Apache-2.0, github.com/authzed/spicedb, 7,270 stars on 10 Dec 2026; latest release v1.57.1. (home page header; spicedb page)
7. OpenAI: "How ChatGPT enforces permissions across 37 billion documents" (case study title). (home page)
8. "Most optimized production deployments achieve sub-25ms permission checks at millions of queries per second." (home page)
9. Storage is pluggable: in-memory, Spanner, CockroachDB, PostgreSQL, MySQL. (spicedb page)
10. AuthZed runs it four ways: Open Source (free, Apache-2.0), Cloud ("Deploy a permissions system for $2/hr"), Dedicated Cloud, Self-Hosted (annual licence). (pricing page)

Native object: the relationship, `resource:id#relation@subject:id`, and the path of relationships a check walks.
Its states: written / deleted; a check answers has permission / no permission (or conditional, with caveats); a read is fresh at a ZedToken or stale from a cache.
The sentence only they say: "a user who just lost access cannot slip through on a cached result."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| AuthZed logo (multi-colour mark + wordmark) | carry, real file, header left |
| Brand colours orange #FFB471 / coral #F0546C / magenta #A43189 / purple #6242e0 | amplify: they become the one signal, "this path grants access" |
| Dark ground across the page | carry (the customers' marks are white files; it is their recognised ground). Not a cut, the whole page. |
| Inter + JetBrains Mono | carry; mono only for what SpiceDB prints |
| Announcement bar (Base Layer EP 06 podcast) and GitHub star count in the top bar | carry, compressed into one thin row; star count with date read |
| Nav: Platform, Deploy, Use Cases, Resources, Docs, Pricing, What's new, Sign In, Book a demo | carry every link; phone gets one row and a menu |
| Primary action BOOK A DEMO (orange outline) and LEARN MORE | carry Book a demo as the brand's button; "Learn more" replaced by "Try the Playground" (a real tool, more useful) |
| Customer marks (OpenAI, Zoom, Workday, Modal, Turo, Redpanda, Anyscale, Profound, Matillion, Heidi, Neo, spot.ai, National Bank, Calendly, Clear Street) | carry as real files, one still grid, not a belt |
| The code sample (agent check in TypeScript) | retire, replaced by the drawn check path in the first screen plus the real Playground capture: the same check, shown as what it does |
| AI section (agents, RAG, multi-tenant) | merged into the six paths, AI cases first |
| OpenAI, Turo, Redpanda case-study quotes; Matillion, OpenAI, Reddit story quotes | carry all as real quotations, with their marks |
| Managed cloud six benefits (engine, scale, updates, audit, patches, pager) | carry, compressed into one block "what we carry" |
| SpiceDB section with services → SpiceDB ← IdPs diagram | carry in the idea's shape: it is a graph already |
| Consistency / Performance / Schema trio | consistency becomes the peak; the other two join the SpiceDB beat |
| Six use cases with LEARN HOW links | carry as six drawn paths, each with its link |
| "We're on a mission to fix access control. Join Us." careers band | carry as one line in the ending |
| Newsletter field | carry in footer |
| Full footer link map; SOC 2, CNCF, KuppingerCole marks | carry |
| Chat bubble, cookie banner | retire (site machinery, not page content) |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Fine-grained permissions and infrastructure for AI and modern apps. Fully managed by the team that built SpiceDB." | home page | 10 Dec 2026 |
| "Your engineers have better things to build than authorization." | home page | 10 Dec 2026 |
| Relationship syntax `document:readme#editor@user:emilia` | authzed.com/docs/spicedb/concepts/relationships | 10 Dec 2026 |
| Schema `definition user {}` / `definition team { relation member: user }` / `definition resource { relation reader: user \| team#member  permission view = reader }` | same docs page | 10 Dec 2026 |
| CheckPermission, LookupResources, WriteRelationships | home page | 10 Dec 2026 |
| ZedTokens; "a user who just lost access cannot slip through on a cached result" | home page | 10 Dec 2026 |
| "sub-25ms permission checks at millions of queries per second" (most optimized production deployments) | home page | 10 Dec 2026 |
| Built on the principles of Google Drive and Cloud IAM; Google Zanzibar-inspired | home page | 10 Dec 2026 |
| Apache-2.0; 7,270 GitHub stars; v1.57.1 | home page, spicedb page | 10 Dec 2026 |
| Storage: in-memory, Spanner, CockroachDB, PostgreSQL, MySQL | spicedb page | 10 Dec 2026 |
| "Deploy a permissions system for $2/hr" (Cloud); Dedicated; Self-Hosted annual licence per region and vCPU; Open Source free | pricing page | 10 Dec 2026 |
| OpenAI: ChatGPT, 37 billion documents (case study); quote "We're ingesting billions of documents…" — Member of Technical Staff, OpenAI | home page | 10 Dec 2026 |
| Turo quote "…we're not carrying the pagers for the authorization itself." — Adam Safran, API Services Team Lead, Turo | home page | 10 Dec 2026 |
| Redpanda quote "Vendor lock-in was an issue…" — Santiago Jimenez Giraldo | home page | 10 Dec 2026 |
| Matillion quote — Gautam Pachnanda; OpenAI "buy instead of build" quote; Reddit quote — Braden Groom | home page | 10 Dec 2026 |
| Managed cloud six items (engine, scale, automated updates, audit logging, security patches, stop carrying the pager) | home page | 10 Dec 2026 |
| Six use cases and their one-line descriptions | home page | 10 Dec 2026 |
| AI: agents as first-class subjects with scoped, time-bound, audited access; RAG revocations reflected immediately; one schema handles ten tenants or ten thousand | home page | 10 Dec 2026 |
| Services (Web app, API, Search, AI agents, MCP servers, Admin UI) and IdPs (Okta, Auth0, Entra ID, Cognito) | home page | 10 Dec 2026 |
| Podcast: Base Layer EP 06: Ari Shamash on Your Agent Shouldn't Have Your Password | home page | 10 Dec 2026 |
| Playground capture (schema tab, relationships tab) | play.authzed.com, captured by me | 10 Dec 2026 |
| Customer marks, SOC 2, CNCF, KuppingerCole Rising Star 2025 files | authzed.com/assets | 10 Dec 2026 |

Ids in the drawn paths (emilia, eng, readme, support-bot) are example ids, labelled "Example" on the page; they follow the docs' own example (`user:emilia`, `document:readme`) and the home page's own code sample (`agent:support-bot`, `tool:search_docs`).

## 2. The idea

The one fact true here and of no rival: access is decided by walking written relationships, and SpiceDB promises that once one is deleted the next check knows (ZedTokens; the New Enemy problem). Policy engines (Oso, Cerbos, OPA) evaluate rules, not paths; OpenFGA has paths but not this team, this managed service or this consistency token.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Permissions are written as relationships → every heading is a real tuple; the page reads as a schema. | material | "The page is written in SpiceDB's own notation: each section is a definition." | Partly OpenFGA. And it is the skill's own "page as a file in mono" habit. | 6 (table, number, footer, phone, button weak, picture none) |
| B. Access is a path through relationships → the page draws one graph; each section adds edges, a check lights its path, and the peak deletes one. | drawing / behaviour | "Every part of the page is a little relationship graph, and when you remove one link the answer changes in front of you." | Policy-engine rivals no; OpenFGA could draw a graph, but not the ZedToken revocation peak. | 9 (table→paths, button→an edge you follow, quote→a customer node with its edge, number→label on an edge, empty state→an unconnected node, picture→the graph, break→an edge crossing the boundary, footer→the graph's leaf list, phone→the path stands vertical, last screen→the whole graph) |
| C. Every request is a question → each section opens with a check and its answer. | behaviour | "Each section asks can X do Y and answers it." | Yes, any authz vendor. A style. | 5 |

This skill's habits the chosen idea uses: none of the seven as a page shape. Mono appears only on node and edge labels (things SpiceDB prints). The page is dark, but it is the brand's own ground throughout, not a cut. The answer word at the peak (NO_PERMISSION) is set at the size of a node label, not giant.

Two-frame sketches made for: A and B (`sketches/a-*`, `sketches/b-*`).
Chosen: B. In the middle frame (the six use cases, the dullest block) A turned into mono label-and-value rows (Hallmark's "Spent" list), while B made each use case a short path of real types, which says more than the old card did. The sketch of B was on a pale ground; the build returns to the brand's dark because the customer marks are white files and the dark is theirs.

## 3. The rules

Hallmark's "Spent" list read before fixing these: "near-black with one neon accent", "mono labels", "eyebrow, tracked capitals". Response: the ground is the brand's, kept; the accent is not a neon but the brand's four-stop gradient and it means one thing; no eyebrows, no tracked capitals (the old page used both; retired); mono only inside nodes.

- Shape: the edge: a thin line between two typed nodes (`type:id` in a small rounded node), labelled with its relation. No cards, no boxes around sections.
- Behaviour: things connect. Every section reaches its content through an edge; a check walks a path and the path lights.
- Limit: Inter and JetBrains Mono only (theirs); mono only for type:id, relations and API answers; no gradient text, no glow, no icon grids, no moving logo belt, no eyebrows, no tracked capitals, no boxes except the Playground capture's frame.
- Signal: the brand gradient (orange → coral → magenta → purple) means "this path grants access" and nothing else; a dashed grey edge means removed or denied. The Book a demo button keeps the brand's orange outline (convention, said here).
- Voice: an engineer telling another engineer what happens, answer first. "Emilia can read the doc because she is on the team. Take her off the team and the next check says no."
- The one place the rules break: the peak. The only edge the visitor can cut, the only path that goes from lit to dashed, and the only place the graph runs full width.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | One check walked: `user:emilia` → member → `team:eng` → reader → `resource:readme`, answer HAS_PERMISSION, path lit |
| Navigation and its smallest control | Nav links plain; the active/hover state is a short gradient underline (an edge under the word); menu button on phone draws three short edges |
| Where-you-are marker (long pages) | none; the page is nine screens and each section's edge leads into the next instead (recorded as a gap) |
| Section headings | Each heading sits at the end of an edge from the previous section's last node (the hand-over) |
| Break between sections | A vertical edge that crosses the boundary, labelled with the relation that joins the two sections |
| List or table row | A use case is one path: subject node — relation — resource node, its sentence below |
| Buttons and links | Links end in an edge-arrow `—→`; hover lights the edge with the gradient |
| Numbers and data | Numbers sit on edges as labels (sub-25ms on the check edge; 37 billion on OpenAI's edge) |
| Pictures | The drawn paths (one hand: SVG, 1.5px lines, mono labels); one real Playground capture, flat, captioned as a figure |
| Quotations and proof | Each quotation hangs from its company's real mark by an edge; marks grid is still |
| Footer | The link map stays as columns; the line above it is the last edge, ending in the AuthZed node |
| Phone layout | Paths stand vertical: node over edge over node |
| Last screen | The opening's path at the same size, now one node of a whole graph: services, agents, IdPs, all edges lit, with "your team" off the graph and free |

## 4. The score

### The story

1. Once, every app decided who could see what with checks written into its own code.
2. Every day, teams bolt on sharing, teams, tenants, and now AI agents and retrievers that ask for access on every step.
3. Until SpiceDB, the open source database the AuthZed team built from Google's Zanzibar, stores permissions as relationships and answers a check by walking them.
4. Because of that, one schema covers sharing, teams, customer-managed roles, search, RAG and agents, and checks come back in milliseconds.
5. Until finally, when access is taken away, the very next check knows: no cached yes for a user who has just lost access.
6. Ever since, your engineers build product while AuthZed runs the graph, and every app you have checks against it.

Source sections cut or merged, and why:
- Hero → beat 1, rewritten around one check.
- "Your engineers have better things to build" → moved to the ending (sentence 6), its natural place.
- AI section (code panel + agents/RAG/multi-tenant) → merged into beat 4's six paths (AI three first); the code sample retired for the drawn path and the Playground.
- OpenAI case-study band → its number goes on the RAG path; its quote moves into the proof beat.
- Managed cloud + six benefits + Turo → beat 7, "what we carry", compressed.
- SpiceDB + services/IdPs diagram → beat 3 (the diagram becomes the graph) and the ending (whole graph).
- Consistency/Performance/Schema trio → consistency is beats 5–6; performance on beat 4's edge; schema-as-code in beat 3.
- Redpanda band, "great company" three stories → beat 8 proof, one block.
- Every-use-case grid → beat 4.
- Careers band → one line in the ending.
- Logo strip → under the first screen, still grid.

Reference blocks: use-case grid carried in the idea's shape (six paths); customer wall compressed into one still grid under the opening; quotations compressed into one proof block (marks with edges to quotes); deployment options (pricing) moved below the ending as a compact four-row reference above the footer; footer link map kept.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 (answered) | promise | introduced: one path, three nodes, lit | the check path, right half | left-lower field under the headline, and around the path | dark | open | close | 1 | the last node's edge drops down past the fold into the logos |
| 1b | — | prove | marks as a still grid | the grid of 15 marks | above and below | dark | dense (short) | wide | 0.4 | an edge from the grid down to beat 2 |
| 2 | 2 | orient | unconnected: the same three node types scattered, no edges, with the hand-written check code fragments | large sentence | right two thirds around scattered nodes | dark | open | medium | 0.8 | edge forms out of the scatter into beat 3 |
| 3 | 3 | show | the graph forms: schema → relationships → check; real Playground capture | Playground capture (real) with the schema it shows beside the drawn tuple anatomy | left column quiet below text | dark, one lighter panel (the capture) | dense | close | 1.3 | services → SpiceDB ← IdPs line runs to beat 4 |
| 4 | 4 | compare (list inside) | repeated: six short paths, AI three first, each a use case | the six paths | wide gutters between two columns | dark | open | medium | 1.2 | the last path (RAG) ends at a node that becomes the silent sentence |
| 5 | 5 (setup) | turn | held back: a single sentence, no graph | one sentence, large | the whole screen around it | dark, slightly lighter tone | silent | wide | 0.7 | the sentence's last word points down to the graph |
| 6 | 5 | peak (work it) | under strain → cut: the visitor removes emilia from team:eng; the path goes dashed and the answer flips to NO_PERMISSION at a new ZedToken | the full-width graph | above the graph, wide | dark | dense | close | 1 | the cut edge's dash continues as the boundary |
| 7 | 6 (setup) | decide | viewpoint turned: behind the counter, AuthZed's side; six things AuthZed carries, as edges from the AuthZed node | AuthZed node with six edges | right third | dark | open | medium | 0.9 | Turo's quote hangs off "pager" edge into beat 8 |
| 8 | 4/6 proof | prove | speaker: customers' marks as nodes, each quote on its edge | OpenAI quote, largest; others smaller | left margin field | dark | dense | medium | 1.1 | edge to ending |
| 9 | 6 | return | resolved: the opening path at the same size, now inside the whole graph (services, agents, IdPs), all lit | the whole graph | left field under the headline | dark | open | wide | 1 | the graph's last edge runs into the footer reference |
| 10 | — | reference | compact four ways to run it (Open source, Cloud, Dedicated, Self-hosted) | four rows | — | dark | dense | — | 0.5 | footer |

Turn is beat: 5. Kind of turn: the thing held back. Up to here the page shows access being granted; beat 5 says the other side, what happens when it is taken away, which every rival page leaves out.
Peak is beat: 6. Kind of peak: the one thing the visitor can work (cut an edge, watch the check change), and the only full-width graph.
Silent beat: 5, one sentence: "Take access away, and the next check knows."
First frame and last frame, as a pair, at the same weight: first: "Who can see this? Ask the graph." + one lit path of three nodes, right half. Last: "Your engineers have better things to build than authorization." + the same three nodes now at the centre of the whole graph (six services, AI agents, MCP servers, IdPs), right half, same headline size, same share of screen.

### For a list page

Not a list page; the six paths of beat 4 are the list inside. Row: subject node, relation edge, resource node, then the use-case name and one line; the eye lands on the edge label. Groups: AI three, then product three, gap between the groups twice the gap between rows.
