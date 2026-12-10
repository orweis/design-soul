# Score: Descope home page

Kind of page: narrative
Copy: may be rewritten (but quotations, names and claims carried word for word from the live site)

## 1. Look

look.js on https://www.descope.com (design-soul-3/before-*): 12.3 screens, 12 sections. Centred headline over a dark glow, flow-node drawing under the buttons, then logo wall, four equal cards, tabbed product panel, six equal use-case cards, three "why" icons, quote carousel, integrations, three dev cards, framework grid, auth-method carousel, "Ready for liftoff?". 11 rows of equal items. Section heights near equal (variation 0.27). The strip alternates dark/light in blocks but density barely moves (range 0.21). The one thing on it that belongs to Descope and nobody else: the little flow nodes joined by a connector line under the hero, and the thin cyan lines that curl in from the page edge at section corners. Both are decoration today; nothing on the page follows them.

### Material (ten facts, no adjectives)

1. Descope Flows: a visual, workflow-based interface where a user journey is drawn as nodes joined by lines (screens, actions, conditions). (descope.com/flows)
2. The hero drawing shows three real node types in sequence: "Welcome Screen" → "reCAPTCHA Enterprise / Assess" → "Sign In / Magic Link / Email". (home page)
3. Flows change the journey "without touching your codebase" / "without redeploying your app". (home, /flows)
4. Flows can be exported and stored as JSON for version control and CI/CD. (/flows)
5. Four kinds of external identity are served: users, business customers, partners, AI agents / MCP servers. (home)
6. Eleven auth methods are offered as building blocks: magic links, passkeys, social login, One Tap, OTP, SSO, OpenID Connect, biometrics, MFA, authenticator apps, passwords. (home)
7. Three ways in for developers: Descope Flows (no-code), SDKs, REST API, each introduced by a first-person developer sentence. (home)
8. The founders built customer auth in-house at each previous company: "It always started as a sprint and ended in an unwanted marathon." Descope is "a letter of recognition and apology to our past selves." (/about)
9. Orchestration "across 50+ third-party tools"; connectors for risk, identity verification, CRM. (home, /flows)
10. Named customer quotations from GoFundMe, Databricks, Linktree, GoodRx, Navan, b.well, 6sense, You.com, Branch, each linking to a case study. (home)

Native object: the Flow: a chain of nodes (screen, check, condition, action) joined by one connector line that a person or agent travels to get in.
Its states: start, screen shown, assessed, branched, stepped up, done (session issued); in the editor: drafted, edited, exported, live.
The sentence only they say: "Signup, login, authorization, user invites, merging identities, MFA, bot protection, identity verification, going to the Moon, et al. There's a Descope Flow for that. Okay, maybe not the Moon part (yet)."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The flow nodes + connector line under the hero | **amplify**: becomes the spine of the whole page |
| The logo with the bracketed asterisk (real SVG from the site) | carry, top left, same size |
| Cyan/teal accent (#00FFFF→#0081B3 in the logo, cyan buttons) | carry, narrowed to one meaning (the path) |
| Dark ink ground #0A101A alternating with light | carry, but only two grounds and the change means something |
| Headline "Identity journeys for customers and AI agents" | carry word for word |
| Sign up + Book a demo always reachable | carry (top bar + end) |
| "Powering auth for 1000s of organizations…" + customer logos | carry as one quiet row, not a wall |
| Nine named customer quotations with case-study links | carry all nine; retire the carousel, replaced by a run log that shows all of them |
| The four identity kinds | amplify: they become the branch (the turn) |
| Eleven auth methods | carry, as the node palette |
| Flows / SDKs / API + framework list | carry |
| "Ready for liftoff?" and the dry jokes (Moon, "Believe it or not") | amplify: the ending, and the voice |
| Post-quantum announcement bar | carry, one line |
| Slack "Real person here" chat bubble | retire, replaced by "Chat with Sales (anonymously, no Slack account required)" link in end node and footer |
| Big footer sitemap incl. "Descope vs …" pages | carry, as the flow's exits |
| "Why customers choose Descope" (Fast/Flexible/Future-proof) | retire, replaced by the annotations on the drawn flow, which say the same three things with facts |
| Build/Manage/Secure tabs | retire, replaced by the drawn flow with its annotations (no tabs hiding content) |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Identity journeys for customers and AI agents" + subhead | home | 2026-12-10 |
| "Powering auth for 1000s of organizations from startups to the Fortune 500" | home | 2026-12-10 |
| Customer logos shown: GoFundMe, Databricks, Linktree, GoodRx, Navan, You.com, b.well, Branch, 6sense (real SVG files from images.ctfassets.net) | home | 2026-12-10 |
| Nine quotations, names, titles as on home; company per quote from adjacent logo + case-study link (/customers/gofundme … /customers/branch) | home HTML | 2026-12-10 |
| Node names "Welcome Screen", "reCAPTCHA Enterprise / Assess", "Sign In / Magic Link / Email" | home hero drawing | 2026-12-10 |
| Flows: export as JSON, CI/CD, test before production, connectors for risk-based MFA, identity verification, localization, CRM | /flows | 2026-12-10 |
| "There's a Descope Flow for that. Okay, maybe not the Moon part (yet)." | /flows | 2026-12-10 |
| "It always started as a sprint and ended in an unwanted marathon." "Descope is a letter of recognition and apology to our past selves." | /about | 2026-12-10 |
| Four identity kinds and their descriptions | home | 2026-12-10 |
| Six use cases (B2C CIAM, B2B CIAM, ATO prevention, identity orchestration "50+ third-party tools", identity federation, agentic identity) | home | 2026-12-10 |
| Eleven auth methods + their one-liners | home | 2026-12-10 |
| Flows/SDKs/API with the three developer sentences | home | 2026-12-10 |
| Framework list (React … Django) | home | 2026-12-10 |
| "Ready for liftoff?" + its sentence; "Chat with Sales — Anonymously, no Slack account required" | home | 2026-12-10 |
| Post-quantum announcement line | home | 2026-12-10 |
| Free Forever plan $0, 7,500 MAUs | /pricing | 2026-12-10 (not used on page) |

## 2. The idea

The one fact true here and of no rival: at Descope the sign-in journey is a drawn flow, one chain of nodes and a line, that a person or an AI agent travels, and that you change by redrawing rather than redeploying. (Ping's DaVinci also has a canvas; none of the developer-first rivals lead with it, and Descope's own page already draws it under the headline.)

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The journey is a drawn flow → the page is one flow: every section a node on one line, start to end | layout | "Scrolling the page is walking through one sign-in flow: start node at the top, a branch in the middle for who's arriving, an end node that lets you in." | Partly Ping DaVinci; not Auth0/Stytch/Clerk, who lead with code or forms | 9 (table, button, quote, number, empty state, picture, break, footer, phone, last screen; weak on price) |
| B. Descope helps apps move past passwords → masked fields unmask as you scroll; the founders' first passwords | behaviour | "Everything starts as dots like a password and reveals itself." | Yes: Stytch, Magic, every passwordless vendor | 5 |
| C. Built from the screens users actually see → every section is a sign-in screen part | material | "The page is made of login screens." | Yes: Clerk's page is literally this | 6 |

Two-frame sketches made for: A and B (sketches/A-*.html, sketches/B-*.html; captures beside them)
Chosen, and what it did with the middle frame: A. The middle frame chosen was the dullest content, the eleven auth methods. Under A it becomes the node palette: a ruled list where each method is a draggable node type with a port, hung off the main line; it reads as the editor's sidebar and keeps the idea running. Under B the same list became eleven masked rows that had to be "revealed", which is a trick that gets in the way of reading a list.

## 3. The rules

- Shape: one connector line, 2px, with rounded elbows, running down a fixed rail on the left third of the page from the start node to the end node; every section hangs off it like a node in a Flow.
- Behaviour: things connect. Every heading, row and action sits on a port (a small ring on the line or a short branch off it); the line enters each section and leaves it, it never stops between start and end.
- Limit: one family (Rethink Sans) plus a mono only for what the Flows editor itself prints (node types, node names, states, code). No cards in grids, no icon tiles, no glow or gradient, no carousel, no logo belt, no tabs, no stock pictures. Two grounds only: ink (#0A101A, Descope's own) and pale paper.
- Signal (colour and its one meaning): Descope cyan (logo/button cyan, darkened to a teal on paper for contrast) means "the path being travelled": the line, the active port, the primary action that continues the journey. Nothing else is cyan.
- Voice, with one sentence in it: Descope's own engineers' voice, short and dry, jokes kept. "There's a Descope Flow for that. Okay, maybe not the Moon part (yet)."
- The one place the rules break: the peak. At "who is arriving?" the single line splits into four lanes that run the full width of the page (users, business customers, partners, AI agents / MCP servers). The only time there is more than one line, and the only time the line leaves the rail.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The start node. "Start" port top-left on the rail; headline hangs from it; the line leaves to the right through the three real hero nodes (Welcome Screen → reCAPTCHA Enterprise / Assess → Sign In / Magic Link / Email) and turns down. |
| Section headings | Each heading sits on a port of the rail: a ring on the line at the heading's cap height, node type in mono beside the ring (Screen, Action, Condition, Connector, End). |
| Break between sections | The line itself: it runs through every gap; at a ground change it crosses the boundary unbroken. Gaps are long segments of bare line. |
| List or table row | Auth methods are the node palette: one ruled row each, a short branch from the rail ending in a port, name, its line, link. Frameworks the same, grouped as four branches. |
| Buttons and links | A primary action is the next edge: cyan, ending in an arrow-head that the line would follow. Secondary is outline. Hover thickens the port ring; focus is a 2px ring. |
| Numbers and data | Few numbers on purpose. "50+ third-party tools" and "1000s of organizations" sit on the line as state labels, in mono, sourced. |
| Pictures | Drawn in code only: Flow diagrams, plainly drawings, captioned "Drawing of a Flow" in the page's own type. Customer logos are real files. |
| Quotations and proof | A run log: each quotation is a completed journey for one customer: their logo, the quote, the person, "Read case study". All nine visible, no carousel. |
| Footer | The flow's exits: the sitemap as branches off the end node, including the "Descope vs …" pages; disclaimer line. |
| Phone layout | Rail moves to 20px from the left edge; everything hangs right of it; the four lanes at the peak stack as four branches leaving the one line in turn. |
| Last screen | The end node: the line arrives and terminates in a filled cyan node, "End · session started"; "Ready for liftoff?" at the same size and left edge as the first headline. |

## 4. The score

### The story

1. Once, every team that shipped an app built its own sign-in, and it always started as a sprint and ended in an unwanted marathon (Descope's founders, at each of their previous companies).
2. Every day, users, business customers, partners and now AI agents arrive at your app and have to be let in, checked, and sometimes stopped.
3. Until Descope made the whole journey a Flow you draw: screens, checks, conditions and actions on one line.
4. Because of that, the way in is a set of nodes you drop in and swap (passkeys, magic links, SSO, MFA) without touching your codebase, and the same Flow branches for every kind of arrival.
5. Until finally one platform carries all your external identities, and named teams at GoFundMe, Databricks, Navan and others run their journeys on it.
6. Ever since, the journey that began at "Start" ends with someone signed in: ready for liftoff, whichever way you like to build it (Flows, SDKs or API).

Source sections cut or merged, and why:
- Announcement bar: carried as one line above the nav.
- Logo wall (17 logos): cut to five beside the hero line "Powering auth for 1000s…"; all nine quoted customers reappear with their quotes. Pictures rule: five or fewer, or part of the design.
- "One platform for all your external identities" (four cards) + "Power endless external identity use cases" (six cards): merged into the branch (turn + peak). The four identity kinds become the four lanes; the six use cases are distributed into the lanes they serve (ATO prevention spans all four as a shared check).
- "Our no-code CIAM platform" (Build/Manage/Secure tabs): becomes the drawn Flow beat with its facts as annotations; tabs cut (they hide content).
- "Why customers choose Descope" (Fast/Flexible/Future-proof): cut; its three claims are carried by the drawn-Flow annotations and the developer beat.
- "What our customers say" carousel + G2 link: becomes the run log, all nine visible; G2 link carried.
- "We play well with others" (integrations): merged into the drawn Flow as the connector node ("50+ third-party tools", OIDC federation) with both links.
- "Auth that meets devs where they are" + frameworks: carried as the developer beat (three ways in + framework branches).
- "Your users' favorite auth methods" carousel: becomes the node palette (all eleven visible).
- "Ready for liftoff?": the end node.
- Founders' sentence (from /about, not on home): added as the "Once" beat, the silent opening of the story.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 (stated) | promise | Line introduced: start port, three hero nodes, line turns down | Headline "Identity journeys for customers and AI agents" | right-upper third above the nodes | dark | open | medium | 1.0 | line runs down off the node chain, crossing into paper |
| 2 | 1 | orient | Line alone, bare segment; one sentence hangs on it | Founders' sentence at 44px | everything right of the sentence and below, ~70% | paper | silent-ish | wide | 0.7 | shared line |
| 3 | 3 | show | Line becomes a drawn Flow: Start → Welcome Screen → Assess → condition → Magic Link / MFA step-up → connectors → End; annotated with facts | The drawn Flow, full container width | left column under the head; air above the drawing | paper | medium | close | 1.3 | line leaves the drawing's end back to the rail |
| 4 | 4 | show | Line sprouts eleven short branches: the node palette | The ruled list of eleven methods | right quarter, beyond the row ends | paper | dense | close | 1.2 | shared line |
| 5 | 2 | turn | Condition node "Who is arriving?" alone on ink; hard cut | The condition node + question | all around; the question sits at left third, three quarters empty | dark (hard cut) | silent | wide | 0.6 | line splits at the bottom edge |
| 6 | 4 | peak | Rule broken: line splits into four full-width lanes, each with its identity kind, its description and use cases; ATO prevention as a check spanning all four | The four lanes, lines running edge to edge | above the lanes, the split itself | dark | dense | wide | 1.4 | four lanes converge to one |
| 7 | 5 | silent | Lanes rejoin into one line; one sentence | "One platform for all your external identities." | the whole screen around it | dark | silent | wide | 0.6 | shared line |
| 8 | 5 | prove | Run log: each quote a completed journey, logo, person, case study | The ruled log of nine runs, two columns | right gutter outside the log | dark | dense | medium | 1.6 | line crosses back into paper |
| 9 | 4 | show | Three ports where a developer can join the line: Flows, SDKs, API; frameworks as four branches | The three first-person sentences, large | left of rail and below | paper | open | medium | 1.0 | line runs into the end node |
| 10 | 6 | return | The line terminates: filled end node, "Ready for liftoff?", actions; footer exits | "Ready for liftoff?" | right two thirds above the footer | dark | open | wide | 1.0 | footer as the exits |

Turn is beat: 5 (hard cut paper → ink, the question the first screen held back: who is arriving?)
Peak is beat: 6 (the line splits into four across the full width; ~60% of the way down)
Silent beat: 7 (one sentence after the peak), with 2 as the quiet opening of the story.
First frame and last frame, as a pair: First: hollow START ring on the rail, "Identity journeys for customers and AI agents", the line leaving to the right toward the first screen node. Last: the line arriving down the same rail into a filled END node, "Ready for liftoff?" at the same size on the same left edge, the action that finishes the journey.

Tempo check: grounds dark/paper/paper/paper/dark/dark/dark/dark/paper/dark (4 changes); density open/silent/medium/dense/silent/dense/silent/dense/open/open, never two dense neighbours; heights 1.0/0.7/1.3/1.2/0.6/1.4/0.6/1.6/1.0/1.0. Motif: introduced (1), bare (2), drawn (3), branching small (4), questioned (5), split (6), rejoined (7), carrying proof (8), entered from three ports (9), terminated (10).

### Space

Grid: container 1312 max, 64px outer margin. Three vertical lines: A the rail (x = container left + 96), B text edge (A + 64), C the right figure column (container 50%).
Distance tiers (inside a unit / between units / between sections): 8–12px / 40–48px / 200–280px of bare line (≥5×).
Type stance (one size / two far apart / calm headline) and the sizes: two sizes far apart on statement beats (display 84px vs body 18px); calm 44px heads elsewhere; mono 13px for node labels. Sizes: 84 / 44 / 22 / 18 / 13.
First screen: figure = headline; emptiness = upper right third, kept clear above the node chain; order of seeing: headline, the node chain with the cyan line, the Sign up action.

### Pictures

Medium and line: drawn in HTML/CSS/SVG in the page's type; one 2px line weight for edges, 1px for node borders.
Palette: ink, paper, a mid grey, and the one cyan for the travelled path. Customer logos stay as their own white files on ink.
Crop and frame: flat, true scale, no frame, no tilt, each drawing captioned as a drawing.
Never in them: faces, fake screenshots, invented node names, glow.
Generated pictures: none. The subject draws its pictures in code (its own Flow canvas), so they are extended in code.

## 5. Compose (notes)

Built in that order: turn and peak (condition node + split) first, then the start/end pair, then the rest. Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold --custom`), with this score as the direction; its intake questions answered from the score (inferred: audience developers and product/security leads; action sign up; tone technical, dry). Stamp and waivers at the top of after3/page.css.

Overrides of the builder, recorded:
- `copy: verbatim`: nearly all copy is Descope's own; the 450-word page budget and 80-words-per-screen notes are reported, not obeyed. The run log (nine quotations) and the node palette (eleven methods) are the content.
- 64 waived: mono only for node types/names inside the Flow drawings, the strings the editor prints.
- 54 fixed by making "Condition" the figcaption of the condition node (it is a label in a drawing), not an eyebrow.
- 59 (11 sections) and 42 (five-column footer) dismissed with reasons in the stamp.
- NOTES left: "Learn more" ×7 and "game-changer"/"unlock" are Descope's own words; the hero's second action "Book a demo" is on the Keep list.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | One figure: the headline, hung left; quiet rectangle upper right (0.27, consolidation 0.36). Node chain reads as second. | Rail visible in all frames; turn at 5 (paper→ink), split at 6; pause ratio only 1.8, the silent beat at 7 ran straight into the run log heading; peak lane titles small (24px), so the peak was not the most intense screen. | Silent beat padding 208→288px; lane titles 24→39px; turn and palette compressed (shorter bottoms) so the release into the split is larger; phone: first quote smaller. |
| 2 (after lint fixes) | Same figure, same emptiness. | Pause ratio 2.4; frame 6 the densest of the dark run with the full-width lines; 7 quiet; 12 end node on the same rail as frame 1's start. Run log (1.6 screens) is taller than the peak (1.4) — planned that way in the table, but the peak is not the tallest section. Left edges: 6 on frame 6 (four lanes), 1–3 elsewhere. | Lint fixes only: accent-ink pairing, footer column widths, "Condition" as figcaption, typographic apostrophes, meta description. |

Self-check (not fresh eyes; questions 2, 3, 6, 7 read cold from strip and squint):
- Reach: the rail and ports are visible in 12 of 12 frames; the idea is doing work (not just a line in the margin) in 1, 3, 4, 5, 6, 7, 12. In 8–9 (run log) and 11 (frameworks) the line is present but the content would lift onto another site unchanged.
- Figure: one dominant in 1, 2, 3, 5, 7, 12; 6 has four equal lanes by design; 8–9 several quotes of near-equal weight after the large first one.
- Tempo: the turn is findable without reading (5); the peak (6) is findable by the full-width lines. Frames 8 and 9 are interchangeable.
- Ending: frame 12 pairs with frame 1 (same rail, same left edge, hollow Start → filled End, same display size).

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed ("only just") | 1. Carry the Flow through 7–9: lanes rejoin at the silent line, hang one quote per lane, cut the rest to a logo row. 2. Make the Flow the first screen's figure: move the branching drawing into the hero's empty right half, end it in a node, delete the leaked caption, tighten the 2x2. 3. Finish the ends and the phone: End node box to match Condition, align Start, phone menu + Log in, inset Start, nodes one width. | The Condition node splitting into four lanes crossed by the ATO bar, and the Start-to-End spine. | 1: done, except the testimonials were not cut. Three quotes are hung on their lanes, the other six are compressed into one frame, all nine logos sit in a row in the first screen, and the lanes merge into the rail. 2: done. The hero drawing ends in a 'Signed in' port, the captions are rewritten for visitors, and beat 3 shows the same Flow after one edit (passkeys swapped in) with the facts in two lines. 3: done. |

## Score, revision 1 (after fresh eyes round 1; supersedes the beat table above where they differ)

Critic: "composed, only just". Changes taken in order:

1. **Carry the Flow through 7–9.** Beat 6 (peak) gains a third row: each lane ends in the proof for that lane, a real quotation already on the Descope home page: Users → GoFundMe (Arnie Katz: "frictionless and omnichannel user experiences"), Business customers → 6sense (Bryan Wise: multi-tenancy, tenant admins), Partners → Databricks (Naveen Zutshi: "user portal for external stakeholders"). The AI agents lane gets no quotation: there is none about agents on the page, and none is invented. The four lanes then **merge** back into the rail at beat 7 (a line from the fourth lane back to the rail, a port where it lands) and the silent sentence sits on that merge port. The run log (beat 8) shrinks to the remaining six quotations in one dense block of three columns, one frame instead of two. All nine logos move up into one ruled row at the foot of the first screen (beat 1), on ink, restoring early proof. The peak is now the tallest section (as the score asked) and the 8/9 plateau is gone.
   Declined in part: the critic said cut the testimonials to three or four. All nine stay (Keep: "carry all nine"); six of them are compressed instead.
2. **Make the Flow the figure of the first screen.** Beat 1 changes: the line leaves the Start ring to the right, across the top of the screen, into a large drawn Flow in the right half (Welcome Screen → reCAPTCHA Enterprise / Assess → Risk high? → Sign In / Magic Link / Email, with the step-up branch dashed) ending in a filled "Signed in" port, not off the edge. Headline drops to 72px so the drawing is the largest mass. Beat 3 keeps its job ("Until Descope made the journey a Flow you draw") but shows the motif in a **new state**: the same Flow after one edit (the magic-link screen swapped for passkeys, no redeploy), with the four facts tightened into two lines. Captions rewritten for a visitor: "Illustration of a sign-in Flow, not a screenshot."
3. **Finish the ends and fix the phone.** Beat 10: "Ready for liftoff?" sits inside an "End" node box drawn exactly like the "Condition" box at the turn, with a filled port on the rail. "Start" label centred over its ring. Phone: a Menu control (native disclosure) with all nav links and Log in; Start label inset; the hero drawing on the phone is one vertical Flow with nodes of one width.

Protected: the Condition node splitting into four lanes crossed by the ATO bar, and the Start-to-End spine. The split's top line still runs edge to edge; only the closing line changes (it now merges into the rail instead of running edge to edge).

| # | Change from the table above |
|---|---|
| 1 | Figure is now the drawn Flow in the right half; headline 72px left; nine logos in one row at the foot. Height ~1.1. |
| 3 | Same drawing, edited state; facts in two lines. Height ~1.0. |
| 6 | Three rows: kind + use cases / ATO check across / lane proof quotation. Tallest section (~1.9). |
| 7 | Lanes merge into the rail; the silent sentence sits on the merge port. |
| 8 | Six remaining quotations, three columns, one frame (~1.0). |
| 10 | End node box answering the Condition box. |

### Look again after revision 1

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 3 (rev 1) | Two masses: headline left, drawn Flow right, joined by the line from Start. The figure is now the Flow plus the headline together, not the headline alone. Quiet rectangle shrank (0.27 to 0.09, consolidation 0.36 to 0.13): the empty right half the critic called unused is now filled by the drawing, so the readings fall into the "centred stack" range even though the screen is not a stack. I accepted that trade on the critic's evidence. | Frame 1 visibly different (the drawing on the right, logos at the foot). Frames 6–7: the lanes run down into quotes and merge back into the rail (draft frames 7–9 plateau gone; 11.8 screens vs 12.2). Frame 11: End box mirrors frame 5's Condition box. Peak now the tallest section. | As in the revision plan. Hero label collisions fixed; phone header single row with Menu and Log in. |

Lint after revision: 0 FAIL, 0 WARN, 1 REFLEX left (79: dismissed in the stamp, because the check does not count the logo row as hero content), 1 answered, 4 dismissed, 9 notes.
