# Brief: OpenFGA (openfga.dev home)

Kind of page: story (a developer project's front door), with one reference block (resources, community links) below the ending.

## Material (ten facts)
1. The check it answers, in its own words: "Can user U perform action A on object O?" becomes "Does user U have relation R with object O?" (docs, Get Started with Modeling).
2. A relationship tuple is user + relation + object: `{"user":"user:anne","relation":"viewer","object":"document:roadmap"}` (docs, Concepts).
3. The model is written in a DSL of `type` and `define` lines; the docs colour types green (#79ed83) and relations cyan (#20f1f5) (site CSS tokens).
4. Its modeling method starts from plain sentences: "A user can view a document if they are an owner, viewer or editor of the document or if they are a viewer or owner of the folder/drive that is the parent of the document." And: "Avoid using the word 'roles'." (modeling guide)
5. One command runs it: `docker pull openfga/openfga && docker run -p 8080:8080 -p 8081:8081 -p 3000:3000 openfga/openfga run`: HTTP on 8080, gRPC on 8081, Playground on 3000 (home page, README).
6. SDKs for Java, .NET, JavaScript, Go and Python; HTTP and gRPC APIs; Postgres, MySQL, SQLite or in-memory storage; CLI, VS Code extension, Helm charts, OpenTelemetry (docs, Introduction).
7. Inspired by Google's Zanzibar; does RBAC and ReBAC, and ABAC through conditions (CEL) and contextual tuples (home, docs).
8. A CNCF incubating project; copyright The Linux Foundation; RFC process, governance model, public roadmap (home page).
9. Adopters in production, in their own words (ADOPTERS.md): Grafana Labs ("Grafana user authorization and Role Based Access Control (RBAC) are migrating to OpenFGA... We've contributed the SQLite storage implementation to OpenFGA."); Auth0 FGA core engine; Canonical (Juju, LXD, Ubuntu Pro); Supabase Management API; Docker; EarthScope ("hundreds of thousands of data streams from geophysical sensors").
10. Virtool, an adopter: "Replacement of our hand-rolled access control solutions by OpenFGA is on our roadmap." (ADOPTERS.md) The alternative, named by a user.

Native object: the check, answered by a path of relationship tuples through a graph of objects.
Its states: question pending (two objects, no path); path found (tuples lit, allowed: true); path broken (one tuple removed, allowed: false).
The sentence only they say: "Does user U have relation R with object O?"

## Keep
- OpenFGA wordmark (real SVG) at display size: **amplify** (it was the first-screen figure on the left).
- The dot lattice with bonded dots (brand art, drawn in code, green to cyan gradient): **amplify**: it becomes the signature object.
- Colours: #272b33 ground, #131519 deep ground, neon green #79ed83, cyan #20f1f5, green-to-cyan gradient: **carry**.
- Type: Space Grotesk (headings), Inter (body): **carry**.
- First-screen controls: Home, Docs, API, Project, Blog, GitHub (star count), Twitter, CNCF Slack, Ask AI, Quick start, Join us on GitHub: **carry**, all reachable (Ask AI goes to the docs assistant).
- Docker command with copy button: **carry**, moved into the ending.
- Adopter marks (real SVGs): **carry**, set in the lattice's grid.
- CNCF incubating mark: **carry**.
- Six feature claims: merged into the middle beats (model any system, works with your code, fast, built in the open, CNCF, get involved).
- ReBAC resources (Zanzibar Academy, Auth0 FGA Playground, podcast): **carry**, below the ending.
- Footer: Linux Foundation copyright and trademark line: **carry**.

## True (fact: source)
- All of Material 1 to 10, sources as given.
- "designed to answer authorization check calls in milliseconds": home page (their claim, quoted, no number).
- GitHub stars: 6267 on the captured page (before-text.txt, capture date unknown). Page says "6,000+" so it stays true.
- Adopter marks: openfga.dev/img/adopters/*.svg (the home page's own strip).
- SDK call shapes: written from the docs' "Perform a Check" pattern; see not_checked.
- The worked example (anne, acme, product, roadmap): illustrative, labelled "Example"; the answer follows from the docs' Drive model (`viewer from parent`). Not run: Docker unavailable and the Go build was blocked here.

## Art
The lattice: dots in a 10 by 12 grid, some joined by capsule bonds, green to cyan left to right. Drawn in code; extended in code.
Opening: lattice right, question pending, two dots ringed.   Peak: the lattice full width, all dim but one lit path, each bond labelled with its tuple.   Ending: the opening's lattice again, path lit, the docker command and Quick start beside it.

## Three lines
The one action (old first screen had 11 exits: 5 nav, 4 header buttons, Quick start, Join us on GitHub): **Quick start** (run it). GitHub and community become text links.
The alternative / villain: access checks hand-rolled into application code: the if-statements that decide who sees what (Virtool's "hand-rolled access control solutions").
The problem: external: permission rules are scattered through the codebase. internal (as copy): "The code that decides who sees what is the code nobody wants to touch." philosophical: who can do what should be written down where everyone can read it, not buried in branches.

## Idea
Three candidates:
1. Behaviour/drawing: OpenFGA's own dot lattice is already a graph of relationships → the page lets the lattice answer one check, bond by bond.
2. Layout: every check is one sentence with three blanks (user, relation, object) → the page is that sentence, filled in section by section.
3. Material: OpenFGA asks you to write authorization in plain sentences first → the page turns one plain sentence into a model, tuples and an answer.

Tests: 1 passes phone ("their dot picture lights a path from a person to a document to show why she can see it"), swap (a rival with no lattice art and no tuples cannot carry it), ten questions 9/10 (table = tuples as bonds; button = lit dot; quotation = adopter's own sentence beside its mark in a grid cell; number = count of bonds in the path; empty state = broken bond, false; picture = the lattice; section break = a bond crossing; footer = the grid fading; phone = lattice above, cropped; last screen = path lit). Literal check: the lattice is the brand's art, not a picture of the word "authorization". 2 fails the middle (SDK list as blanks reads forced, see sketch B2). 3 is folded into 1 as the "fit" beat.

Close to core.md's example ("every answer is a path through relationships"). Kept because it is built from this subject's own art and own tuple syntax, which the example could not know; noted in summary.

Chosen: 1, by the middle frame. A2 (SDKs as five dots bonded to one server dot) reads as structure, not decoration; B2 reads as a gimmick.

Rules: shape: the dot and the capsule bond, on the lattice's 56 px pitch.   behaviour: bonds light to make a path; a fact is a bond.   limit: no cards, no icon tiles, no boxed panels, no numbered steps.   signal: neon green = a relationship that exists (a lit bond, the one action); cyan = a relation name.   voice: the docs' plain sentence: "A user can view a document if they are a viewer of its folder."

## Signature object
What it is: the brand lattice, read as a graph: dots are users, groups and objects; bonds are tuples.
Opening state: lattice at right, most bonds as on today's art, two dots ringed: user:anne and document:roadmap; the headline asks "Can anne view the roadmap?"
Decisive state (peak, ~60%): full-width lattice, everything dim except the three-bond path anne → organization:acme → folder:product → document:roadmap, each bond labelled with its tuple, and at the end `allowed: true`. Beside it the same lattice with the membership bond cut: `allowed: false`.
Answered state (ending): the first screen's composition at the same size, path lit, headline "Anne can. Now ask your own question.", docker command and Quick start inside it.
Sameness check: first screen is text-left, graphic-right (habit 1). Reason: the lattice-right composition is the brand's current first screen and its art; the opening state is a question, not a verdict, and the verdict is held for the peak in the brand's own graph. No monospace whole page, no left dot line, no huge single word, no 01/02/03, no logo slider, no closing band. The peak's deeper ground (#131519) is the brand's own second ground from the old quick-start band; the only hard cut.

## Plan
Six sentences:
1. Once: you build an app where people share things, and each feature asks "who may see this?" (first screen: the question)
2. Every day: the answer is another if-statement, and the code that decides who sees what is the code nobody wants to touch. (problem beat)
3. Until: OpenFGA lets you write the rules down once, as a model of types and relations. (model beat)
4. Because of that: your app asks one question from any language, and the store answers it. (SDK beat)
5. Until finally: the answer is a path you can read: three tuples, allowed. Remove one and it flips. (peak)
6. Ever since: teams at Grafana, Canonical, Docker, Supabase run it in the open, and you can start it with one command. (proof, then ending)

Objections and published counters:
| Objection | Counter (published) | Rung |
|---|---|---|
| Effort: "replacing my checks is a rewrite" | one docker command; SDKs in five languages; the same `check` call in each | 5 |
| Fit: "my rules are roles, or odd" | the docs' plain-sentence method; RBAC, ReBAC, ABAC via conditions; named modeling guides | 6 / 5 |
| Trust: "is anyone running this?" | adopter marks; Grafana Labs' own sentence from ADOPTERS.md | 2 |
| Lock-in: "who controls it?" | CNCF incubating, Linux Foundation, RFCs, public roadmap | 3 |
| Speed: "an extra network hop" | their own claim: "designed to answer authorization check calls in milliseconds" | 6 |

Beat table:
| # | Section | Sentence | Objection | Idea here (motif state) | Figure | Ground / density | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|
| 1 | First screen | Once | (orient) | lattice, two dots ringed, question pending | lattice | dark / open | 1 | the ringed anne dot drops into the next section |
| 2 | The if-statements | Every day | Effort | left: a column of seven tangled if-statements drawn as broken bonds; right: one `check` call as one bond | the internal-problem line | dark / dense-left | 0.8 | a single bond runs on |
| 3 | Write it down once | Until | Fit | plain sentence → DSL → lattice types (type dot, relation bond); six modeling guides as tiny lattice glyphs | the DSL | dark / medium | 1 | the `viewer from parent` bond carries down |
| 4 | Any language | Because of that | Effort, speed | five SDK dots bonded to one server dot, each with its one-line call; storage dots bonded below | the fan | dark / dense | 0.9 | hard cut to deep ground |
| 5 | PEAK: the answer | Until finally | (proof by the thing itself) | full-width lattice, path lit, tuples labelled; second state, bond cut, false | the lit path | deep / open | 1.2 | lattice fades up into proof grid |
| 6 | Who runs it | Ever since (a) | Trust, lock-in | adopter marks in lattice cells; Grafana's sentence alone in one cell row; CNCF mark | the Grafana sentence | dark / medium | 1 | grid closes into first-screen composition |
| 7 | Ending | Ever since | (decide) | first screen again, path lit, command + Quick start | lattice | dark / open | 1 | footer |
| 8 | Below ending | (reference) | | resources + get involved links, compressed | | dark / dense | 0.4 | |

Turn: 4→5 (medium: from words and code to the picture itself; plus scale). Peak: 5, the one picture at full width. Silent beat: dropped (short page).

First and last frames, as a pair:
| First | Last |
|---|---|
| wordmark; H1 "Can anne view the roadmap?"; line; Quick start + GitHub link; lattice right, two dots ringed, no path | wordmark; H1 "Anne can. Now ask yours."; docker command with copy; Quick start; same lattice, path lit, `allowed: true` |

Reference blocks: adopter strip: carried in the lattice grid (beat 6). Six features: merged into beats 2 to 6. Resources and Get involved: compressed below the ending.

## Pre-build check
1. Idea: the brand's dot lattice is a graph of relationships, and the page lets it answer one access check, bond by bond.
2. Signature object: the lattice as a graph: question pending (two dots ringed) → path of three tuples lit, true (and cut, false) → the opening lattice resolved beside the action.
3. One action: Quick start, beside the docker command, inside the ending's text column under the H1.
4. Internal-problem line: "The code that decides who sees what is the code nobody wants to touch."
5. Middle: if-statements (effort): broken bonds vs one bond; model (fit): sentence to DSL to typed dots; languages (effort, speed): a fan of SDK dots into one server dot; proof (trust, lock-in): marks sitting in lattice cells.
6. First and last: see the pair table above.
7. Brand art: the lattice at opening (pending), peak (full width, lit), ending (resolved); the wordmark at opening and ending.
8. Unlike a rival's page from this skill: a rival (Permify, SpiceDB, Cerbos) would get its own file or schema; this one is built from OpenFGA's existing dot-lattice art and its user/relation/object tuple syntax, and its colours encode its DSL's own type/relation highlighting.

## Revision (after critic: composed)
1. Peak: second full-size state, membership removed, allowed: false.
2. Hero: grid dimmed so the endpoints are the figure; labels in cleared gaps; 7-row phone grid; ending drops the repeated wordmark.
3. SDK fan drawn as motif bonds from each row's dot; storage in the same hand; logo wall cut to one row of six.

## Status
final
