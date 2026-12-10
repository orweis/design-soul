# Score: Permit.io home page

Opens with: a promise (headline, the mascot at the gate, and the question the product answers)
Body: story with a list inside (the "who works the policy" list and the proof block)
Scope: rebuild. The old page is already a long dark story with its own illustrated world; the rebuild keeps that world and the copy's best sentences, and re-scores the order.
Copy: may be rewritten (concept). The owner's own sentences are kept wherever they carry a beat.

## 1. Look

`look.js` on https://www.permit.io (10 Dec 2026): page 14,530 px tall, 13 frames in the strip, one dark-indigo texture throughout (value range 0.13, density range 0.3), 14 boxes in the first two screens, 8 lists ruled on every row, 7 left edges in frame 8, header 117 px on the phone. The first screen is a full-bleed painted video (an Akita in a purple collar with a check tag, castles, a harbour) with the headline top left and a right-aligned subhead and two buttons over the picture. Every later section is the same dark navy with a painted picture in a rounded frame, a heading, bullets and the same pair of buttons ("Book a demo", "Talk with our engineers") repeated eleven times.

### Material (ten facts, no adjectives)

1. Permit answers one question for every human, service and agent: "Can this identity perform this action on this resource, right now?" and returns allow or deny with the reason attached.
2. The decision is made by a policy decision point (PDP) in the customer's own network (OPA or Cedar), kept up to date by OPAL; the managed Cloud PDP is the alternative.
3. In code the decision is one call: `permit.check(user, action, resource)`; the docs' container PDP listens on `localhost:7766`.
4. One agent action meets four enforcement points that ask the same policy: MCP gateway (this tool, these arguments?), API gateway (this endpoint?), application (this record in this tenant?), database (this column?).
5. "A prompt injection that slips past one check still meets the next." (owner's sentence)
6. Agents get a subset of a human's permissions by delegation; "Revoke the human, and every agent acting for them stops."
7. Models: RBAC, ABAC and ReBAC (and PBAC) through one check API; policy in a no-code editor and as code in Git.
8. Every decision is logged, explained and forwardable to a SIEM.
9. Nexus PDP, measured on one 2-CPU pod in October 2026: p99 RBAC check 5.6 ms, p99 three-hop ReBAC check 11.3 ms, 658 RBAC checks/s.
10. The company's mascot is an Akita with a purple collar whose tag is a check mark; the product's logo is the same dog's head; every section of the site is illustrated with that dog at work.

Native object: the decision: subject, action, resource, verdict, reason, and who decided it.
Its states: allowed, denied, waiting for a human approver, logged.
The sentence only they say: "Authentication says who. Permit decides what." and "A prompt injection that slips past one check still meets the next."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The Akita mascot, filling the first screen | amplify: it becomes the gatekeeper and recurs as a sequence (at the edge, checking an identity, walking the chain of gates, walking through the open gate at sunrise). Same first-screen prominence |
| The illustrated world (painted scenes, sunset and indigo light) | carry: the owner's own pictures, used as a sequence, not a set; no new pictures in another hand |
| Logo mark (dog head with check) + "Permit.io" set in type | carry, real SVG |
| Announcement bar "NEW · Software Factory Security … Learn more" with close | carry |
| Nav: Products, Solutions, Developers, Resources, Trust, Pricing | carry (as links; the old dropdowns are retired to plain links in the concept, named in not_checked) |
| GitHub star pill "5.5k" | carry |
| Theme toggle | carry: a working light/dark switch |
| Get Started, Book a demo (orange filled) | carry both, same place; Book a demo keeps its filled weight but turns ink-white because orange is given one meaning (see Signal). Recorded override |
| Start building / Talk with our engineers (Slack) / "Securing AI coding agents? See how" | carry, first screen |
| Customer marks (13 real SVGs) | carry, right after the first screen as one still grid, not a belt |
| Trust strip: SOC 2 Type II, cloud/hybrid/on-prem, every decision logged, open standards; Trust Center link | carry, beside the marks |
| The example decision record (ALLOW, agent:invoice-assistant for dana) | amplify: it becomes the page's native object and recurs (allowed, then denied at the peak) |
| "How a permission decision is made" five steps | carry, drawn as one gate |
| Four enforcement points diagram | amplify: it is the page's spine |
| Software Factory Security section with four numbered points | carry, compressed |
| RBAC / ABAC / ReBAC models | carry, with the real policy editor screen |
| Nexus PDP benchmark numbers | carry, set large |
| Teams list (Developers, Architects, Security & IAM, Product & Ops) | compress into one list |
| "Watch the decisions" (Monitor/Detect/Recommend), Elements/GitOps/audit | compress into the same list block |
| Compliance chips (SOC 2, HIPAA/GDPR/CCPA ...) | compress into the proof block + footer |
| Closing "Never build permissions again" + "Or explore the docs" | amplify into the ending |
| Footer link columns and social links | carry |
| Eleven repetitions of "Book a demo / Talk with our engineers" | retire, replaced by: the pair in the header, first screen, and ending only, plus one quiet engineers link mid-page |
| Hero video loop | retire, replaced by: the still painting of the same dog (nature.jpg, the old page's own hero still) — reduced motion and weight; the dog stays the figure |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Headline "Runtime Access Control for the AI Era." and footer tagline | permit.io home | 10 Dec 2026 |
| "Fine-grained authorization as a service — for applications, APIs, and AI agents." | home | 10 Dec 2026 |
| "Policy as code, a no-code editor, and local PDPs. Used by teams shipping permissions in enterprise, fintech, healthcare, and government." | home | 10 Dec 2026 |
| "Can this identity perform this action on this resource, right now?" | home, decision steps | 10 Dec 2026 |
| "Authentication says who. Permit decides what." + paragraph | home | 10 Dec 2026 |
| Example decision record (agent:invoice-assistant for user:dana@example.com, approve, invoice:8841, reason, PDP in your VPC) | home, labelled EXAMPLE | 10 Dec 2026 |
| Four enforcement points and their questions; "A prompt injection that slips past one check still meets the next." | home | 10 Dec 2026 |
| Software Factory Security text, four points, Claude Code, Cursor, Codex named as fleets | home | 10 Dec 2026 |
| RBAC/ABAC/ReBAC texts; "Banker can Approve Loan" example policy | home | 10 Dec 2026 |
| Policy editor screenshot (Admin / Document: create, delete, publish ticked; read, update not) | docs.permit.io quickstart video "check-policies", frame at 14.5 s | 10 Dec 2026 |
| `permit.check()`; Cloud PDP URL; container PDP on localhost:7766; `npm install permitio` | docs.permit.io/overview/connecting-your-app | 10 Dec 2026 |
| Nexus PDP: 5.6 ms, 11.3 ms, 658/s, one 2 CPU pod, October 2026; built on SurrealDB, NATS, OPA | home | 10 Dec 2026 |
| Delegation texts (Human delegation, scoped permissions, intent check, runtime policy) | home | 10 Dec 2026 |
| Teams texts; Monitor/Detect/Recommend; Elements, GitOps, audit | home | 10 Dec 2026 |
| SOC 2 Type II attested; HIPAA BAA available; GDPR; CCPA; CNCF Silver Member | home trust strip, pricing footer | 10 Dec 2026 |
| Customer marks: Cisco, Intel, bp, Honeycomb, Palo Alto, Rhapsody, Stigg, Foxit, Nebula, RiskSmart, WingWork, Granulate, OEC | home, /logos/customers/*.svg | 10 Dec 2026 |
| Quotation, Tal Saiag, Granulate Founder & CTO: "At Granulate we optimize our customers' most critical systems; as a result, getting access control right is of the highest importance. Full stack permissions as a service allows our developers to focus on their core product." (first two sentences of the quotation) | permit.io/pricing | 10 Dec 2026 |
| GitHub stars 5.5k | home nav | 10 Dec 2026 |
| "Community: Free Forever" plan | /pricing | 10 Dec 2026 |
| The deny record at the peak (invoice:8842, intent "summarize") | made for this page, labelled "Example" on the page, built in the shape of the owner's own example | — |
| The `if` statements beside `permit.check` | written for this page, labelled "Example"; the check call follows the docs' Node SDK | — |

## 2. The idea

The one fact true here and of no rival: Permit is the one policy asked at every layer an agent's action passes through (MCP gateway, API gateway, app, database) — and its own world is a dog standing guard.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. One action is asked at every gate → the page is a descent through gates; each section a gate that asks and answers | layout + behaviour | "You follow one agent's request down through each checkpoint; every section is a gate that asks its question and lets it through or stops it." | Oso/Cerbos check in the app only; the four-gate descent is Permit's. Partly fits a gateway vendor, but not with the dog and the delegation | 9 (table = gate rows; button = the opening; quotation = a customer who let it in; number = how long a gate takes; empty state = a closed gate; picture = the dog at that gate; section break = the gate bar; footer = the log; phone = bars stack full width; last screen = the question answered). Weak on price |
| B. Every decision has a reason → every block is a decision record (subject, action, resource, verdict, reason) | material | "Everything on the page is written as a permission decision with its reason." | Fits Oso, Cerbos, OpenFGA equally | 7, and it is the skill's own habit (record in mono, label/value rows between hairlines = Hallmark "Spent") |
| C. Policy is a grid of roles and actions → the page is the policy editor's grid; sections are roles, the visitor ticks | layout | "The page is laid out like the grid where you tick what each role may do." | Fits any RBAC tool | 5; the middle frame (teams) collapsed into ticks with nothing to say |

This skill's habits the chosen idea uses, and the subject's reason for each:
- Decision record in mono: used twice only (allow, then deny), because it is the owner's own example record and the native object; everything else is set in Manrope.
- Dark ground: the owner's brand ground and its painted world are dark indigo; kept, not chosen. The ground deepens with the descent and ends in the owner's sunrise picture, so it travels.
- Not used: left line with dots (the gates are horizontal bars across the page), giant single word, struck list, no-pictures, grey honesty notes.

Two-frame sketches made for: A and B (`sketches/a-open.png`, `a-mid.png`, `b-open.png`, `b-mid.png`, sheet `sketches-sheet.png`). Middle frame for both: the teams list, the dullest content on the page.
Chosen, and what it did with the middle frame: A. In A's middle frame the four teams were rows hanging from gate bars with the opening offset, and the right column became "allow: edit policy in Git" — what each team is permitted to do. It read as the page's own thing. B's middle frame was label/value rows between hairlines: the Spent look exactly. Lesson from A's frame taken into the build: a bar on every row is the "rule on every row" fault, so gate bars mark sections (layers), and rows inside are grouped by distance.

## 3. The rules

- Shape: the gate — a horizontal bar across the full width with one opening in it. Each bar is a layer; the opening is where a request may pass.
- Behaviour: every section asks one question at its gate and answers it; what is allowed passes through the opening, what is refused stops on the bar.
- Limit: Manrope (the brand's face) for all words; IBM Plex Mono (the old page's mono) only for what a PDP or terminal prints. No bordered feature cards, no icon grids, no glow behind panels, no gradient type, no moving logo belt, no left rail. Only the owner's own pictures; no generated pictures.
- Signal: purple — the collar tag's check — means "permitted": the opening in each gate, the allow verdict and the primary action. Orange, the brand's second colour, means "refused" and appears once, at the peak. The "Book a demo" button gives up its orange for ink-white (override recorded).
- Voice: the PDP's: a plain question, then a verdict with its reason. "May this agent call this tool, with these arguments? Allowed — Dana delegated it, and it is inside her limit."
- The one place the rules break: the peak. One gate has no opening: its bar runs unbroken edge to edge, in orange, and the request stops on it.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the dog sits at the gate; the bar crosses the bottom of the painting with its opening at the dog; the question is written above the opening |
| Navigation and its smallest control | the header's lower edge is a thin gate bar with its opening under the active "Start building"; focus rings are the purple opening colour |
| Where-you-are marker (long pages) | a small four-gate counter in the header on scroll — MCP · API · App · Data — the current layer lit purple; it turns orange only while the peak is on screen |
| Section headings | each section's heading is its gate's question or its verdict |
| Break between sections | the gate bar; its opening moves along the width section by section (left, centre, right), as the request goes down |
| List or table row | rows hang under their gate, grouped by distance; the right column says what is permitted ("may: edit policy in a pull request") |
| Buttons and links | the primary button is the opening: purple, square-ended, with a notch-free flat shape that matches the gap; hover widens the gap (padding grows) |
| Numbers and data | "how long a gate takes": the Nexus p99 numbers set large on the bar |
| Pictures | the owner's dog paintings as a sequence of states, each at its gate, cropped to the bar's width, captioned with the gate's question |
| Quotations and proof | the customer marks sit on the first gate's ground as "who already let Permit in"; the quotation is a voice, set plain, attributed |
| Footer | the last bar is the decision log: the footer opens with a one-line log of the page's two decisions (allow, deny) — then the link columns |
| Phone layout | bars full width; the opening shrinks to the button width; sections stack, record rows stay label-beside-value |
| Last screen | the dog walks through the open gate into sunrise; the first screen's question is answered: "Allowed." with Start building |

## 4. The score

### The story

1. Once your product's permissions lived in a roles table and a pile of if statements.
2. Every day tenants, attributes, relationships and now agents acting for users multiplied those checks in code security could not review.
3. Until Permit took the decision out of the code: authentication says who, a PDP in your network decides what, and logs why.
4. Because of that one agent action is asked the same policy at every gate it passes — the MCP gateway, the API, the app, the data — and a fleet of coding agents can run inside one chain of control.
5. Until finally an injected instruction pushes an agent past what its human delegated, and the next gate refuses it, with the reason in the log.
6. Ever since, the same question gets the same answer everywhere, in milliseconds, next to every service — and the gate is open for you to start building.

Source sections cut or merged, and why:
- "Keep your IdP. Add authorization." merged into beat 3 (repeats "Authentication says who").
- "Authorization as infrastructure" and "Control, data, and enforcement in one stack" merged into beat 5 (models and editor) — they say the same thing twice.
- "The same policies follow agents to every tool" becomes beat 4, the spine.
- "Developers first" + "Watch the decisions" + "Elements, GitOps, and audit" compressed into one list (beat 9).
- "Trusted where access control is mission-critical" chips compressed into the proof block (beat 2) and footer.
- Eleven CTA pairs reduced to three.

Reference blocks:
- Customer marks + trust strip: carried as one still grid right after the opening (same position as the old page).
- Teams/monitor/Elements: compressed into one dense list block after the peak.
- Benchmarks: carried in the idea's shape (how long a gate takes) as the release before the ending.
- Compliance chips: compressed into the proof block and footer.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 (asked) | promise | gate introduced: bar across the painting, opening at the dog, the question above it | the Akita at the gate (painting) | the painted sky upper left / headline field | picture | open | wide | 1 | the bar runs out of the picture into the proof block |
| 2 | — | prove | the ground behind the first gate: who already let it in | 13 customer marks, one still grid | right third beside the trust facts | indigo 1 | dense | medium | 0.6 | shared left edge |
| 3 | 1–2 | orient | no gate yet: checks scattered in code | two code samples, if-pile vs one check | left half, headline field | indigo 1 | open | close | 0.9 | the single `permit.check` line becomes the opening of the next gate |
| 4 | 3 | show | first full gate: identity → request → [PDP opening] → decision → audit; ALLOW record passes through | the example ALLOW record | above, around the heading | indigo 2 | medium | medium | 1.1 | the record's reason line drops into the next section |
| 5 | 3 | show (thing itself) | what is behind the opening: the policy | real policy editor screenshot, flat | left column | indigo 2 | open | close | 1 | caption sits on the next bar |
| 6 | 4 | show | the descent: four gates stacked, opening moves right at each; the request pill passes through each | the dog walking the chain of gates (owner painting) + four gate rows | right of the rows | indigo 3 (deeper) | dense | wide | 1.4 | last gate (database) → fleet |
| 7 | 4 | show | many agents, one chain: four numbered controls | software-factory painting | upper right | indigo 3 | medium | medium | 1 | — |
| 8 | 5 (approach) | turn | viewpoint: from the system to the agent's side — delegation, the dog checks an identity | delegated-access painting, large | left | indigo 4 | open | close | 0.9 | hands over to silence |
| 9 | 5 | silent | one sentence: "A prompt injection that slips past one check still meets the next." | the sentence | all around | indigo 4 | silent | — | 0.7 | the bar below it is the peak |
| 10 | 5 | peak | rule broken: the bar has no opening, runs edge to edge in orange; DENY record stops on it | the orange unbroken bar + DENY record | lower half, wide | indigo 5 (deepest) | open | wide | 1 | the log line carries on |
| 11 | 6 | compare | who works the policy (list): may-lines per team, plus monitor/detect/recommend | the list | right margin | indigo 3 (rising) | dense | medium | 1 | — |
| 12 | 6 | prove | how long a gate takes: three numbers on the bar; Granulate quotation | 5.6 ms | left half | indigo 2 | open | close | 0.8 | — |
| 13 | 6 (answered) | return | the gate open: the dog walks through at sunrise; "Allowed." answers the first question | the sunrise portal painting | sky / centre field | picture (light) | open | wide | 1 | footer begins with the log |

Turn is beat: 8. Kind of turn: viewpoint — from the system's gates to the agent's own side: a delegated identity, examined.
Peak is beat: 10. Kind of peak: the emptiest screen after a run of full ones, holding the one refusal; the only orange on the page; the only bar with no opening.
Silent beat: 9, the owner's sentence about the next check.
First frame and last frame, as a pair, at the same weight: First — the dog faces us at dusk, sitting at a gate, above it "Can this identity perform this action on this resource, right now?" Last — the same dog seen from behind walking through the opened gate into sunrise, the same question with its answer "Allowed." at the same headline size, and the same Start building button.

### Space

First-screen studies made (three arrangements), and the one chosen: see §5.
Grid: 12 columns in 1440 with 80 px margins; three verticals: 80 px (text edge), 560 px (second column / opening start), 1360 px (right edge).
Distance tiers: 8 inside a unit / 28 between units / 200+ between sections (≈ 25×).
Type stance: a calm headline (64–72 px) with the scale spent on the painting; body 18, small 14, mono 15. Three sizes per screen.
First screen: figure the dog; emptiness the dark sky on the left where the headline sits; order: dog → headline → the question at the gate → Start building.

### What the visitor is shown

The one picture only this subject could have: the owner's Akita, the guard who checks — as a sequence of four states (facing us at dusk; checking an identity; walking the chain of gates; walking through the open portal at sunrise).
Real views of the thing itself, and where each sits: the policy editor screenshot from the docs, beat 5, before the midpoint; the example decision record (the owner's), beat 4; the `permit.check` call, beat 3.
Proof marks kept: 13 customer SVGs, beat 2; SOC 2 / HIPAA / GDPR / CCPA / CNCF as text in the proof block and footer (the old page set them as text chips too).
Medium and line: the owner's painted scenes only; diagrams are type and bars in CSS, no icons.
Palette: indigo ground, ink white, purple for permitted, orange once for refused.
Crop and frame: paintings full-bleed or cropped to the column with square corners and no frame or glow; the screenshot flat, true proportion, with a hairline.
Never in them: new generated pictures, faces of real people (the screenshot's avatar is cropped out), the ISO/compliance-badge painting (it shows an ISO 27001 badge the site does not claim).

### Space (filled after the studies)

First-screen studies made (three arrangements), and the one chosen: `studies/s1` (painting full-bleed, headline in the sky, bar across the bottom), `s2` (painting on the right 57%, headline on the plain indigo field on the left, one bar crossing both halves with its opening under the dog), `s3` (painting as a band across the top, bar as its lower edge, headline and question below). Squints side by side in `studies/studies-sheet.png`. Chosen: s2. In s1 the headline sits on painted sky (text on texture, and "headline in the sky" is the worn move); in s3 the dog shrinks to a band and the headline loses its field. In s2 the dog is the one figure and the left field is one connected quiet shape; the bar is what joins the halves, so it is not just a split hero (Hallmark's "page you would make anyway" lists the split hero; the crossing bar is the reason it stays).
Readings of the three: consolidation 0.20 / 0.14 / 0.21, masses 2 / 2 / 1 — all read low because the painting counts as busy; chosen by eye.

## 5. Build

Rough pass (whole page, real headings, blocks at true size): `studies/rough.html`, strip `studies/rough-strip.png`. What the strip showed: value range 0.14 and density range 0.11 — one dark texture top to bottom, and frames 6 to 9 (descent, fleet, delegation, silence) interchangeable. What moved:
- beats 3–5 (the code, the first gate, the policy editor) moved onto a light ground: "the app layer", where people work, and the policy editor screenshot is itself a light interface. The dark begins when the page goes down the stack with the agent (beat 6), deepens to the peak and lifts toward the sunrise. Value range in the build: 0.93.
- gate bars kept only at layer boundaries (hero, first gate, four layers, peak, speed, ending); rows inside sections grouped by distance (the A sketch's bar-per-row was the ruled-row fault).
- section heights varied (silent beat 0.6 screen, descent 1.5).

Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold --custom` in `after4/`; tokens.css filled with the brand's indigo, purple and Manrope). Read: SKILL.md, direction.md (incl. Spent). Not read: layout/genre/theme files (custom route replaces them), gates.md, patterns.md. Hallmark's hero-review and finish-review subagents not run (step 7 of this skill is the review).

| Builder finding | Why the subject wins |
|---|---|
| FAIL 19, dash in copy | the em dashes are in the owner's own sentences, kept verbatim; my own copy's dashes were replaced |
| FAIL 58, 177 words on one screen (fleet section) and WARN 1,545 words on the page | owner's copy carried as evidence (the four Software Factory controls, the four layers); the score sets the length |
| FAIL 54, "ALLOW" before the ending's h2 read as an eyebrow | it is the verdict answering the first screen's question: the idea's last beat |
| WARN 59, 14 sections (6–9 advised) | the score sets thirteen beats; three of them are short by design (proof, silence, numbers) |
| REFLEX 77, thin section .hush | it is the silent beat |
| REFLEX 24b, spacing off the 4px scale (54) | spacing follows the score's three distance tiers; waived in the stamp |
| WARN 42, five link columns in the footer | the owner's footer columns are kept (Keep list) |
| REFLEX 49b, long footer link labels wrap at 320–1024 px | the owner's product names; left to wrap |
| Spent: "near-black with one neon accent" | the dark indigo and the purple are the brand's (Keep list); purple is given one meaning, and the page travels light→dark→dawn instead of sitting in one dark |
| Spent: mono labels | mono is used only in the two decision records, the code, the "policy check: allow" marks and the footer log — things a PDP prints |

Fixed from the lint in one pass: tokens.css placeholders filled; every colour literal moved into tokens; accent darkened from #974ef2 to #8f45ef so white on purple passes 4.5:1 (4.82); hero no longer sized in vh; 1920 px alignment (content now caps at 1440 and centres); phone menu panel no longer laid out off-screen when closed; toggle 44 px; weights cut to 400/600/800; typographic apostrophes; the "New: Software Factory Security" eyebrow cut (the announcement bar carries it); the peak heading set wholly in the refusal colour instead of one coloured word.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 (first build) | dog is the figure; text block second; quiet field small (headline + lede + buttons + see-how + question fill the left) | it moves: light band 3–5, dark descent 6–10, orange bar at 10, dawn at the end; but the ending fell beyond the 12,000 px capture; gaps of 300–360 px between sections in frames 3, 5, 7, 11, 12; customer marks half invisible (dark SVGs on dark) | marks set to one tone (white at 78%), section paddings tightened, code font fixed (fallback monospace), toggle icon replaced |
| 2 (after lint fixes) | unchanged | one gap left (frame 11, beside the teams list, framing it); page 13,023 px, ending still past the capture | heights trimmed ~440 px so the ending lands inside the strip (frame 13) |
| 3 (final) | same figure; consolidation 0.14 because the painting reads busy to the script | 13 frames; value range 0.93, density range 0.37, 5 ground changes, no dead gaps; first and last frames mirror (dog facing us on the right at dusk / dog walking away through the gate on the left at sunrise) | — |

Remaining: frame 4 has 7 left edges (the five-step decision flow, each step its own column); left as it is because the five columns are the decision's five stages, true peers. Phone header 100 px is the kept announcement bar (40) plus a one-row 60 px nav.

Self-check (not fresh eyes; read cold from the strip and squint):
- Q2 reach: the gate is visibly at work in frames 1, 4, 6, 7, 10, 12, 13; frames 2 (marks), 5 (policy editor) and 11 (teams list) could sit on another site with little change, though 11's "may:" lines carry the verdict voice.
- Q3 figure: frame 1 the dog; 3 the purple code block; 4 the ALLOW record; 5 the screenshot; 6 the chain painting then the stacked bars; 8 the delegation painting; 9 the sentence; 10 the orange bar; 12 "5.6 ms"; 13 the portal. Frame 11 has no single dominant.
- Q6 tempo: the turn (frame 8, painting close-up of the dog examining an identity) is readable; the peak (frame 10, the only orange, the unbroken bar) is findable without reading. Frames 6–7 are similar dark dense frames.
- Q7 ending: the last frame answers the first at the same headline size, mirrored, with the same question now carrying ALLOW and the same Start building.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (overall 6/10; old vs new: better) | 1. Make the bar mean only the check: drop the pale rail, end the hero and ending bars at the picture's edge, step the segment across the four rows, set the MCP row to deny in orange. 2. Put every second column on one line and close the dead left columns (sticky titles; quote under the stats). 3. One hand for pictures: merge the two agent frames, keep the magnifier dog, drop the ghost workshop, remove the closing portal's garbled lettering. | the decision-record thread (ALLOW → DENY → the two-line log) | see "Revision 1" below |

### Revision 1 (after round-1.md)

Draft captures copied to `design-soul-4/draft/` before any change.

Taken, first screen first:
- **The bar.** The 10 px pale rail is gone. A gate is now a 1 px dim hairline with a gap, and the 4 px purple sill sits in the gap. The rule reads: the purple segment is the check, and the gap is the gate. The hero bar is now the hero's bottom edge, so the photo ends at it and nothing hangs below. The ending's bar is the section's bottom edge.
- **Phone first screen.** The announcement now shows "Software Factory Security is live." between New and Learn more. The painting is cut to 240 px, so the headline, lede and Start building all sit in the first 844 px.
- **The MCP row (frames 6 and 10).** Each row now names the request it passed ("approve invoice:8841: allow"). The MCP gateway row adds, in the refusal colour, "approve invoice:8842: deny, outside delegated intent (below)". Frames 6 and 10 now tell one story. Score change: orange means refused, and it appears where the refusal happens, small on the MCP row and large at the peak.
- **The segment steps.** It moves left to right row by row (30%, 46%, 62%, 78%).
- **One second column.** Every two-column section now uses one split (5fr / 7fr, gap 72 px), so the second column starts at x = 655 px at 1440 everywhere. That covers the marks, the code, the ALLOW and DENY records, the policy body, the layer questions, the agents text, the silent sentence, the teams list, the stats and quote, and the closing copy. The hero picture also starts on that line. Left-column titles stick while their right-hand content scrolls: code, the factory block, teams, and the agents picture. The quote now hangs under the stats in the second column.
- **The ALLOW chip.** It now sits beside its label, at the head of the record.
- **Light bands.** The four ground changes in frames 2–5 are now one light ground for the three app-layer beats. The policy editor runs the full container width below them.
- **The policy editor.** It is a new frame from the same docs video, at 13.5 s, with the whole window and sidebar down to "Connect" and the SDK note. The avatar and cursor are cropped off at the right edge. It is shown at 1280 px wide, where the labels are readable.
- **ABAC and ReBAC wording.** My lines are replaced by the owner's: "User, resource, and environment attributes when a role is too blunt. Time of day, tenant, region, data classification — evaluated at decision time." and "Graphs instead of flat roles: owner, member, parent, caregiver. Policy follows the relationship, including when the subject is an agent acting for a user." Both were read from the live home page's tabs on 10 Dec 2026.
- **One hand.** The fleet beat and the delegation beat are merged into one agents section (the turn). The magnifier dog is kept, held beside the delegation text. The storybook ghost workshop is dropped. The neon three-gate painting (platform-chain) is dropped too: it shows three gates for four points, and I may not repaint it. The four rows are now the figure of the descent.
- **The closing portal.** It is cropped to the inside of the ring, with the sunrise city and the dog walking up the steps (pixels 482–902 × 150–698 of the owner's file). That removes every glyph and the stray neon tube. It is shown at that size beside the closing copy, not enlarged. The dog paintings that remain are the dusk portrait, the magnifier and the portal interior: three near-photographic paintings in the owner's one series.

Declined, with reasons:
- **"Drop the pale rail entirely, keep only the purple segment."** Taken only in part. A 1 px dim hairline stays, because without it there is no gap and so no gate. It is now dimmer than the text, as the critic wanted.
- **"Redraw the frame 6 gates as four gates."** Declined. The truth limits forbid repainting the owner's art, and I may not generate the mascot. The picture is dropped instead.
- **Restore orange on Book a demo** (noted as lost in Q12). Declined. Orange is the refusal signal, and the button keeps its filled weight in ink-white.
- **Restore step icons and the full-bleed story world** (Q12 losses). Declined. Icons are outside the limit rule, and the hero keeps the owner's own still of the dog in its landscape.
- **Frame 4's seven left edges.** Kept. The five stages of a decision are true peers.

Readings after revision (`after4/after4-*`):
- value range 0.95 (was 0.93);
- density range 0.34;
- ground changes 3 (was 5);
- section height variation 0.67 (was 0.27);
- no dead gaps (was one);
- worst frame 7 left edges, frame 4 (the five steps); every other frame has 1–4;
- page 12,339 px, with the ending and decision log inside the strip;
- phone: no overflow, one-row nav, announcement with its message, Start building on the first screen.

Lint (Hallmark sloplint --render), two runs in the revision:
- Run 1: 9 FAIL, 64 REFLEX, 10 WARN.
- Run 2: 3 FAIL, 64 REFLEX, 10 WARN. The three FAILs are the recorded overrides: 19 (dashes, the owner's sentences), 54 (ALLOW as verdict) and 58 (219 words on the agents screen, which is the owner's copy of two merged sections).
- After run 2, two CSS-only changes were made without a third run: the phone message's display order, and the agents section's bottom padding.

## 8. Finish and summary

True / Kept / Readable / Whole, with what was found:
- True: every number (5.6 ms, 11.3 ms, 658/s, October 2026, 5.5k stars, SOC 2 Type II etc.), name, mark and the Granulate quotation is on the True list. The two decision records and the `if` code are labelled "Example" on the page; the deny record is made for this page in the shape of the owner's own example. The GitHub count carries its date in a tooltip only (on the page it is the old nav's pill), not in visible text. The policy-editor screen is a real frame from the docs' video, cropped to remove a cursor and an avatar. No logo redrawn; no picture generated.
- Kept: every first-screen control of the old page is present (announcement + close, six nav links as plain links, GitHub pill, theme toggle (working), Get Started, Book a demo, Start building, Talk with our engineers, Securing AI coding agents? See how). 13 customer marks as real SVGs (the 14th file on the site, Salt, was not shown on the page and was not used). The mascot keeps first-screen prominence and appears four times. Retired: nav dropdown menus (plain links in this concept), the hero video (still of the same scene), ten of the eleven repeated CTA pairs, the "Trusted where access control is mission-critical" chip wall (folded into the proof block and footer), "Elements, GitOps, and audit in one flow" (folded into the policy caption and teams list), the Nexus architecture bullets (one line kept).
- Readable: white on purple 4.82:1 after the lint; focus ring from base.css on every control; headings h1 → h2 → h3 in order; every picture has alt text; no motion except colour transitions and the layer strip's fade (reduced-motion fallback from base.css); phone: no sideways scroll, one-row nav with a Menu control reaching every link and the theme switch.
- Whole: renders from its own folder (all assets local except Google Fonts); fonts load (look.js lists Manrope and IBM Plex Mono); no notes to self on the page; the code is valid JavaScript (`permit.check(user, action, resource)` with a resource object follows the docs; the first block is labelled as an example of hand-written checks); lint run three times, remaining FAILs recorded above.

The idea in one sentence: One agent action is asked the same policy at every gate it passes, so the page is that descent — each section a gate that asks its question and lets the request through or stops it, with the Akita keeping watch from dusk to sunrise.

Rules: shape = a full-width bar with one opening; behaviour = every section asks and answers, allowed things pass the opening, refused things stop on the bar; limit = Manrope + Plex Mono for machine output only, no cards/icons/glow/gradient type/logo belt/left rail, only the owner's pictures; signal = purple (the collar tag's check) means permitted, orange once means refused; voice = the PDP's question then verdict with its reason.

Story: (1) permissions lived in a roles table and if statements; (2) tenants, attributes, relationships and agents multiplied them; (3) Permit took the decision out of the code; (4) one agent action meets the same policy at four gates, and a fleet of coding agents runs inside one chain; (5) an injected instruction is refused at the next gate, with the reason; (6) the same answer everywhere in milliseconds, and the gate is open. Turn: beat 8 (frame 8), viewpoint — the agent's delegated identity, examined. Peak: beat 10 (frame 10), the gate with no opening, the only orange.

Kept, cut or merged, and why: see Keep table and "Source sections cut or merged" above. In short: everything the old first screen offered is kept; the mascot and its world are amplified into a sequence; the eleven CTA pairs, the duplicated "Keep your IdP" and "Authorization as infrastructure"/"one stack" sections and the chip wall are merged or cut because each repeated a sentence another beat already completes.

What fresh eyes said, and what changed: round 1 said *composed* (6/10, better than the old page). Its three changes were: the bar should mean only the check, every second column should sit on one line, and the pictures should be in one hand. To protect: the decision-record thread. All three changes were taken, within the truth limits, as set out in "Revision 1" above; declined parts are listed there with reasons. A second critic has not yet seen the revision.

Made pictures and their prompts: none. All pictures are the owner's own paintings (nature, platform-chain, software-factory, delegated-access-identity, cta-portal-sunrise) and one real screen from the docs. `pictures.md` led to the subject's own illustrated world first, and it was enough.

Not checked, placeholders, and what I am unsure of:
- Nav dropdowns not rebuilt; the six nav links point at one representative page each (Products → App and API Permissions, Solutions → Developers, Developers → docs, Resources → blog).
- The DENY example (invoice:8842, intent "summarize") is constructed for the page; it is labelled Example, but I have not confirmed that Permit's MCP gateway reports intent denials in that exact form.
- "The Community plan is free forever" is from /pricing; "No Blackout Features" and plan limits not used.
- Screen readers not tested; keyboard order checked only by reading the markup; the layer strip in the header is aria-hidden and JS-only (decorative position marker).
- Light theme checked on two screens only.
- The painting in the ending contains lettering/runes in the portal ring (owner's art, kept as is).
- Second fresh-eyes round not run yet.
- The sticky left columns were checked only in static captures, not while scrolling.
