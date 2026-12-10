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
