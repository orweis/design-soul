# Score: OpenFGA home page (openfga.dev)

Kind of page: narrative
Copy: may be rewritten (unofficial concept); the owner's own sentences are kept where they carry a fact, marked as theirs in the True list

## 1. Look

Captured live 2026-12-10 with `look.js` (`design-soul-3/before-*`). Dark slate ground, a split first screen: "OpenFGA™ / Fine-Grained Authorization" left, a green-to-cyan dot lattice with some dots joined into paths right. Then a dark quick-start band with a Docker snippet and an empty fake terminal, a boxed grey logo belt, a 2x3 grid of icon features, a boxed "ReBAC resources" panel, footer. Readings: 4.4 screens, ground almost flat (value range 0.09), every section about the same weight, three type families plus a system mono.

### Material (ten facts, no adjectives)

1. OpenFGA answers one question, in the docs' words: "Does user U have relation R with object O?" The answer is yes or no (`allowed: true` / `false`).
2. Each fact it stores is a relationship tuple of three parts: user, relation, object, e.g. `user:anne` `viewer` `document:roadmap`.
3. Who-can-do-what is written as an authorization model in a DSL: `type document`, `relations`, `define viewer: [user] or editor`.
4. A relation can be granted through another object: a userset like `team:product#member` can be an editor; editors can be viewers. A check follows these links.
5. It is inspired by Google's Zanzibar paper; relationship-based access control, which also covers role-based and some attribute-based cases (contextual tuples, conditions).
6. It starts with one Docker command and then runs at `localhost:8080` (ports 8081 and 3000 also published).
7. SDKs for Java, .NET, JavaScript, Go and Python; HTTP and gRPC APIs; a CLI; a VS Code extension; Helm charts.
8. Production datastores: Postgres, MySQL or SQLite; in-memory for non-production. Data lives in stores; models are versioned.
9. It is a CNCF incubating project; copyright The Linux Foundation; RFCs, governance and roadmap are public on GitHub.
10. The project says it is designed to answer check calls in milliseconds.

Native object: the relationship tuple, and the check that walks tuples from a user to an object.
Its states: a question asked (no answer yet); tuples written (edges exist); a path found; `allowed: true`; `allowed: false`.
The sentence only they say: "Does user U have relation R with object O?" (docs, Modeling: Getting Started)

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The OpenFGA wordmark and icon (real SVGs from openfga.dev/img) | carry: nav and footer, same place |
| The dot lattice with some dots joined into paths (the hero artwork) | amplify: it becomes the graph the page's one check walks; it opens unlit, returns full width lit at the turn, and closes fully joined |
| Brand green #79ED83 (buttons, links) and the green-to-cyan feel | carry green as the single signal (allowed / connected); the cyan end of the gradient retires, replaced by nothing (the gradient is a decoration; the lattice keeps its dots) |
| Dark slate ground | carry: it is theirs and it reads as the machine the check runs in; broken once, at the peak |
| Space Grotesk headings | carry, and extend to body |
| "Quick start" and "Join us on GitHub" in the first screen | carry, same place, same words |
| The Docker one-liner with a copy button | amplify: it becomes the ending, the place the reader asks the question themselves |
| GitHub star count in the nav (6267) | carry, dated |
| Twitter, CNCF Slack, Mastodon, GitHub links | carry in the nav and the open-source beat |
| Six features (Model any system, Works with your code, Blazing fast, Built in the open, CNCF, Get involved) | carry every claim, retire the icon-card grid, replaced by placing each claim at the step of the check it belongs to |
| "Adopted by teams at" logo belt | carry the names, retire the sliding grey logo belt, replaced by a ruled wall of names set in type, written as tuples |
| ReBAC resources (Zanzibar Academy, Auth0 FGA Playground, Podcast) | carry as links in the open-source beat |
| Empty fake terminal | retire, replaced by the real command and the real response shape set as text |
| "Ask AI" button | retire, replaced by a Docs link: it is a widget the concept cannot run |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "OpenFGA is an open-source authorization solution that allows developers to build granular access control using an easy-to-read modeling language and friendly APIs." | openfga.dev home | 2026-12-10 |
| "Does user U have relation R with object O?" | openfga.dev/docs/modeling/getting-started | 2026-12-10 |
| Tuples: user, relation, object; `user:anne`, `document:roadmap`, userset `organization:...#member`, `{"user":"user:anne","relation":"viewer","object":"document:roadmap"}` | openfga.dev/docs/concepts | 2026-12-10 |
| Example model with type, relations, define, `[user, team#member] or owner` | DSL syntax per docs/concepts and Configuration Language; the specific model is an illustration, labelled as an example | 2026-12-10 |
| Inspired by Google's Zanzibar; ReBAC; also RBAC and ABAC use cases | home page + docs/fga | 2026-12-10 |
| "Move authorization logic outside of application code, making it easier to write, change and audit." | docs/fga Benefits | 2026-12-10 |
| `docker pull openfga/openfga && docker run -p 8080:8080 -p 8081:8081 -p 3000:3000 openfga/openfga run`; "running at localhost:8080" | home page | 2026-12-10 |
| SDKs Java, .NET, JavaScript, Go, Python; HTTP and gRPC APIs; CLI; VS Code extension; Helm charts | docs/fga | 2026-12-10 |
| Postgres, MySQL, SQLite; in-memory for non-production | docs/fga | 2026-12-10 |
| "designed to answer authorization check calls in milliseconds" | home page | 2026-12-10 |
| CNCF incubating project; © The Linux Foundation | home page | 2026-12-10 |
| RFC process, governance, public roadmap, CONTRIBUTING.md (with real URLs) | home page links | 2026-12-10 |
| GitHub stars 6267 | home page nav | 2026-12-10 |
| Adopters listed on the home page: Agicap, AppsCode, Auth0, Canonical, Distyl, Docker, EarthScope, Eternal, Flex, Grafana, Headspace, Linux Foundation, Okta, OpenObserve, PlatformMesh, Read AI, SigNoz, Skyral, Sourcegraph, Supabase, Zuplo | home page image alts | 2026-12-10 |
| Zanzibar Academy, Auth0 FGA Playground (play.fga.dev), Podcast - Authorization in Software | home page | 2026-12-10 |
| Check endpoint `POST /stores/{store_id}/check` with `tuple_key` and response `{"allowed": true}` | OpenFGA API reference (known shape; not re-read this session: listed in not checked) | |

## 2. The idea

The one fact true here and of no rival: the docs reduce all of authorization to one sentence, "Does user U have relation R with object O?", answered by walking written relationships. (SpiceDB shares the Zanzibar lineage; OpenFGA's own words, readable DSL and dot-and-path artwork are what is theirs. Policy engines like OPA or Cerbos evaluate rules, not paths.)

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Access is written in a readable model → the page is a model file, sections are type definitions | material | "The page reads like their config file, top to bottom." | Partly: any DSL tool (Cerbos, OPA) could be a file. And the features would need fake code | 6 (table, number, footer, phone, section break, last screen; weak on picture, proof, button, empty) |
| B. Every answer is a path through relationships → the page is one check, walked from user to object, ending in allowed | behaviour | "The whole page asks one question, can Anne see the roadmap, and each section is one step of finding out." | No: a policy engine has no path to walk | 9 (table = tuple ledger; button = an edge/node; quotation = none needed, proof = adopters as tuples; number = `allowed`, ms, stars; empty = `allowed: false`; picture = the lattice graph; break = the spine; footer = last node; phone = vertical spine; last screen = ask it yourself) |
| C. The answer is one word, yes or no → the page is a ledger of tuples, three columns, every section a row | layout | "The page is a three-column table: who, what relation, what." | Partly (SpiceDB has the same triple) | 7 |

Two-frame sketches made for: B (`sketches/sketch-B-path.html`) and A (`sketches/sketch-A-modelfile.html`), opening plus the feature list as the middle frame.
Chosen, and what it did with the middle frame: B. In A's middle frame the features had to be dressed as made-up `define sdk: [...]` lines, which is fake code. In B the features hang on a spine as hops of the check, so each claim gets a reason to be where it is. The sketch hung them arbitrarily; the score fixes that by putting each claim at the step it belongs to (modelling claims at the model, SDKs at the call, speed at the answer, openness at the end). C's ledger is kept inside B as the tuple beat.

## 3. The rules

- Shape: the edge, a 2px line ending in a round node. The page hangs from one vertical spine on the left; every heading sits on a node.
- Behaviour: things connect. Every fact is written user, relation, object; links are edges (`→`); sections hand over along the spine.
- Limit: Space Grotesk and JetBrains Mono only (mono for identifiers, commands and states). No cards, no icons, no gradients, no shadows, no logo images of other companies, no centred stacks except the silent beat.
- Signal (colour and its one meaning): green #79ED83 means connected / allowed. Coral is kept for its opposite, `allowed: false` / no path, and appears only for user:bob (the call and the ending).
- Voice, with one sentence in it: plain questions and answers, the way a check speaks. "Anne is a member of the product team. The product team edits the roadmap. Editors can view. Allowed."
- The one place the rules break: the peak. Green floods the whole screen as ground and `allowed: true` is set at a size nothing else reaches; the spine stops.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The question, `user:anne` and `document:roadmap` in mono, beside the lattice with two lit nodes, unjoined |
| Section headings | Each sits on a spine node; the node is lit once that step is done |
| Break between sections | The spine continues through; no bands, one hard cut (into the peak) |
| List or table row | A tuple: user / relation / object in three mono columns, hairline between |
| Buttons and links | Primary: green pill with a leading node; links end in `→`, underline grows on hover; focus ring green |
| Numbers and data | `allowed: true` is the one big number; star count dated in mono |
| Pictures | One drawing, the lattice, drawn in SVG in the page's colours: unlit, lit path, fully joined |
| Quotations and proof | No quotations (none on file). Proof is adopter names written as tuples on a ruled wall |
| Footer | The last node of the spine; logo, links, the unofficial-concept line |
| Phone layout | Spine at the left edge, lattice under the headline, tuple columns stack to user → relation → object |
| Last screen | The same question, now the reader's: the docker command, the lattice fully joined |

## 4. The score

### The story

1. Once, every app has to answer the same question: can this user do this to this thing?
2. Every day the answer is scattered through application code, a role check here and an owner check there.
3. Until you write it down once, as a model of types and relations anyone on the team can read.
4. Because of that, each fact is one tuple, and the question becomes "does user U have relation R with object O?", a path you can walk.
5. Until finally the check walks from Anne to the roadmap and answers `allowed: true`, in milliseconds, from whichever language you call it.
6. Ever since, teams run it in the open with a CNCF community, and the question is yours to ask with one command.

Source sections cut or merged, and why:
- Hero kept, rewritten as the question (sentence 1); the owner's description line stays under it.
- "Model any authorization system" → sentence 3 (the model beat).
- Quick start band split: the command moves to the ending (sentence 6), its empty terminal is cut.
- "Works with your code" → sentence 5, after the peak (the call that produced the answer).
- "Blazing fast" → the peak caption (sentence 5).
- Adopted by, Built in the open, CNCF, Get involved, ReBAC resources → merged into one open-source beat (sentence 6). They could swap places with each other without loss, so they are one beat.
- Docs benefit "move authorization logic outside of application code" → new beat 2.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | promise | grid unlit, two nodes lit and labelled user:anne / document:roadmap, not joined | the question, 76px | right 45%, lattice dim at low contrast | dark slate | open | wide | 1 | spine starts under the actions and runs down |
| 2 | 2 | orient | spine only, no node lit | one sentence at 32px | right two thirds | dark slate | open, short | medium | 0.5 | spine |
| 3 | 3 | show | first node lit: the model | the model in mono, 22px, 14 lines | left of model, below | dark slate | dense | close | 1 | spine; the model's `team#member` is picked up by the tuples |
| 4 | 4 | show | second node: three tuples written | tuple ledger, 3 rows, 26px mono | right 40% | dark slate | open | close | 0.9 | spine |
| 6 | 4 | turn | the lattice returns full width, the path lit from anne to roadmap | the lattice, edge to edge | above and below the band, labels small | dark slate | dense picture | wide | 1.1 | hard cut into green |
| 7 | 5 | peak | rule broken: green ground, the answer | `allowed: true`, ~200px mono | lower right | green | silent | close | 1 | hard cut back to slate |
| 8 | 5 | show | the call that asked; one `allowed: false` | the request and response in mono | right 35% | darker slate | dense | close | 1 | spine resumes |
| 9 | 6 | prove | adopters as a dense run of org: objects; one link list | the paragraph and its list | right half | dark slate | dense | medium | 0.8 | spine |
| 10 | 6 | return | the opening grid answered: anne's path lit and labelled to roadmap, bob's stopping in coral; the reader's turn | the docker command beside the answered grid | right half | dark slate | open | medium | 0.8 | spine's last node becomes footer |

Turn is beat: 6 (the lattice the first screen held back returns full width, with the path drawn).
Peak is beat: 7 (green ground, `allowed: true`).
Silent beat: 7, the peak itself (one object, nothing else). Revision 1 cut the separate silent beat: the critic read it as a weaker, generic repeat of the opening question.
First frame and last frame, as a pair: first, "Can user:anne view document:roadmap?" beside the grid with the two nodes lit and labelled, no path. Last, "Ask it on your own machine." with the command, beside the same grid with anne's path drawn to the roadmap and bob's stopping short.

Tempo check: ground slate, slate, slate, slate, slate, slate, GREEN, deeper slate, slate, slate (two changes: into and out of the peak). Density open / open / dense / open / silent / dense / silent / dense / dense... beats 8 and 9 are both dense: 9 is set as a wall at wide view and 8 close, and 9 gets a big gap above it. Heights: 1, 0.5, 1, 0.9, 0.7, 1.1, 1, 1, 1.2, 0.8. Peak at about 5.2 to 6.2 of 9.4 screens (55 to 66%).

### Space

Grid: 12 columns in 1440 with 64px gutters. Three vertical lines: the spine at x=120, the text edge at x=184, and the right block edge at column 8 (x≈820).
Distance tiers: 8px inside a unit, 32px between units, 200px between sections (25x).
Type stance: calm headline, scale spent on the drawing and on one number. Sizes: 17 body, 22 mono figure / lead, 44 silent beat, 76 first headline, ~200 the answer. Mono 14 for labels.
First screen: figure the question; emptiness the right 45%, holding only the dim lattice; seen first the question, second the two lit dots, third the buttons.

### Pictures

Medium and line: SVG dots and 6px joining strokes, as in the existing lattice artwork; no other pictures.
Palette: slate ground, dots at slate+10% when unlit, green when on the path.
Crop and frame: the lattice runs off the right edge in the first screen and off both edges at the turn.
Never in them: text inside the drawing except mono node labels, logos, faces, gradients.
No generated pictures: pictures.md stops at step 2 (a drawing made from the material).

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | The question is the figure; the two lit dots read second. Quiet rectangle 0.15, consolidation 0.19: the unlit lattice counts as mass | Moves: green peak in frame 5 to 6, the drawn path in frame 4 visible without reading. Beat 2 text sat at x=0 (padding override bug); "user:anne" label clipped at the left edge of the turn drawing | Fixed beat 2 padding; moved the anne label under its node; phone headline kept "document:roadmap?" on one line |
| 2 | Lattice dimmed further so it reads as ground; readings barely moved (0.15 / 0.18). Left as is: the lattice is a Keep item and the squint still names one figure | Unchanged shape | Hallmark lint fixes (svh, tokens, colour tokens, skip link, middle-dot strings replaced by tuple form, peak answer made an h2, wall 3 columns so no orphan) |
| 3 | same | same | Phone: main nav restored (it was hidden, so Docs was not reachable from the phone first screen) |
| 4 (revision 1) | Quiet rectangle 0.15 → 0.21, consolidation 0.18 → 0.25: with the random stubs gone the grid reads as ground and the labelled nodes as the second focus | 8.9 → 7.3 screens. Draft frames 3 to 4 (tuples, gap, silent line) are now one frame running straight into the drawn path; the open-source frame is half its old height; the last frame now shows anne's path and bob's coral stop, visibly the first frame answered. Turn and peak unchanged in place and form | The three critic changes plus faults (see section 7) |

Self-check, read cold from the strip (not fresh eyes):
- Reach (Q2): the idea is visibly at work in frames 1, 3, 4, 5, 6, 9 (question, tuple ledger, drawn path, answer, request/response, joined lattice). Frame 7 to 8 (Built in the open, links, adopter wall) is the weakest: the `org:` prefixes are the only trace; the links list could sit on any site.
- Figure (Q3): one figure in frames 1, 3, 4, 5, 9. Frame 2 splits between the heading and the model; frame 7 has none.
- Tempo (Q6): turn at frame 4 (lattice full width, path lit), peak at frames 5 to 6 (green ground). Frames 2 and 3 are close in register (dark, spine, heading left, mono figure right).
- Ending (Q7): frame 9 answers frame 1: same lattice at the same side, now all lit and joined; the question became a command. The words do not repeat the question, so the pairing is carried by the drawing only.
- Phone header takes three rows (logo, stars, nav): heavier than it should be.

### Revision 1 (after fresh eyes), score changes made before the page
- Beat 5 (silent sentence) cut; the turn follows the tuple table directly and the spine runs unbroken through the drawing.
- Beat 1 and beat 10 made a pair in fact, not only in form: the same grid, labelled the same, unanswered then answered.
- Beat 9 compressed: one link list under the paragraph, adopters as an unruled dense run, the gap before the ending removed; section gap 200 → 152px; target about a third shorter.
- Heights now: 1, 0.5, 1, 0.9, 1.1, 0.9, 0.9, 0.8, 0.8. Peak at about 4.5 to 5.4 of 8 screens.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed | 1. Make the ending the answer (closing grid = labelled anne path + bob stopping in red; label hero nodes). 2. Cut the generic silent interlude; turn follows tuples, rail unbroken. 3. Compress frame 7 and the gap after it; a third shorter | The turn and peak: lit path landing on the green allowed: true | All three done (see Revision 1). Also fixed: copy pill inside its rules, path labels, star count in body face, no dot bullets in buttons, phone nav and edges, Quick start now jumps to the command. Declined: adopter logo images, Ask AI, the big wordmark (reasons in summary) |
