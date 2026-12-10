# Score: AuthZed (authzed.com home page)

Kind of page: narrative
Copy: may be rewritten (unofficial concept); claims and quotations are taken verbatim from the sources below.

## 1. Look

Readings of the current page (`before-readings.json`): one dark ground the whole way (value range 0), one texture (density range 0.15), 2.9 boxes per screen, five rows of equal items, a centred-left first screen with a gradient headline and a logo belt. It is the category's uniform: dark page, gradient words, glowing code panel, logo belt, icon-card grid. The strip shows ten screens of the same weight; nothing turns.

### Material (ten facts, no adjectives)

1. SpiceDB stores relationships written as `document:readme#editor@user:emilia`: resource, relation, subject. (docs, Relationships)
2. A permission check is a graph walk: "Starts at document:readme#editor, follows the editor relation to find team:engineering#member, follows the member relation to find user:emilia." (docs, Relationships)
3. "Is there a chain of relationships starting at this resource and relation that ultimately reaches this subject?" (docs, Relationships)
4. CheckPermission answers with a permissionship: NO_PERMISSION, HAS_PERMISSION, or CONDITIONAL_PERMISSION (when a caveat needs more context). (authzed/api permission_service.proto)
5. ZedTokens let a read be "at least as fresh" as a write, so "a user who just lost access cannot slip through on a cached result" (the New Enemy Problem). (home page; docs, Consistency)
6. The schema is a file (`.zed`) of `definition`, `relation`, `permission`, version-controlled like code. (docs, Schema; home page)
7. SpiceDB is open source and inspired by Google's Zanzibar paper; github.com/authzed/spicedb shows 7,270 stars on the captured page. (home page, read 2026-12-10)
8. The home page's own code sample checks whether `agent:support-bot` may `invoke` `tool:search_docs` before the agent runs the tool. (home page)
9. AuthZed runs SpiceDB as a managed service: automated updates and datastore migrations, audit logging of every check and policy change, security patches, operating it in production. (home page)
10. Customers named on the page with quotations: OpenAI, Turo, Redpanda, Matillion, Reddit; case study "How ChatGPT enforces permissions across 37 billion documents". (home page)

Native object: the relationship, and the path of relationships a check walks (`resource#relation → … → subject`).
Its states: asked (`?`), walking (hop by hop), found (HAS_PERMISSION), no path (NO_PERMISSION), conditional (CONDITIONAL_PERMISSION), revoked (relationship deleted, next check walks without it).
The sentence only they say: `document:readme#editor@user:emilia`, and "a user who just lost access cannot slip through on a cached result."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| AuthZed logo (multi-colour mark + wordmark) | carry: the real SVG, top left |
| The orange to pink to purple gradient | amplify by restriction: it becomes the signal, "a path was found", and fills one full-bleed band at the peak instead of tinting every headline |
| JetBrains Mono, uppercase spaced labels, `>` prompt in the top bar | carry: mono is the voice of the relationships and labels |
| Inter for text | carry |
| Top bar: podcast episode + github.com/authzed/spicedb star count | carry, same place |
| Headline "AuthZ Infrastructure for the AI Era" | carry as the first words, set smaller than the question it introduces |
| The agent code sample (CheckPermission for support-bot) | amplify: its question becomes the opening figure and the page's motif; the code itself is shown at the peak |
| The services → SpiceDB ← IdPs diagram | carry its content as beat 2 (services asking, IdPs supplying who) |
| Three SpiceDB guarantees (consistency, performance, schema) | carry, written as hops |
| Six use cases | carry, each drawn as its own path (the middle frame) |
| Managed cloud: "You own the product. We run the authorization." + six features | carry |
| Customer quotations (OpenAI x2, Turo, Redpanda, Matillion, Reddit) | carry, verbatim |
| Logo belt "Trusted by industry leaders" | retire, replaced by: the customer names set in type in the proof beat (no redrawn or fetched third-party logos) |
| "Book a demo" everywhere | carry: in nav, after the walk, at the end |
| Dark ground | carry for the first half (the question); the page turns to light at the answer |
| Cookie banner, chat bubble, newsletter form | retire: site plumbing, not design; newsletter becomes a footer link |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "AuthZ Infrastructure for the AI Era" | home page | 2026-12-10 |
| "Fine-grained permissions and infrastructure for AI and modern apps. Fully managed by the team that built SpiceDB." | home page | 2026-12-10 |
| Base Layer EP 06: Ari Shamash on Your Agent Shouldn't Have Your Password | home page top bar | 2026-12-10 |
| github.com/authzed/spicedb ★ 7,270 | home page top bar | 2026-12-10 |
| "Your engineers have better things to build than authorization." + following sentence | home page | 2026-12-10 |
| Services: Web app, API, Search, AI agents, MCP servers, Admin UI; IdPs: Okta, Auth0, Entra ID, Cognito; "Define permissions once; enforce them everywhere." | home page diagram | 2026-12-10 |
| "SpiceDB: the open source permissions database"; "Open-source, Google Zanzibar-inspired permissions database for real-time, security-critical authorization." | home page | 2026-12-10 |
| Relationship syntax and the readme/engineering/emilia walk; schema snippet | docs /spicedb/concepts/relationships | 2026-12-10 |
| Permissionship values | github authzed/api permission_service.proto | 2026-12-10 |
| "No stale permissions … ZedTokens guarantee consistent permission reads, so a user who just lost access cannot slip through on a cached result." | home page | 2026-12-10 |
| "Most optimized production deployments achieve sub-25ms permission checks at millions of queries per second." | home page | 2026-12-10 |
| "Authorization logic is version-controlled, testable, and reviewable like code…" | home page | 2026-12-10 |
| Six use case names and their one-line descriptions | home page | 2026-12-10 |
| AI: "Define and enforce what agents can do before they act." / RAG "Revocations reflected immediately" / multi-tenant "One schema handles ten tenants or ten thousand." | home page | 2026-12-10 |
| Code sample (support-bot / search_docs) | home page | 2026-12-10 |
| "How ChatGPT enforces permissions across 37 billion documents" + OpenAI quote | home page | 2026-12-10 |
| Managed features (six) and "You own the product. We run the authorization." | home page | 2026-12-10 |
| Quotes: Turo (Adam Safran), Redpanda (Santiago Jimenez Giraldo), Matillion (Gautam Pachnanda), OpenAI (Member of Technical Staff), Reddit (Braden Groom) | home page | 2026-12-10 |
| Customer names shown as logos: Profound, Matillion, Heidi, Neo Financial, Spot AI, OpenAI, Zoom, Modal, Anyscale, Redpanda, National Bank, Workday, Clear Street, Calendly, Turo | home page img alt text | 2026-12-10 |
| "We're on a mission to fix access control." | home page | 2026-12-10 |
| Use-case paths (e.g. `project#editor → team#member → user`) | drawn by me as plainly illustrative schema shapes, labelled "illustrative"; not customer data | n/a |

## 2. The idea

The one fact true here and of no rival: SpiceDB answers every permission question by walking a written chain of relationships (`document:readme#editor → team:engineering#member → user:emilia`), and says so in its own notation. Policy engines (OPA, Cedar, Oso) evaluate rules; they have no path to show.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Every permission is a written relationship → every line on the page is set as a relationship tuple | material | "Every heading on the page is written in SpiceDB's own relationship syntax." | OpenFGA writes tuples too, differently; partly | 6 (table, number, footer, buttons strain; the tuples turn into jokes) |
| B. A check is a walk through a graph → the page is one path, asked at the top and answered at the bottom | layout | "The page asks one permission question at the top and walks down a single line, hop by hop, until it gets its answer." | No policy-engine rival has a path; OpenFGA could claim it but does not show it | 9 (table: rows as paths; button: the next hop; quote: a node on the line; number: an edge label; empty state: no path, struck; picture: the drawn graph; section break: the line continues; footer: where the line ends; phone: the axis moves to the left edge; last screen: the answer) |
| C. Revoked access must not survive a cache → things on the page are struck through the moment they are revoked | behaviour | "Things on the page get struck out the moment access is taken away, and the page never shows a stale yes." | specific (ZedTokens), but most content is not about revocation | 5 |

Two-frame sketches made for: A and B (`sketches/A-material.png`, `sketches/B-path.png`).
Chosen, and what it did with the middle frame: B. On the dullest content, the six use-case links, B gave each use case its own short path (`project#editor → team#member → user`), which explains how the use case works instead of decorating it. A turned the same list into cute pseudo-tuples (`service:legacy#replaced_by@spicedb`) that say nothing and nearly invented facts. B keeps C as its behaviour (revocation = strike) and A's three-part colouring is dropped.

## 3. The rules

- Shape: one vertical path line on a fixed axis, with ring nodes where each section hangs from it. No boxes, no cards.
- Behaviour: things are hops. Every item is written as `resource#relation → subject` or hangs from a node; a found path fills, a revoked relationship is struck through.
- Limit: Inter and JetBrains Mono only; ink, paper and one signal; no cards, icons, glows, gradient text, logo belt, or illustrations other than the path itself.
- Signal (colour and its one meaning): the AuthZed orange→pink→purple gradient means "a path was found: allowed". Nothing else carries it. Its opposite (no path, revoked) is a strike-through in the text colour, no hue.
- Voice, with one sentence in it: plain, exact, in the API's own words. "Revoke a relationship and the next check walks the graph without it."
- The one place the rules break: the peak. The path leaves the axis and runs full-bleed across the screen as one gradient field, ending in `HAS_PERMISSION`. The only gradient area, the only horizontal path.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the question `can agent:support-bot invoke tool:search_docs ?` as the figure; the path line starts at the `?` and runs off the screen |
| Section headings | each hangs from a node on the axis, with a mono edge label above it naming the hop (`#asks`, `#stores`, `#guarantees`…) |
| Break between sections | the line continues through every break; no bands except the one hard cut at the turn |
| List or table row | a use case = name + its own short path; a feature = a node and a line |
| Buttons and links | "next hop" buttons: mono caps, ending in `→`; on hover/focus the arrow segment fills with the signal (path found) |
| Numbers and data | written as edge labels on the line (`sub-25ms`, `★ 7,270 · read 2026-12-10`) |
| Pictures | none but the drawn graph; the walk is set in type and line, labelled as a drawing |
| Quotations and proof | each quote hangs from a node with its speaker as the subject (`@ Adam Safran, Turo`) |
| Footer | the line ends in a terminal node; link columns sit to its right |
| Phone layout | axis moves to 20px from the left edge; nodes stay on it; paths wrap at `→` |
| Last screen | the opening question, now answered: `HAS_PERMISSION` with the signal filled, and the visitor's next hop |

## 4. The score

### The story

1. Once every service in your stack, from the web app to the AI agent, has to ask "may this subject do this to that?"
2. Every day your engineers rebuild that answer in each service instead of building product.
3. Until SpiceDB, an open-source, Zanzibar-inspired database, stored the answers as relationships and made every check a path to walk.
4. Because of that one schema covers sharing, teams, tenants, search and retrieval; a revoked relationship is gone from the very next check; checks stay fast at scale.
5. Until finally an AI agent asks before it acts, and gets a yes only where a path exists, across billions of documents.
6. Ever since, AuthZed runs that database for you, and the question at the top has its answer.

Source sections cut or merged, and why:
- Hero + logo belt → beat 1 (logo belt retired to names in type, beat 8).
- "Your engineers have better things…" + services/IdPs diagram → merged into beat 2 (both are "every day").
- AI section (agents, RAG, multi-tenant) + code sample + OpenAI case study → merged into the peak, beat 6: they are the same story ("until finally").
- SpiceDB section + its diagram → beat 3, the walk.
- Three SpiceDB guarantees → beat 4a; use cases → beat 4b (moved after SpiceDB: they follow from the schema, they are "because of that").
- Managed cloud + six features + Turo quote → beat 7 (moved after the peak: it is "ever since"; the Turo pager quote belongs with "stop carrying the pager").
- Redpanda quote moved to beat 3 (it is about open source). "You're in great company" quotes → beat 8.
- "Join us / mission" + Book a demo → beat 9 ending. Newsletter form → footer link. Cookie banner, chat bubble → cut.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | promise | question asked; line starts at `?`, unresolved | the check in 72px mono | right 40% and the lower third, around the line | dark | open | wide | 1.0 | shared line runs down off screen |
| 2 | 1, 2 | orient | six services each ask; their short lines converge on the axis (under strain: many `?`) | the column of six questions | left of the axis below headline; right margin | dark | dense | medium | 0.9 | the six lines join the axis |
| 3 | 3 | show | the walk introduced: three nodes, two edges, schema beside | the chain `document:readme#editor → team:engineering#member → user:emilia` at 40px | wide gaps between hops | dark (lifted) | open | close | 1.3 | line continues |
| 4a | 4 | show | guarantees as hops; one relationship struck through (revoked) and its check returns NO_PERMISSION | the struck relationship | right half beside three short paragraphs | dark | open | medium | 0.9 | line continues |
| 4b | 4 | show | six use cases, each its own short path (repeated) | the six paths | narrow left gutter; even row gaps | dark | dense | medium | 1.0 | line continues into empty |
| 5 | 4→5 | pause | silent: one sentence on the axis | "An agent should ask before it acts." | almost the whole screen | dark | silent | wide | 0.7 | hard cut |
| 6 | 5 | turn + peak | rule broken: the path turns horizontal and fills full-bleed in the mark's three colours; `HAS_PERMISSION`; OpenAI 37-billion case and quote. Then 6b: the code and three AI cases | the gradient band with the resolved check | below the band, wide margins around the code | colour band, then light | open → medium | close | 1.5 | the line drops back onto the axis, now in ink on paper |
| 7 | 6 | prove / decide | managed: four features (built-to-scale and patches merged away as duplicates) as rows on the line; Turo quote hanging from "Stop carrying the pager" | "You own the product. We run the authorization." | right third | light | open | wide | 1.1 | line continues |
| 8 | 6 | prove | voices: four quotes as nodes, names in type | the Reddit / Matillion / OpenAI quotes | gutters between quotes | light | dense | medium | 0.9 | line continues |
| 9 | 6 | return | the opening question again, answered, filled; next hops: Book a demo / Run SpiceDB locally | the answered check, same size and place as beat 1 | right 40%, as in beat 1 | light | open | wide | 0.9 | line ends in a terminal node in the footer |

Turn is beat: 6 (hard cut from dark to colour/light; the page shows what the first screen held back: the answer).
Peak is beat: 6 (the only gradient field, the only horizontal path, the largest figure). At about 60–72% of the page.
Silent beat: 5, just before the peak.
First frame and last frame, as a pair: dark, `can agent:support-bot invoke tool:search_docs ?`, line hanging open from the `?` → light, the same line in the same place, `?` replaced by the three-colour hop bar and "yes", and the line closing into a terminal node.

### Space

Grid: 12 columns at 1440 with 150px outer margins. Three vertical lines: the axis at x=150 (the path), text column at x=210, a second column at x=780 for the schema, code and quotes.
Distance tiers (inside a unit / between units / between sections): 8–12px / 40–56px / 160–240px.
Type stance: calm headline. Sizes: 13 (mono labels), 17 (body), 26 (lead / hop text), 44 (section heads), 72 (the question). Five.
First screen: figure is the question; emptiness right 40% and below; order of seeing: the question, then "AuthZ infrastructure for the AI era" above it, then the line and the Book a demo hop.

### Pictures

Medium and line: none generated. The only picture is the path, drawn in CSS/SVG lines and set type, plainly a drawing.
Palette: ink #0f0b15, lifted ink #17111f, paper #f3efe8, text, the signal gradient #f08a4b → #e0559a → #9b6ad6.
Crop and frame: none.
Never in them: screenshots, faces, padlocks, shields, glowing nodes.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | the question broke into five ragged lines ("support-" / "bot"); two masses | turn visible (dark to paper at frame 7) but HAS_PERMISSION small and split across frames; a stretched blob in frame 7 | fixed the question to two unbroken lines; found a class clash (`.found` node vs `.found` section) that broke a node; enlarged the answer and the path |
| 2 | one figure: the question; quiet area right and below, one shape (consolidation 0.30) | peak not the tallest; AI and managed sections taller; one texture (density range 0.11) | moved the OpenAI 37-billion case study into the peak (it is the same sentence of the story); silent beat made a near-full screen; peak now the tallest section (1264px) |
| 3 (after lint) | unchanged; 5 type sizes (13, 14, 19, 44, 66) | turn at frame 6/7, peak frame 7, silent beat frame 6, first and last frames a pair (question with `?` / same question with the three-colour bar and "yes") | hop names moved from eyebrows above headings onto the line itself, left of each node; managed features trimmed from six to four (two duplicated guarantees); "What's new" restored to nav |

| 4 (revision 1) | unchanged first screen; on the phone, a Menu control and a one-line podcast | the old 780px of black is gone; frame 6 now goes cream, the pause line at question size, the colour bar, HAS_PERMISSION; frame 9 is one path with four annotations (it was a 2x2 grid); frame 10 is four quote rows, each with a logo, plus a row of marks (it was a big quote and a column); 9 sections (was 11); height variation 0.29 (was 0.20) | the three changes, as listed under Revision 1 |

Readings still flagged and left (draft): density range 0.13 (the dark half is one texture of list-like sections; beats 4a and 4b read alike in the strip) and section height variation 0.20 (heights 690 to 1264). The peak is the tallest; the rest are close in height. Named for the critic to judge.

Self-check (not fresh eyes; read the strip and squint cold):
- Reach (Q2): the line and its nodes are visible in every frame except the footer's lower half. Frames 9 and 10 (managed, voices) carry the line but their content could sit on another site.
- Figure (Q3): first screen, the question. Frame 4 has two near-equal things (the struck relationship and the guarantee rows). Frame 8 splits between heading and code.
- Tempo (Q6): moves once, hard, at 6/7. Frames 4 and 5 are interchangeable at a glance; 9 and 10 too.
- Ending (Q7): yes, same composition, same words, answered.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed | (1) carry the check through #runs and #trusts: the managed features as annotations on one path, quotes with real logos as subjects, no generic grid; (2) make the silent beat a real pause at question size leading into the colour bar, and merge guarantees with use cases (NO_PERMISSION heads the table, spacing only); (3) "yes" typed in place of the "?" at the same size, no dash; strip the sourcing notes; real logos and badges back; a phone menu | frame 7: the resource / permission / subject colour bar over the full-width HAS_PERMISSION | see "Revision 1" below |

### Revision 1 (score changes, made before the page)

1. Beat 7 (#runs) is no longer a feature grid. It is the opening check drawn once more, going down the line through what AuthZed operates. Four annotations hang on that one path: "runs in AuthZed Cloud or Dedicated", "every check and policy change logged", "updates, migrations and security patches applied by AuthZed", "AuthZed carries the pager". The Turo quote sits at the last node. No latency, no ZedToken value, no log line is shown: there are none on the True list.
2. Beat 8 (#trusts): each quotation is one row on the line, with the speaker's company mark (the real file from authzed.com) as the subject at the left. All rows are the same size, because they are peers. Below them is a quiet row of the other customer marks shown on authzed.com, real files. **Declined**: the critic's "the same check run by named teams (`can openai:chatgpt check 37B documents ? yes`)". It would show a check that no customer ran as if it were real, and the brief forbids that.
3. Beats 4a and 4b merge into one beat 4 (#guarantees): the struck relationship and NO_PERMISSION head it at a larger size; the three guarantees follow as one row of true peers; then the use-case table, set with spacing only (no hairlines). "Replacing legacy authorization" leaves the table and becomes the closing sentence of the beat, because it is not a path.
4. Beat 5 (silent) is folded into the turn. The cream frame opens with "Before support-bot runs a tool, check that it may." at the size of the opening question, alone, then the check, the colour bar and HAS_PERMISSION. The 780px of black is removed. The hard cut stays at the same place.
5. Beat 9: "yes" replaces the "?" at the same size and on the same baseline, in the signal's last colour, with no dash.
6. Sourcing notes go. The one honest marker for visitors is written once, in beat 2: "The checks, schemas and code on this page are examples, written in SpiceDB's own notation." The star count keeps its month ("7,270 stars, Dec 2026"), because the True rule requires a date on any number that changes. **Declined** in part: the critic asked to remove the date entirely.
7. The footer gets a quiet row of real badge files (SOC for Service Organizations, CNCF) before the unofficial line. The phone gets a menu control (a details element). The header button keeps its dash on the phone. The top bar's podcast line is shortened on the phone.
8. Smaller fixes: beat 3 loses its lighter panel (the same ground as the rest). The code block loses its left rule (one edge fewer). The IdP column aligns to the top of the list.
9. **Not taken up**: the old system diagram (the critic's question 8). The services list in beat 2 carries its content, and a drawn architecture diagram would be a second kind of picture. Noted for round 2.
10. **Declined**: bringing customer marks back into the first screen. The critic praised that screen's single shape of emptiness, and the marks now sit in #trusts as subjects. The first screen's "proof at a glance" is a real loss, and it is named in the summary.
