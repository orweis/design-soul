# Score: OpenFGA (openfga.dev home page)

Opens with: a promise, answered at once by the thing itself (a real model and a real check)
Body: story with a list inside (the features, the adopters and the resources are lists carried inside the story)
Scope: rebuild
Copy: may be rewritten, but every claim on the page is one OpenFGA makes itself (True list)

## 1. Look

`look.js` on https://openfga.dev, read 2026-12-10: 4.4 screens, 3 sections. First screen is a split: name + subtitle + paragraph + two buttons left, the brand's green-to-cyan dot field right (consolidation 0.33, three masses). Strip: dark slate, a darker band for Quick start and the logo belt, then six equal feature cells in a 2x3 grid with icons, then a grey box of three resource links, then a one-line footer. Value range 0.09 (one ground throughout), density range 0.33. Phone: header + social row is 654px tall before the headline starts; the dot field is gone on the phone.

### Material (ten facts, no adjectives)

1. OpenFGA answers one question: "Does user U have relation R with object O?" The answer is `allowed: true` or `false`. (modeling guide; perform-check doc)
2. Access is stored as relationship tuples of three parts: `{ user, relation, object }`, e.g. `{ user: "user:anne", relation: "owner", object: "document:1" }`. (modeling guide)
3. Permissions are written in a modeling language that reads close to English: `define can_read: viewer or owner or viewer from parent`. `from parent` walks one hop up a relationship. (sample-stores gdrive model.fga)
4. A user can be a set: `group:fabrikam#member` is "every member of Fabrikam". Groups can nest. (modeling guide)
5. The project's own worked example is a Google-Drive-like store: users anne, beth, charles; groups contoso and fabrikam; folder product-2021; docs 2021-roadmap and public-roadmap; tests that assert who can read, write, change owner. (sample-stores gdrive store.fga.yaml)
6. Inspired by Google's Zanzibar paper; relationship-based access control (ReBAC) that also covers RBAC and some ABAC (contextual and conditional tuples). (home page, docs/fga)
7. Runs with one Docker command; serves HTTP on 8080, gRPC on 8081, a playground on 3000. (home page quick start)
8. SDKs for Java, .NET, JavaScript, Go and Python; HTTP and gRPC APIs; a CLI; a VS Code extension; Helm charts; GitHub Actions; OpenTelemetry; Postgres, MySQL or SQLite. (docs/fga)
9. A CNCF project: accepted 14 Sept 2022, moved to Incubating 28 Oct 2025; RFC process, governance model, public roadmap. (cncf.io project page; home page)
10. Adopted by teams at Agicap, AppsCode, Auth0, Canonical, Distyl, Docker, EarthScope, Eternal, Flex, Grafana Labs, Headspace, Linux Foundation, Okta, OpenObserve, Platform Mesh, Read AI, SigNoz, Skyral, Sourcegraph, Supabase, Zuplo (logos on the home page). 6,267 GitHub stars shown in the header.

Native object: the relationship tuple (user, relation, object), and the model line that turns tuples into a permission (`viewer from parent`).
Its states: a tuple is written or absent; a check is `allowed: true` or `allowed: false`; a relation is direct (`[user]`) or derived (`from parent`).
The sentence only they say: "Does user U have relation R with object O?" (and, in the DSL, `viewer from parent`).

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The green-to-cyan dot field with connected dots (the brand's own artwork, echoes the logo's dot ring) | **amplify**: it becomes the page's figure, drawn from a real store: each dot a user/group/folder/doc, each connector a real tuple |
| Logo (dot-ring icon + wordmark) | carry, real file `openfga_logo.svg`, top left |
| Dark slate ground | carry: the page stays dark; it is theirs |
| Space Grotesk headings + Inter body | carry, both from Google Fonts |
| Green "Quick start" primary button | carry, the brand's green, same label |
| "Join us on GitHub" secondary button | carry |
| Header links: Home, Docs, API, Project, Blog | carry (Home becomes the current-page mark) |
| Header: GitHub with star count 6267, Twitter, CNCF Slack | carry; star count carries the date read |
| "Ask AI" button in header | carry as a link to the docs assistant (docs has "Ask Assistant"); kept in header |
| Quick start: the docker command with copy button, plus a terminal | carry the command and copy button; retire the empty animated terminal, replaced by the real output facts (8080/8081/3000 ports) set as what you get |
| "Adopted by teams at" logo belt (proof) | carry all 21 real logos, but not as a scrolling belt: set them on the dot grid as one calm block |
| Six features: model any system, works with your code, blazing fast, built in the open, CNCF incubation, get involved | merge into the story (see score); every claim kept |
| CNCF mark | carry, `cncf-icon-white.svg` |
| ReBAC resources: Zanzibar Academy, Auth0 FGA Playground, podcast | carry, compressed, below the ending |
| Footer: © Linux Foundation, trademark page, Twitter/Slack/GitHub/Mastodon | carry |

Working controls in the old first screen: Home, Docs, API, Project, Blog, GitHub|6267, Twitter, CNCF Slack, Ask AI, Quick start, Join us on GitHub. All eleven to be ticked off in the build.

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Fine-Grained Authorization" | home page | 2026-12-10 |
| "OpenFGA is an open-source authorization solution that allows developers to build granular access control using an easy-to-read modeling language and friendly APIs." | home page | 2026-12-10 |
| docker pull/run command, ports 8080, 8081, 3000; "OpenFGA will be running at localhost:8080" | home page | 2026-12-10 |
| Zanzibar inspiration; ReBAC, also RBAC and ABAC use cases; language "powerful enough for engineers, but friendly enough for other stakeholders" | home page | 2026-12-10 |
| "designed to answer authorization check calls in milliseconds" (no number given) | home page | 2026-12-10 |
| SDKs Java, .NET, JavaScript, Go, Python; HTTP + gRPC; CLI; VS Code extension; Helm; GitHub Actions; OpenTelemetry; Postgres/MySQL/SQLite | docs/fga | 2026-12-10 |
| RFC process, governance model, public roadmap; "Come create the next standard for authorization with us!" | home page | 2026-12-10 |
| CNCF: accepted 14 Sept 2022; Incubating since 28 Oct 2025 | cncf.io/projects/openfga | 2026-12-10 |
| GitHub stars 6,267 | home page header | 2026-12-10 |
| 21 adopter logos (list in Material 10) | home page, /img/adopters/*.svg | 2026-12-10 |
| gdrive model.fga text and store.fga.yaml tuples and tests (anne, beth, charles, contoso, fabrikam, product-2021, 2021-roadmap, public-roadmap; anne can_write true; beth can_change_owner false; charles can_read true) | github.com/openfga/sample-stores/stores/gdrive | 2026-12-10 |
| "Does user U have relation R with object O?"; `allowed` true if the relationship exists, false if not | docs/modeling/getting-started, docs/getting-started/perform-check | 2026-12-10 |
| JS SDK call shape `fgaClient.check({ user, relation, object })` returning `{ allowed }` | perform-check doc (SDK) | 2026-12-10 |
| Resources: Zanzibar Academy, Auth0 FGA Playground, Podcast – Authorization in Software | home page | 2026-12-10 |
| © 2026 The Linux Foundation; trademark usage page | home page | 2026-12-10 |

## 2. The idea

The one fact true here and of no rival: OpenFGA's own worked example is a small, real graph (anne, beth, charles, two groups, a folder, two docs), and its model language names the hops in words (`viewer from parent`), so a permission can be *followed* from a person to a document and read aloud. Policy engines (OPA, Cerbos) decide by rules, not paths; SpiceDB is also a graph but writes `permission view = viewer + parent->view`, and none of them has this dot field.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Access is a path of tuples → the brand's dot field becomes one real store, and the page follows one path through it until the check says yes. | one drawing / behaviour | "The dots are real people, groups and files; as you scroll, one route lights up hop by hop, and at the bottom the check comes back true." | SpiceDB is also a graph; the sample store, the `from parent` wording and the dot field are OpenFGA's own | 9 (table = tuples as edges; button = a node with its edge; quotation: none exist, so n/a; number = star count as a dated node; empty state = a dot with no edge is a "false"; picture = the field itself; break = an edge carrying down to the next section; footer = the path's last node; phone = the field crops to the path; last screen = the answered check) |
| B. The model reads as English → every section is a plain sentence over the model line that says it. | material / voice | "Each part of the page is a sentence like 'a user can read a doc if they view its folder', with the real line of the model under it." | Weaker for SpiceDB (its syntax is symbols) | 6 (no picture, no number, no button idea, footer weak) |
| C. Every request gets yes or no → each section is a check, answered. | behaviour | "Each section asks 'can I…?' and answers it." | Fits OPA, Cerbos, any authz vendor: a style | 5 |

This skill's habits the chosen idea uses, and the subject's reason for each:
- *Dots on a line*: the dots are the brand's own artwork (the old hero, the logo's dot ring). They are never a rail down the left edge: they sit in a field and the path runs diagonally across it, as the brand's connectors do.
- *Code as the picture*: refused. The picture is the drawn graph; code (the model and the check) appears in two places only, set as text beside the drawing.
- *Cut to dark*: not used; the page is dark from the start because the site is. The turn changes the viewpoint instead (see score).
- Monospace only for things a machine reads (model lines, tuples, the command).

Two-frame sketches made for: A and B (sketches/A-*.png, sketches/B-*.png). Middle frame chosen as the least promising content: the six-feature list plus the adopters wall.

Chosen, and what it did with the middle frame: A. In A's middle frame the feature list stopped being six equal cells: each feature became a labelled node on the same field, placed where the path needs it (the model defines the hop, the SDK asks the question, the server answers), and the adopters sat on grid points as dots that had become logos. B's middle frame was a column of sentence/code pairs: readable, but it was the "page as a file" habit and had nothing to look at. B's best part (the plain-language sentence over the model line) is kept inside A at the turn.

What the sketches showed: A's opening worked (the brand's field, now with names on it, reads at once as "people, groups, files, and the lines between them"). A's middle frame as sketched was wrong in a useful way: I drew an invented graph of "model → SDK → server → CNCF", and it was decoration, a diagram of nothing. The fix, carried into the score: the middle of the page uses the *same real store*, seen closer, and each feature is pinned to the hop where it acts. B's middle frame was legible and dull: four sentence/code pairs in a column, the "page as a file" habit with nothing to look at.

## 3. The rules

- Shape: a dot on a fixed grid, and the rounded bar that joins two neighbouring dots. A bar is a tuple. No boxes, no cards.
- Behaviour: things join. Every element is a node or the bar between two; a path lights when it is followed; an unjoined dot means "no relation".
- Limit: Space Grotesk for display, Inter for reading (both the site's own), the system monospace only for strings a machine reads. No cards, no icon tiles, no gradient text, no glow, no sliding logo belt, no terminal window chrome. The green-to-cyan gradient lives only inside the dot field, where the brand already has it.
- Signal: green (#79ed83) means "a relation exists": a lit bar, a lit dot, `true`. Its opposite, "no relation", is a hollow grey ring, never red. Convention wins in its territory: the Quick start button stays the brand's green.
- Voice: plain, second person, the modeling guide's own manner, naming real objects in their own syntax. "Charles can read the roadmap because Fabrikam can view the folder it sits in."
- The one place the rules break: the peak. The field leaves its grid margins and runs edge to edge across the full width, and the whole path lights at once in the brand gradient (the only place the gradient leaves the field's dots and enters a bar).

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the whole gdrive store as the brand's dot field, nothing lit; the question beside it |
| Navigation and its smallest control | the current page carries a dot under it; hovered links grow a short bar from that dot |
| Where-you-are marker (long pages) | a chain of eight small dots by the logo, one per beat; reached beats are joined by a bar |
| Section headings | each sits on the grid's row line; a small node (dot) hangs before the eyebrow label only where the section names a store object |
| Break between sections | a hop: a bar that leaves the bottom of one section's field and arrives in the next (crossing hand-overs) |
| List or table row | a tuple row: user ●━━ relation ━━● object, the bar drawn between the two columns |
| Buttons and links | buttons are bars: pill ends, the width of a joined pair; focus ring is a 2px green outline offset like a dot halo |
| Numbers and data | dated, as a labelled node: "6,267 stars · 10 Dec 2026" |
| Pictures | the field is the picture, drawn in SVG from store.fga.yaml; captioned "The Google Drive sample store, drawn. Every line is a tuple." |
| Quotations and proof | no quotations exist; adopters' real logos sit on grid points of a field, dots that became marks |
| Footer | the last node: the CNCF mark and the Linux Foundation line, on the grid |
| Phone layout | the field crops to the lit path, read top to bottom; header is one row |
| Last screen | the opening composition again, the path lit, the question answered `allowed: true`, and the command to run it yourself |

### What the visitor is shown (settled now, from pictures.md)

- The one picture only this subject could have: the brand's own dot field (the old hero artwork), redrawn in code from the project's own Google Drive sample store, so every dot is a real user, group, folder or document and every bar a real tuple.
- The thing itself, seen: the real model file (`model.fga`, the `doc` type, verbatim), the real tuples with the store file's own comments, the real `check` call, and the real docker command. A real playground screenshot was tried (play.fga.dev with the gdrive store) and rejected: it loaded empty, under a cookie banner and Auth0's brand.
- Proof kept: all 21 adopter logos as the real SVGs, the CNCF mark, the star count with its date.
- No generated pictures. The subject draws its pictures in code; pictures.md says to extend them in code.

## 4. The score

Kind of page: opens with a promise that is answered by the thing itself; body is a story with three lists inside (tuples, SDKs/runtimes, adopters); rebuild. `references/score.md` sections 1–5 used for the story, section 6's "row" thinking used for the tuple rows and the logo grid.

### The story

1. Once, every "can this person see this?" in your app lives as an if-statement somewhere in your code.
2. Every day a new rule (share with a whole organisation, inherit from the folder) means rewriting those checks in every service.
3. Until OpenFGA lets you write the relationships down once, as tuples and a short model, and ask one question: does user U have relation R with object O?
4. Because of that a permission is a path you can follow, hop by hop, and the same question can be asked from Java, .NET, JavaScript, Go or Python and answered in milliseconds.
5. Until finally teams at Docker, Grafana Labs, Canonical, Okta, Supabase and sixteen others ask it in production, and the project itself is run in the open under the CNCF.
6. Ever since, the question the page opened with comes back answered, and you can ask it on your own machine with one command.

Source sections cut or merged, and why:
- Hero (name, "Fine-Grained Authorization", paragraph, two buttons) → beat 1, with the store drawn as the figure. The paragraph is kept verbatim.
- Quick start (docker command, copy button, empty animated terminal) → moved to the ending (beat 8) where it answers "now ask it yourself". The empty terminal is cut; its job (show what you get) is done by the three ports as text.
- "Model any authorization system" → beats 2–3 (tuples and model: Zanzibar, ReBAC, RBAC, ABAC, "friendly enough for other stakeholders").
- "Works with your code" + "Blazing fast" → beat 6 (the check call; "in milliseconds"). Merged: they swap without loss.
- "Built in the open" + "CNCF Incubation Project" + "Get Involved" → beat 7 with the adopters. Merged: three cells saying "it's a community project".
- "Adopted by teams at" belt → beat 7, all 21 logos on grid points.
- ReBAC resources box → below the ending, compressed into one row of three links.

Reference blocks: tuples (carried in the idea's shape: each row is a bar between two dots); SDK/runtime list (compressed: one dense block beside the check call); adopter wall (carried: logos sit on grid points of a dot field); resources (moved below the ending).

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1–3 | promise | introduced: the whole store as a field, nothing lit; the question asked | the field (right ~58%) | left column above and below the text, ~25% of screen | slate #262a33 | open | wide | 1.0 | charles's bar runs off the field's bottom edge into beat 2 |
| 2 | 3 | show | the field taken apart: nine tuples as rows, each row a bar from user dot to object dot, with the store file's own comment as the plain sentence | the nine-row tuple table | right third beside the rows | darker #1b1e24 (the old Quick start band's ground) | dense | medium | 0.9 | the `parent` rows' dots line up with the model line below |
| 3 | 3 | show | the rule that makes hops: `viewer from parent`; plus one `false` (beth can_change_owner) as the hollow ring | model.fga `doc` type, verbatim | left half | slate | open | close | 0.7 | the question leads straight into the silent beat |
| 4 | 3 | silent | one sentence: "Does user U have relation R with object O?" | that sentence, large | everything around it | slate | silent | close | 0.5 | the sentence's three letters U R O become the three hops of the peak |
| 5 | 4 | **turn + peak** | under strain → resolved: the one path, charles → fabrikam → product-2021 → 2021-roadmap, laid across the full width, each hop with the tuple that makes it; lit end to end; `allowed: true` | the lit path, full bleed | above and below the path line, ~45% | slate, field runs edge to edge | open | close (inside one check) | 1.3 | the path's last dot drops into beat 6 as the start of the check call |
| 6 | 4 | show | the same question from code: `fgaClient.check({ user: "user:charles", relation: "can_read", object: "doc:2021-roadmap" })`; five SDKs as five dots joined to one server dot | the check call | right of the SDK dots | darker #1b1e24 | dense | medium | 0.7 | the server dot is the first grid point of beat 7's field |
| 7 | 5 | prove | repeated in another role: grid points that became logos; CNCF dates and star count as dated nodes; RFCs/governance/roadmap/contributing as links | the logo field | the left column below the text | slate | open-dense (fullest screen, calm) | wide | 1.1 | the field thins out towards beat 8 |
| 8 | 6 | return | resolved: the opening composition, same type size, path lit, question answered, plus the docker command and the two buttons | the field again, lit | left column, same as beat 1 | slate | open | wide | 1.0 | footer sits on the grid |

Turn is beat: 5. Kind of turn: direction (the page that read downward reads across: the store becomes one horizontal path) and viewpoint (from the whole store to inside one check).
Peak is beat: 5. Kind of peak: the one picture at full width. Short page note: at ~7.5 screens the turn and peak share a screen; the silent beat (4) sits just before it.
Silent beat: 4, "Does user U have relation R with object O?", the project's own sentence.
First frame and last frame, as a pair: Beat 1: "Can user:charles read doc:2021-roadmap?" beside the unlit field, headline at 64px. Beat 8: same headline size, same field at the same size and place, now with the path lit and the answer `allowed: true` under the question, and the command to run it yourself in place of the paragraph.

Tempo check: grounds slate/dark/slate/slate/slate/dark/slate/slate (two dark bands, the old page had one; second is new, recorded). Density open/dense/open/silent/open/dense/open-dense/open: no two dense together. Views wide/medium/close/close/close/medium/wide/wide — 3,4,5 share "close" but differ in density and height. Heights 1.0, 0.9, 0.7, 0.5, 1.3, 0.7, 1.1, 1.0: no three within a quarter screen. Motif states: introduced (1), dismantled (2), rule (3), absent (4), resolved (5), repeated in another role (6, 7), returned (8).

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/study-A` (field right, text left), `study-B` (field left, text right), `study-C` (field as a band across the top, text below). Readings: A consolidation 0.21 / 4 masses; B 0.18 / 3; C 0.29 / 2. C read best by the numbers but cropped the store so charles and the 2021 roadmap were off the band: the figure stopped being the store. Chose A, with C's lesson: the field runs to the right edge of the screen (no right margin) and its unnamed grid dots are dimmed so the store, not the pattern, is the mass.
Grid: 12 columns in a 1312px container; vertical lines at the left gutter (x=64), the second column (~x=640, where the figure, the tuple rows and the right-hand texts start) and the right screen edge for the fields.
Distance tiers: 10px inside a unit / 32px between units / 160px between sections (16x).
Type stance: calm headline. 64 (display: h1, silent beat, ending), 40 (section heads), 18 body, 15 small; mono 15–19 for ids only.
First screen: figure = the store drawn as the field (right 55%, to the screen edge). Emptiness = the left column above and below the text block, joined to the field's dim margin. Order of seeing: the field, the headline, the question over the field.

### What the visitor is shown

The one picture only this subject could have: the gdrive sample store drawn as the brand's dot field (first and last screens), and the single path from it at full width (peak).
Real views of the thing itself, and where each sits: the nine tuples, verbatim with the store file's comments (beat 2, before the midpoint); the `doc` type from model.fga verbatim (beat 3); the check call (beat 6); the docker command (beat 8).
Proof marks kept: 21 adopter SVGs from openfga.dev/img/adopters, CNCF mark, star count dated.
Medium and line: flat SVG dots and round-capped bars on one grid; one bar weight (1.25 x dot radius).
Palette: slate ground, dim dot #2f3540, tuple teal #3f6f63, node mint #6fdcb5, lit = brand green→cyan gradient.
Crop and frame: no frame; the hero fields bleed off the right screen edge, the peak off both edges.
Never in them: faces, invented nodes, icons, window chrome, glow.

## 5. Build

Rough pass (whole page, real headings, blocks at true size; `studies/rough-*`): the strip moved (dark tuple band, open model, silent line, horizontal peak, dark code band, logos, ending pair). What it showed and what moved:
- The ending's path did not light: CSS on `.f-bar` beat the SVG `stroke` attribute. Lit parts now carry inline style. Without this the last frame did not answer the first, and only the strip caught it.
- The peak row was 240px tall at 19 columns: a thin line, not a peak. Rebuilt at 13 columns with dots twice the size; hop labels repositioned over the real node positions.
- The adopter grid at 4 columns made beat 7 six rows tall and pushed the ending down; changed to 7x3 under the text, full width.
- The SDK diagram clipped "JavaScript"; widened.
- Two dead gaps after the peak and after the code band (300px+), closed by cutting padding.

Builder: Hallmark 2.0.0, custom route with the brand inherited (its own rule for a real brand). Read: SKILL.md's Floor, direction.md (Spent), gates.md's waiver form. No `theme.mjs` scaffold exists in this install, so tokens were written by hand.
Lint run 1: 11 FAIL, 48 REFLEX, 7 WARN. Fixed in one pass: colour literals into tokens, `vh` to `svh`, skip link off-screen by 999px replaced with a clipped one, buttons and header links nowrap, `:active` states, copy button to 44px, headline balance, meta description, header links that wrapped at 1024 moved into a menu under 1180px. Run 2 (final): 1 FAIL, 39 REFLEX, 3 WARN, 2 WAIVED, 1 REJECTED.

| Builder finding | Why the subject wins |
|---|---|
| FAIL 58: 149 words on one screen (the tuple list) | The nine tuples and their comments are the store, verbatim: evidence, not copy (builders.md: real data shown as evidence is a picture). Kept; FAIL recorded. |
| REFLEX 80 drawn illustration; REFLEX 82 counting device (waived) | The drawing is a labelled diagram of real tuples, and it is the brand's own home-page art. Waived in the stamp. |
| REFLEX 64 mono labels (waiver rejected by the guard) | The labels are object ids (`user:charles`) that OpenFGA itself reads and prints. Left as REFLEX. |
| Spent: "near-black with one neon accent" | It is OpenFGA's own ground and green (Keep list). Staged with a meaning: green only where a relation exists. |
| REFLEX 24b spacing off the 4px scale (35 findings) | Not fixed: mostly 6/10/14/22px in the tuple rows and header; no visual fault seen. Time went to the first screen instead (builders.md: spend the lint once). |
| REFLEX 44c/79: hero ends at 692 of 900, 248px below | The empty band is the hand-over to the dark tuple band and the field reaches past it on the right; seen by eye as part of the composition, not a hole. |
| REFLEX 77 thin sections (model, code) | Both have a second column (states; SDK diagram); judged by eye as fine. |
| WARN "All rights reserved" | The owner's legal line, verbatim. |
| WARN 703 words, hero paragraph 22 words | The hero paragraph is the owner's sentence, kept verbatim. |

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| rough | field is the figure; dim pattern reads as texture | moves; ending path not lit; peak thin | lit-path fix, peak enlarged, logos 7x3 |
| build 1 | same | peak labels sat on the bar; verdict collided with captions | hop labels placed over real node x positions; verdict above the last node |
| build 2 | same | gaps after peak and code band | padding cut; peak to two dot rows so captions do not sit on dots |
| build 3 (phone) | — | phone labels collided; proof section overflowed (520px column); logos missing in capture (lazy loading) | phone label sides; open-say one column; lazy loading removed |
| final | one figure (the store) right; text block left; quiet left column top and bottom. Consolidation 0.16 (script reads the dot pattern as busy; space.md says judge a pattern ground by eye) | 7.3 screens, no dead gaps, phone header 61px one row, 0px overflow. Frame 4 has 5 left edges (silent line, peak heading, peak captions are right-aligned to nodes); left as is | label placement in the hero field fixed so no id sits on a bar |

Self-check (not fresh eyes; critique.md's "next best thing", questions 2, 3, 6, 7, read cold from the strip):
- 2. The idea is visibly at work in frames 1, 2 (rows are bars between dots), 4 (the path), 5 (SDKs converging on one node), 7. Frame 3 (model code) and frame 6 (logo grid) could sit on another site with little change; the logo grid's dots are faint.
- 3. Frame 1 has one figure. Frame 3 has two equal things (code block and the right-hand text). Frame 5 has two (code and diagram).
- 6. The strip moves: dark band at 2 and 5, the horizontal lit bar at 4 is findable without reading. Frames 2 and 3 are close in feel (both heading-left, text-right).
- 7. First and last frames are a pair at the same size; the last has the lit path and `true` where the first asked the question.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (overall 8; against the old page: much better) | 1. Give the phone its own hero graph: Charles's path only, every node labelled clear of lines, no break inside `doc:2021-roadmap`, description above the graph. 2. Tighten the turn into the peak: cut the dead space after the model and around the silent line, make "Does user U…" the peak's heading with "OpenFGA answers by following the path" as subhead, centre each hop caption under its own segment, delete or fold the stranded "Powerful enough…" line. 3. Make the proof band quiet and correct: "adopted by", even logo sizes, no clipped grid dots, no band colour; and remove the eight unexplained dots by the nav logo. | The bookend (unlit store with the question; the same store lit with `true`) and the walked path in the middle | See "Revision 1" below |

### Revision 1

Draft captures copied to `design-soul-4/draft/` before any change. Changes, first screen first:

- **Phone first screen (change 1).** Below 820px the hero now draws only Charles's path from the store: four objects (`user:charles`, `group:fabrikam`, `folder:product-2021`, `doc:2021-roadmap`) and the three tuples between them, as a staircase on the same dot grid. Each label sits to the right of its node on a cleared patch, so no label touches a line. All of it is in the store; the five other objects are simply not drawn on the phone, and the phone caption says so ("the four objects on Charles's path, and the three relationships that join them") so the desktop caption's "each named dot" claim is not made there. The question breaks before `doc:2021-roadmap`, never inside it. The description sentence now comes above the graph. The ending uses the same phone drawing, lit.
- **Desktop first screen.** Protected, as the critic asked. Two small changes from the "what was lost" answer: the name is back in the headline (`OpenFGA` at 64px, "Fine-Grained Authorization" under it at 40px), because the old page's giant wordmark was a kept thing I had dropped without saying so; and the store's lines are a little brighter (#3f6f63 → #468271) so the graph outweighs the text block in the squint.
- **Turn into peak (change 2).** The separate silent beat is merged into the peak: "Does user U have relation R with object O?" is now the peak's heading on the 128px edge, with "OpenFGA answers by following the path…" as its subhead. The model section's bottom padding is gone. Hop captions are now centred under their own segments (desktop); the phone keeps them under each node. "Powerful enough for engineers…" moved into the beat 2 paragraph as part of the Zanzibar sentence.
- **Proof band (change 3).** The heading is now "Built in the open." and the logos carry the owner's own wording above them: "Adopted by teams at". Logos are sized from each file's aspect ratio to one optical area, with hand corrections for Grafana, eternal, zuplo, flex, EarthScope, Platform Mesh, OpenObserve and Canonical. The background grid dots behind the logos are removed.
- **Bands.** The dark band behind beat 6 (code), which I had added, is removed: the code card now has an edge against the ground, which answers the critic's "box without its use" point. The dark band behind the tuples (beat 2) stays: it is the old page's own darker band (Keep list).
- **Nav.** The eight-dot where-you-are chain is removed. The "where-you-are marker" row in section 3 is now empty on purpose: on a seven-screen page the critic read it as a carousel, and the chain did not earn its place.
- **Smaller.** SDK diagram labels to 22px in full ink; the server label shortened to "OpenFGA" and moved to a clear spot. On the phone the docker command no longer runs under the Copy button.

Declined, in part:
- "Draw the two or three edges it crosses" on the phone graph: not drawn. Charles's path crosses no other tuple in my layout of the store, and drawing extra edges would mean drawing objects without their labels, the fault the critic named.
- "Drop the band colour change" for the proof section: that section was already on the page ground (the dark band the critic saw was the code section above it, now removed). Beat 2's band is kept as the old page's own.
- The old saturated dot field as the hero picture: not restored at full saturation. The store's unlit state is the opening question, and the saturated gradient is kept for the lit path (peak and ending). Brightening it all would spend the signal before the answer.

Score changes: beats renumbered to seven (the silent beat is now the peak's heading, so the page has no separate silent screen; on a 6.7-screen page score.md allows that). The beat 6 ground changed from dark to slate. The "where-you-are marker" slot is now empty.

Look again after revision: 6.7 screens, 7 sections, no dead gaps (the draft had none either, but the slack before the peak is gone by eye), phone header 61px, 0px overflow. Density range fell from 0.12 to 0.11 because a dark band was removed; the strip still moves through the tuple band, the horizontal lit path and the ending. Left edges: worst frame is 5 with 8. That frame holds the SDK diagram's right-aligned labels and the first row of logos, each logo counting as an edge. I checked it by eye and left it. Hallmark lint after revision: 1 FAIL (58, the tuple screen, unchanged reason), 40 REFLEX, 3 WARN, 2 WAIVED, 1 REJECTED. A FAIL 73 that the revision introduced (the caption layer covered the hop labels) was fixed before the final run.

## 8. Finish and summary

True: every claim on the page is in the True list (home page, docs/fga, modeling guide, perform-check, sample-stores gdrive, cncf.io). Star count carries its date in the header tooltip and in beat 7. No made pictures; the drawings are drawings of real store data and are labelled "An example". The check result (`allowed: true` for charles/can_read/doc:2021-roadmap) was not run on a server; it is the store file's own test assertion (`charles … can_read: true`) and follows from the model.
Kept: all eleven first-screen controls are reachable from the new first screen (Home, Docs, API, Project, Blog, GitHub 6,267, Twitter, CNCF Slack, Ask AI, Quick start x2, Join us on GitHub); under 1180px the social links and Ask AI move into the menu. 21 adopter logos as real files; CNCF mark; footer legal line verbatim; Mastodon kept in the footer. Retired: the empty animated terminal (replaced by the ports in words), the icon tiles of the feature grid (replaced by the story beats).
Readable: body ink 8.0:1, small ink 5.5:1 on the ground; button outline 3.2:1; focus outline on every control; headings h1 then h2 in order; reduced motion shows the peak lit with no animation; content complete with scripting off (all drawings are static SVG).
Whole: renders from `after4/` with no missing files; fonts from Google Fonts (Inter, Space Grotesk; captured faces list confirms they loaded). No notes to self on the page. One "Ask AI" link points to the docs (the live button opens a widget I could not copy).

The idea in one sentence: access in OpenFGA is a path of relationships, so the page draws the project's own sample store as its dot field and follows one path through it until the question it opened with comes back `true`.

Kept, cut or merged, and why: see Keep table and "Source sections cut or merged" in section 4.

What fresh eyes said, and what changed: round 1 said *composed*, overall 8, much better than the old page; protect the bookend and the walked path. I made all three changes and declined three parts (see Revision 1). A second critic has not yet seen the revision.

Made pictures and their prompts: none. Drawn in code: the store field (x2 states, desktop and phone), the peak path, the SDK diagram.

Not checked, placeholders, and what I am unsure of:
- The check result was not run against a live OpenFGA server; it is the sample store's own assertion.
- The JS SDK call shape (`fgaClient.check({ user, relation, object })` returning `{ allowed }`) is from the SDK documentation pattern; I did not execute it.
- "Ask AI" target is a guess (docs home, which has an assistant).
- Hero field labels on the phone are about 11px when scaled; legible on a 3x screen but small.
- Not tested with a screen reader; not tested in Safari or Firefox; `text-wrap` and `svh` fall back gracefully but were not seen there.
- The second dark band (beat 6) is new; the old page had one.
- Second fresh-eyes round not yet run.
- The phone path drawing was checked at 390px only, not at 320px.
