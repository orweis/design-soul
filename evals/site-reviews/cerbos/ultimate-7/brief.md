# Brief: Cerbos

Kind of page: story (a product home page). The comparison table and the integrations list are reference blocks inside it.

## Material (ten facts)

1. Every request to Cerbos has the same three parts: a **principal**, an **action** and a **resource**. The answer is an effect, `EFFECT_ALLOW` or `EFFECT_DENY`, with the policy that matched (README; docs).
2. Policies are YAML files, "readable by security teams"; the docs explain them with numbered callouts (docs, resource policies).
3. The company is named after Cerberus: "the one dog nobody gets past"; "Cerberus decided whether you could pass. That is authorization, and it is the job we do." The mascot is Cerbie (About).
4. The decision point is open source, stateless, and answers in under a millisecond ("< 1 ms decision time", home page).
5. Cerbos "makes more than 10 billion authorization decisions a month" and is "in production at thousands of companies" (About).
6. Every decision is logged: who, what, when, which policy and version (home page, audit section).
7. A permission change is "a policy update instead of a code deploy, and access can be revoked on the next request, in seconds" (About).
8. Founded in 2021 by Emre Baran, Alex Olivier and Charith Ellawala, "three people who kept rebuilding authorization at every company they were part of" (About).
9. Four parts: Cerbos PDP (decides), PEP SDKs (enforce), Cerbos Hub (author, test, distribute, audit), Cerbos Synapse (fetches context) (home page).
10. The playground's own line: "Write a policy. Watch it decide." (play.cerbos.dev). The docs draw permissions as a matrix of actions against roles with an x in each allowed cell.

Native object: **the check** — one request, written principal / action / resource, waiting for its effect.
Its states: arriving (effect unknown) → decided (allowed or denied, with the matched policy) → logged (the evidence).
The sentence only they say: "the one dog nobody gets past."

## Keep (amplify or carry; first-screen controls ticked off when built)

- Cerbie, the mascot — **amplify** (from 190 px in a tile to the figure of the first screen).
- The logo, as the real file — carry. (This month's file wears a Santa hat; the plain file `/assets/cerbos.svg` is used.)
- Yellow #FFC11E and black #1B1C1E; pale #FFF0C7 — **amplify**.
- The first-screen art's behaviour: requests marked ✓ and ✕ passing the mascot — **amplify** (it becomes the idea).
- First-screen controls: announcement bar and ebook link; logo; GitHub stars 4.7k; Solutions, Product, Resources, Pricing; Try Cerbos; Book a call; Book a demo; the Security / Engineering / IAM tabs — carry, ranked below the one action.
- Customer marks (Wizeline, 9fin, Blockchain.com, flash, DoorFeed, Refine, Salesroom, Utility Warehouse and the rest), in their own colours — carry.
- Named quotations with faces and companies (Rob Crowe, Chuck Hardy, Karen Kim, Joe Lines, Steve High and others) — carry, fewer and larger.
- Compliance badges (SOC 2, SOC 3, HIPAA, ISO 27001, GDPR, FedRAMP, PCI DSS, NIS2, DORA) and award badges — carry.
- Graphics on the old page (lost-character check, live page only): first-screen Cerbie on a box with pills; "Show salaries" denied card; use-case icon tiles; "after login" flow diagram; audit-log table drawing; integration logo grids; product tiles (Hub, Synapse, PDP, PEP); award laurels; testimonial portraits; the comparison table. Each gets a named place or replacement in the plan at step 5.
- Voice: direct, a little dry, fond of its dog. "We don't even think about it anymore. It just works."

## True (fact — source)

- "more than 10 billion authorization decisions a month" — cerbos.dev/company, read 13 December 2026.
- "in production at thousands of companies" — same.
- "< 1 ms decision time"; "Sub-millisecond" — home page.
- GitHub stars 4.7k; 121 tags; Apache-2.0 — github.com/cerbos/cerbos, 13 December 2026. Latest release v0.58.0 — docs.
- Founded 2021; founders' names; London, fully remote — About.
- SDKs: Go, Java, JavaScript, .NET, PHP, Python, Ruby, Rust — README.
- APIs: CheckResources ("Can this principal access this resource?"), PlanResources — README.
- Conflict rule: if rules for one role disagree, the effect is `EFFECT_DENY` — docs, resource policies.
- Models: RBAC, ABAC, ReBAC, PBAC. Deployment: cloud, self-hosted, on-premise, air-gapped — home page.
- Alex Olivier co-chairs the OpenID AuthZEN working group — home page.
- Awards: API World 2025 (Best in Microservices Infrastructure), API World 2022 (Best in API Security), HackerNoon Startup of the Year 2024, Startups 100 2025, Intellyx Digital Innovator 2023 — About.
- "How 4G Capital saves $264k per year with scalable authorization" — site navigation.
- Quotations, word for word, with names and companies — home page (`before-text.txt`).
- The comparison with generic policy engines, five rows — home page.
- The example request "ai-agent / Show salaries / Database / ✕ View" is Cerbos's own illustration (specimen 06). On the page it is labelled Example: it cannot be run here (no binary or container may be run in this trial).
- Derived: 10,000,000,000 ÷ (30 × 86,400 s) = 3,858 decisions a second, on average, from the About figure.

## Art (the brand's own pictures, and where each appears)

Opening: Cerbie, black, at giant scale (logo file, cropped to the mascot).
Peak: Cerbie's tooth line at full width; the real playground screenshot (specimen 09).
Ending: Cerbie small, as a stamp beside the action; customer marks and badges nearby.

## Three lines

The one action (and how many exits the old first screen had): **Try Cerbos** (the free Hub and playground). The old first screen has 14 exits: ebook link, logo, GitHub, four menus, Try Cerbos twice, Book a call, Book a demo, three tabs. Book a demo stays as the ranked second.
The alternative / villain: authorization written into the application itself — role checks scattered through services as if-statements, rebuilt at every company. (Second alternative: a general-purpose policy engine with its own language.)
The problem — external: nobody can list what each user, service and agent may do without reading the code of every service.  internal (as copy): **"Someone asks what the agent is allowed to see, and nobody in the room can say."**  philosophical: who may do what should be written down where anyone can read it, not buried in code.

## Idea

Three candidates (truth → what the page does):

1. Behaviour — **Every request stops at the dog → each thing on the page arrives at Cerbie's teeth and passes or is turned back.**
2. Layout — Permission is actions against roles → the page is one permission table, filled in as you read.
3. Material — A policy is YAML anyone can read → every section is a rule of one policy, with the docs' numbered callouts.

Chosen, and why by the middle frame: **1.** Sketched 1 and 2 (`sketches/`). On the dullest block, the comparison with generic engines, candidate 2 simply shows the old table again; candidate 1 runs the tooth line down between the two columns so the left column "arrives" and the right "passes", with Cerbie sitting at the foot of the line. The idea is still doing something there. Candidate 2's first screen is also a headline beside a grid, a listed habit. Candidate 3 is the page-as-a-file habit and was not sketched; its numbered callouts are kept as a possible device.

Tests on paper for 1 — Phone: "Every request walks up to a guard dog; you see one stopped, then thousands a second pass, then yours let through." Swap: no rival is named for the dog at the gate, and the line is theirs. Ten questions: table (a gate line between columns), button (the way through), quotation (someone who passed, with what they were allowed to do), number (how many pass in a second), empty state (no rule matches: denied by default), picture (Cerbie), section break (the tooth line), footer (beyond the gate), phone (the gate turns horizontal, requests come down), last screen (your own check, allowed) — ten. Literal: the mascot is identity and is turned into a behaviour, things passing or stopping at a line, not an illustration of a guard.

Rules — shape: the tooth, an equilateral triangle, in a row.   behaviour: things arrive from the left or above and stop at a line of teeth; what is allowed continues past it.   limit: no node diagrams, no glow, no purple, no pill pairs.   signal: yellow means Cerbos is deciding here.   voice: short, dry, sure of the dog: "Nobody gets past the dog."

## Signature object

What it is: **the check at the teeth** — a request slip written principal / action / resource, held at Cerbie's row of teeth.
Opening state (first screen), at full ink: Cerbie at giant scale, cropped by the screen; one slip in his teeth, every line written out: `principal ai-agent`, `action view`, `resource salary_record`, `effect ?`. Headline: "Nobody gets past the dog."
Decisive state (peak), and how its scale or role changes: the dog becomes a line. The teeth run the full width; one second of Cerbos, 3,858 checks, is drawn as small marks arriving at the line, with the example slip among them now decided: `EFFECT_DENY`, matched policy named. From one slip to all of them; from a figure to the structure of the screen.
Answered state (ending), how it changes again, and where the action sits: one slip again, small, and it is the visitor's: `principal you`, `action try`, `resource cerbos`, `effect EFFECT_ALLOW`. The slip is the button's frame; Cerbie is a stamp beside it. Headline: "Unless the policy says so."
Sameness check: the nearest habit is "a panel ending in a large ALLOW or DENY". Here the verdict is not on the first screen at all (it ends in a question), the request is held by the mascot and not shown in a code panel, and the decision is staged at the peak among 3,858 others. A full-bleed colour first screen is used by one peer (Oso, in indigo, centred); ours is the brand's own yellow with the mascot as the figure. No other listed habit is used.

## Look

Do not use (from the category audit and the house looks): see `peers/peers.md`. In short: near-black or indigo first screens; a neutral geometric sans headline; "for the AI era"; text left with a code panel or node graph right; a glowing hub-and-spoke; purple and glows; pill pairs; a centred headline with two buttons; a painted scene; the dark developer-tool kit; the data-journalism kit; the habits in `core.md`.

Specimens (number — what is striking): see `specimens/specimens.md`. The ones the code rests on: 20 (the wordmark's heavy squared slab; the row of five teeth), 14 and 03 (flat black on flat yellow, nothing else), 21 (a full-width yellow bar; numbered callouts), 23 (the ruled matrix with a lowercase x), 06 (a request as a small written card, monospace effect), 04 (✓ and ✕ requests passing the mascot), 12 (Cerbie enormous and cropped), 26 (the name's origin), 07 (the plain audit table), 19 (customer marks in colour).

Design code (rule — specimen):

1. Two inks only for structure: #1B1C1E and #FFC11E, flat, with #FFF0C7 as the one tint. No gradients, no shadows — 03, 14.
2. The tooth is the unit: an equilateral triangle, used in rows — 20, 02.
3. Display lettering is very heavy, lowercase-led, squared — 20 (the wordmark).
4. A request is always written as principal / action / resource / effect, in monospace, on a small slip — 06, 21, 27.
5. Explanations hang off numbered callouts in filled circles — 21.
6. Tables are ruled in black hairlines, with a lowercase x for "allowed" — 23, 07.
7. Cerbie is flat, either ink, never outlined, and may be cropped by an edge — 12, 14.
8. Other people's marks keep their own colours — 19, 30.

Three territories (one sentence each):

- **A. The gate sign** (from the marks: 20, 14, 03, 12): the whole first screen is the yellow of the app icon, lettered in a heavy squared slab like the wordmark (Changa One), with Cerbie black and giant at the edge and a tooth-cut bottom edge. Board: `boards/a.png`.
- **B. The manual** (from the documents: 21, 23, 22, 31): the page is a page of the docs — white paper, the yellow header bar, the docs' Roboto set tall and tight, the check drawn as Fig. 1 with numbered callouts and black hairlines, yellow used only as a highlighter on the undecided line. Board: `boards/b.png`.
- **C. The frieze** (from the name and the illustrations: 26, 05, 04, 02): cream ground, a black band edged with teeth running the full width, a procession of written requests walking along it to a yellow Cerbie, with a carved serif (Young Serif) above. Board: `boards/c.png`.

Chosen, and which test decided: **A, the gate sign**, chosen by a blind chooser (`boards/choice.md`); the **thumbnail** and **squint** tests decided ("the only board that is one figure at a squint and unmistakably unlike all nine peers at 200 px"). Combined with two things from C, rendered and looked at in `sketches/study-s2.png` before accepting: the **queue of principals** arriving at the dog, and the **whole dog**, two eyes and a readable row of teeth, holding the slip. From B: the four plain callouts, moved to the second screen. Faults on A that the build fixes: the cropped dog (now whole); teeth colliding with the border (the dog stands clear of the edge); the "gets past" word space (word-spacing added); the frame line (removed); the monospace eyebrow (removed: the sentence is in the body face); the tilted monospace card (now a paper tag in the text face, under the teeth); the small button notch (now a full bitten edge); "★ 4.7k" (now "GitHub ★ 4.7k").

## Look block

Spacing     base 8 px. Three tiers:
            inside a group  --s-in: 16px
            between groups  --s-between: 48px
            between sections --s-section: 112px (96px on the phone; 144px until r1, tightened to bring the page nearer eight screens)
Type        display face — Changa One: headlines, the button, effect words. Specimen 20 (the wordmark's heavy squared slab).
            text face — Changa (400, 500, 700): everything read.
            third face — JetBrains Mono: real policy text and code only. Never headings or eyebrows.
            body size: 18px       display size: 164px       ratio 9:1
            sizes used, on one ratio (about 1.6): 14, 18, 28, 44, 72, 164
Grid        12 columns, gutter 24px, max width 1312px (64px margins at 1440).
            the three vertical lines the page hangs on: column 1 (64px), column 7 (the gate line in tables and diagrams), column 12's right edge.
Enclosure   the one method: one rule style, a 2px ink rule at the head of a table or group. Cards: none. The paper tag (the slip) is the one enclosed object and it is the signature object.
Colour      ground (paper) oklch(0.985 0.012 92); ink oklch(0.225 0.004 265) = #1B1C1E; tint 1 oklch(0.955 0.06 92) = #FFF0C7; tint 2 (muted ink for secondary text) oklch(0.42 0.01 90).
            the one saturated colour: yellow oklch(0.85 0.17 85) = #FFC11E. As a field: the first screen and the ending only. Elsewhere only as "Cerbos is deciding here": the highlighted line, the decided slip, the gate marker. Customers' marks keep their own colours.
Radius      0 everywhere; the brand's own files keep theirs.        Shadow: none.
Pictures    one style line: flat ink on flat ground, no outline, no gradient, no shadow; drawn in code from the tooth and the slip, or the real file.
            one treatment: real screenshots and portraits sit square-cornered on the ground with a 2px ink rule above and a caption in the text face below; portraits stay in their own greyscale.

## Ornament block

Generator (and its specimen): **the tooth** — the equilateral triangle from Cerbie's row of five teeth (specimen 20, 02).
Devices (device — specimen — structural job — where it appears):
1. The tooth row — 20 — the boundary: the bottom edge of the first screen, the gate line down the diagram and the comparison, the full-width line at the peak, the top edge of the ending.
2. The numbered callout, a filled ink circle — 21 (docs callouts) — numbering the notes on the policy only. (r2: section numbers moved to device 5.)
5. The check stub — the slip's own record format with the button's bitten edge (06, 20) — section numbering: each visitor question opens with an ink stub reading "check 1" … "check 7", replacing the circled numerals the look review called a stepper widget.
3. The paper tag (the slip) — 06 — the frame for a check: the example on the first screen, the decided check at the peak, a row of the log, and the frame of the one action at the ending.
4. The single tooth as marker, pointing right — 20 — list bullets, the queue's arrows, the bitten edge of the button, the focus ring's corner.
Ornament ink(s): ink and yellow.        Stroke weight, one: 2px.
The motif at three sizes — giant: Cerbie's own teeth on the first screen, and the peak's line at 64px teeth.      medium: the 34px tooth edge and gate line.      small: the 10px marker and the button's bite.
Rich sections: 1, 5, 8.        Quiet sections: 2, 3, 6, 7. Section 4 is medium.
Hand-overs (boundary — method):
1→2 shaped edge: yellow teeth bite down into the paper, with the customers' marks directly under them ("already past him").
2→3 folio: the last scrap points down, "written down once ↓".
3→4 crossing element: the playground capture's caption line runs on as the diagram's top rule.
4→5 one line: the gate line of the diagram runs down into the peak and turns into the full-width tooth line.
5→6 crossing element: the decided slip hangs over the boundary and is the first row of the log.
6→7 folio: "check 7 of 8" in callout form.
7→8 shaped edge: paper teeth bite into the yellow of the ending.

## Wow

The wow screen (first screen or peak): **the first screen.** The peak is strong, not loud.
Technique, and the specimen behind it: **colour as an event** (the app icon's flat yellow as the whole ground, specimen 14) with **type as the picture** crossed by the mascot (specimen 12, Cerbie enormous at the edge). Two techniques, no third.
First-screen studies (three, one line each) and the one kept: (1) the dog dominant at 1,000 px with a small headline — the dog reads, the line does not, and the tag hides the teeth; (2) the headline dominant in three lines with the whole dog standing right and the queue walking to him — one figure at a squint, the dog a clear second; (3) the headline full-bleed in two lines with the dog standing over the word "dog" — loudest, but a word is hidden. **Kept: 2**, with the queue lifted to the height of the mouth so it leads into the teeth, and the tag moved under the teeth.
Opening state at full ink — what is drawn: the whole mascot in ink; four ink tags (customer, auditor, service, mcp-client) each with its action and resource; the fifth, the paper tag under the teeth, written out: principal ai-agent, action view, resource salary_record, effect ?.
How the object changes at the peak and at the ending: peak — from one tag to 3,858 small marks arriving at a full-width tooth line, the example tag among them now decided; the dog is the line. Ending — one tag again, large, the visitor's own, allowed; it frames the button, and the dog is a small stamp beside it.
Motion (purpose, resting still): one load on the first screen, 0.9 s: the queue's tags step in from the left one after another, so the visitor reads them as arriving. Resting still: all five in place. Off under prefers-reduced-motion; nothing depends on it. No scroll-tied motion. No hover effect beyond link states.

## Plan

Six sentences:
1. Once, every app decided who may do what somewhere in its own code.
2. Every day, someone asks what the agent is allowed to see, and nobody in the room can say.
3. Until you write it down once, in a policy anyone can read, and put one dog at the gate.
4. Because of that, every user, service and agent stops at the same teeth, wherever you run.
5. Until finally thousands of checks a second pass in under a millisecond, and each one is remembered.
6. Ever since, a permission change is a policy update, and the answer to "who can?" is a file. Your turn.

Objections and published counters:

| Objection | Counter Cerbos already publishes | Rung | Section |
|---|---|---|---|
| "How hard is this?" (effort) | policies are YAML "readable by security teams"; one call from eight SDKs; the playground ("Write a policy. Watch it decide.") | 5, labelled Example (cannot be run here) | 3 |
| "Will it fit what we run, and our agents?" (fit) | users, services, workloads, AI agents, MCP; IdPs and gateways it plugs into (real marks); cloud, self-hosted, on-premise, air-gapped; RBAC, ABAC, ReBAC, PBAC | 3 | 4 |
| "Will it slow every request down?" (trust) | "< 1 ms decision time"; "more than 10 billion authorization decisions a month"; Steve High's sentence | 1, 2, 4 (3,858 a second is derived) | 5 |
| "Can I prove it to an auditor?" (trust) | every decision logged with policy and version; Rob Crowe's sentence; nine compliance marks | 2, 3 | 6 |
| "Why not build it, or use a general policy engine?" (alternative) | the site's own five-row comparison; Chuck Hardy's sentence on the cost of doing it in-house | 2, 6 | 7 |

Beat table:

| # | Section | Sentence | Objection | The idea here | Figure | Picture (claim / job / kind / says) | Devices | Ground, density | Emptiness | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nobody gets past the dog | 1 | — | the check arrives: opening state | the headline, crossed by the dog | every request stops here / set identity, show the thing / the real mascot with drawn tags / who is in the queue and that the last is undecided | tooth row; tag (rich) | yellow, open | the band of yellow between headline and dog | the dog face on, the queue from the side | 1 | shaped edge, marks under it |
| 2 | Nobody in the room can say | 2 | names the problem | the check with no gate: the same question answered in scraps | the internal line as heading | permission lives in scraps of code / show change (the before) / typographic illustration: five code scraps, one with no answer for the agent / that there is nowhere to look | callout number; tooth marker (quiet) | paper, open | left of the scraps, under the heading | from above, scattered | 0.9 | folio |
| 3 | Write it down once | 3 | effort | the tag's four lines become a policy's four notes | the policy file, widened, its notes set as margin notes beside the lines they explain | one file anyone can read / prove, show the thing / the policy as the one figure; beside it the call (`// false`) and a drawn answer in the page's own paper-and-yellow hand for the same salary_record request (hr_manager view ALLOW, ai-agent view DENY, ai-agent edit DENY by default), labelled Example, not run and not imitating any interface; both columns end on one line / which line decides | callout numbers; yellow highlight (quiet) | paper, dense | none: the dense screen | close up, one item | 1 | crossing caption |
| 4 | What happens after login | 4 | fit | the gate from the side, and the four parts are its parts | one gate: the dog tile labelled "Cerbos PDP decides" (lead), Cerbos Hub as a policy sheet feeding it from above, Cerbos Synapse as a feed from below, "PEP SDK asks" and "PEP enforces" on the arrows; ai-agent at the teeth, sally let through | everything stops at one line / explain a mechanism / one diagram with labels inside, identity marks on the asking side, enforcement marks on the reaching side; no separate product row / what Cerbos is between, and what it is made of | tooth row (vertical); tooth marker (medium) | paper, medium | right of the heading | plan, from the side | 1 | shaped edge: paper teeth bite into the tint |
| 5 | This is one second | 5 | trust: speed | decisive state: the dog is a line, the tag is 3,858 | the field of marks meeting the line | 3,858 checks in a second / show scale / unit chart drawn to count; the decided tag enlarged; one portrait / how many, and that one was stopped | tooth row (giant); tag (rich) | tint, full | none: the full screen | from far, all of them | 1.2 | crossing tag |
| 6 | And he remembers | 5 | trust: audit | logged state: the tag is a row | the log | every decision is kept / prove / ruled table of the log; the nine certifications typeset as one line of ink stamps (names only, no redrawn badge art); one portrait / what is written down for each | check stub; tag as the first row (quiet) | paper, dense | right margin beside the quote | as a list | 1 | folio |
| 7 | Why not build it ourselves (check 6), then who else has to say yes (check 7) | 6 | alternative | five answers in five services become one file | the drawing: the frame-2 scraps collapsing into one policy file | purpose-built beats adapted / show change / heading and Chuck Hardy's quotation left, the drawing right (Example); the comparison ruled plainly; then the links with Security as the lead column, and the awards as one typeset line / why not build it, and who else signs off | check stub (quiet) | paper, medium | under the table | side by side | 1.3 | shaped edge |
| 8 | Unless the policy says so | 6 | — | answered: the visitor's own tag, allowed, holding the action | the tag with the button | your turn / set identity / the tag at large size, Cerbie as a stamp / that you are let through | tag; tooth row (rich) | yellow, open | left of the tag, under the headline | one item, close | 0.8 | — |

Below the ending: only the footer row and the disclaimer (r1: the link block moved above the close, under callout 7).

Counts — sections: 8.   without a graphic: 0.   commonest graphic form and its share: table, 2 of 8 (25%).
Neighbours: views all differ; no two neighbours match on ground, density and height. One hard change of ground family (paper to tint at 5); no dark ground anywhere.

Lost-character check (old graphic — kept where / replaced by):
- First-screen Cerbie on a box with ✓/✕ pills — replaced by Cerbie whole and far larger, with the queue of tags (section 1).
- "Show salaries" denied card — kept as the example check itself (sections 1, 5, 6).
- Customer marks strip — kept, static and in colour, under the first screen.
- Use-case icon tiles (8) — replaced by the right-hand side of the gate diagram and a text list below the ending. The stock-style icons are dropped; the diagram with real marks replaces them.
- "After login" flow diagram — kept as the gate diagram, redrawn with the tooth line (section 4).
- Audit-log drawing — kept as the ruled log (section 6).
- Integration logo grids — kept as real marks inside the diagram (section 4).
- Product tiles (Hub, Synapse, PDP, PEP) — kept as four labels on the gate line (section 4).
- Compliance badges — kept as the nine real certification names, typeset as ink stamps (r2; the badge files are no longer shown, nothing redrawn). Award laurels — kept as one typeset line naming the five real awards, under check 7 (r2).
- Testimonial portraits — three kept, larger (sections 5, 6, 7); the carousel of twelve is replaced by a link to the success stories.
- Comparison table — kept with the gate line (section 7).
- Team cards (identity, security, product, developers) and the Security / Engineering / IAM tabs — compressed into links below the ending.

First and last frames, as a pair: "Nobody gets past the dog." over a queue ending in a tag marked "?", with Try Cerbos beside it — and "Unless the policy says so." over one tag, yours, marked EFFECT_ALLOW, with Try Cerbos inside it. Same tag, same yellow; the dog shrinks from the figure to a stamp and the tag grows from a detail to the figure.

Reference blocks — carried: the comparison (7), the integrations (4), the platform parts (4). compressed: team and use-case links, awards, AuthZEN (callout 7, above the ending). moved: the remaining nine quotations (a link to success stories), the full footer link index (footer).

## Pre-build check (twelve lines)

1. Every request walks up to one guard dog and is let through or stopped, and the page does the same with everything on it.
2. A request tag at the dog's teeth: undecided in his mouth at full size of the dog; then 3,858 tags against a full-width line of teeth with one decided; then one large tag, the visitor's, allowed, with the dog a stamp.
3. Try Cerbos; inside the tag on the last screen, right of the headline.
4. "Someone asks what the agent is allowed to see, and nobody in the room can say."
5. 2: names the problem — the check answered in scraps with no gate. 3: effort — the tag's lines as one policy. 4: fit — the gate from the side with real marks either side. 5: speed — a second of checks at the teeth. 6: audit — the tag as a row of the log. 7: alternative — the gate between the columns.
6. "Nobody gets past the dog." with a tag marked "?" / "Unless the policy says so." with a tag marked EFFECT_ALLOW.
7. The app icon at page size, lettered in the wordmark's own heavy squared slab; Changa One, from specimen 20.
8. Avoids dark grounds, neutral geometric sans, "for the AI era", code panel right, hub-and-spoke, purple, pill pairs, centred hero, bare numbered steps, statistic bands. Uses a full-bleed colour first screen (the brand's own icon colour, specimen 14) and a small tag of request fields (the product's own grammar, specimen 06).
9. The first screen; colour as an event with type crossed by the mascot; at full ink: the dog, four ink tags, the written-out paper tag.
10. 1 mascot and tags; 2 code scraps; 3 policy exhibit and real playground capture; 4 gate diagram with real marks; 5 unit chart of 3,858; 6 log table, badges, portrait; 7 comparison with gate line, portrait; 8 the large tag. None bare.
11. The tooth; devices: tooth row, numbered callout, paper tag, single-tooth marker; hand-overs as listed, four kinds.
12. Permit's page built this way would have its Akita in a painted scene and no gate; only Cerbos has "the one dog nobody gets past", a mascot whose teeth can be the page's rule, and a request grammar of principal, action, resource to hang on them.

## Revision r1 (structure review)

Review: `critique/1-structure/review.md` (word: composed). Taken in order; plan changed above first.

1. Frames 4-5 rebuilt as one picture: a lane across the gate (ai-agent's slip "at the teeth now", Cerbie, sally's slip "let through a moment ago"), the two columns under it with identity marks on the asking side and enforcement marks on the reaching side, each on one row, and the tooth spine ending where the columns end. PDP / SDKs / Hub / Synapse taken out of the spine and set as one row of four equals with one left edge; the models line folded into the intro, the integrations link into the enforcement label. The intro fills the right half beside the headline.
2. Playground: no new capture could be made (no binary or container may be run, and the hosted playground's example cannot be changed to ours without running it), so the real capture is cropped to its Actions / Result rows, unclipped, set under the `isAllowed` call, captioned honestly as "cropped to its answer for an expense". The YAML is the one figure of frame 3. No capture was faked.
3. The page ends on the ALLOW slip: the team / use / award links moved above the close under a new callout 7, "Who else has to say yes?"; Chuck Hardy's quotation given a home beside the heading under callout 6, now "Why not build it ourselves?" (his sentence is about the cost of building in-house). Numbering starts at 1. The tooth spine is gone from the comparison; a plain 2px rule closes it.

Faults fixed: phone bar shows its link; phone chips keep their actions and one arrow points down to the dog; playground no longer clipped; no spine tooth in the tinted band and the DENY card stays inside it; awards at a readable size; the hero's last arrow now touches the dog. Kept: the slip's journey, unchanged (?, the yellow mark, "This one did not get past.", the log row, you / try / cerbos / EFFECT_ALLOW).

Length: 9.8 screens (r0) to 9.0 (r1) by merging (section rhythm 144 to 112, the heading and quote of section 6 side by side, the parts row and its line merged, the link block folded into one three-column row). Nothing kept was cut. Still above eight: the peak and the comparison are not shortened further without cutting.

## Revision r2 (look review)

Pairwise r1 vs r0: r1 won in both orders (new). Look review: `critique/2-look/review.md`. Taken in order, plan above changed first.

1. Frame 3 has one figure: the YAML, widened, with its four notes as margin notes beside the lines. The dark playground screenshot (another hand, and about an expense) is replaced by a drawn answer in the page's paper-and-yellow hand for the same salary_record policy: hr_manager view ALLOW, ai-agent view DENY (highlighted), ai-agent edit DENY because no rule matches (the docs' default deny). Labelled Example: it was not run, and it imitates no interface. The playground keeps its line and link. The two columns end on one line.
2. The four-part row is folded into the gate: the dog tile is labelled "Cerbos PDP decides" as the lead, Cerbos Hub is a policy sheet feeding it from above, Cerbos Synapse a feed from below, and the arrows carry "PEP SDK asks" / "PEP enforces". The cream now ends on a paper tooth edge into the tinted peak, not a flat cut.
3. The tail is redrawn: the nine compliance badges become one line of ink stamps naming the real certifications (no badge art redrawn); the laurels become one typeset line naming the five real awards; check 6 gets its own picture (the frame-2 scraps collapsing into one file, Example) beside the quotation; the three-column row leads with Security, set larger.

Also: section numbers become "check N" stubs in the slip's own format (the circled numerals were called garnish); the stray "Written down once ▼" folio is removed (the hand-over from check 1 to check 2 is now by distance); the phone hero puts the chips beside the dog again (a pairwise judge preferred r0's phone hero), keeping their actions and arrows. Protected: the teeth-and-ticket system, unchanged.

Declined: replacing the comparison table with the picture. The table is a kept reference block from the old page; the picture is added beside the quotation instead.

## Revision r3 (finish review)

Pairwise r2 vs r1: r2 won in both orders (new). Finish review: `critique/3-finish/review.md`, 32 faults. All fixed except where noted:
- Frame 1: example card lifted off the teeth; the desktop header gets a solid Try Cerbos button; on the phone the header shows only the menu (Try Cerbos added to it), so the first screen no longer shows the action twice.
- Frame 2: caption moved below the dark card; logo strip spans the full measure, VW roundel brought to the others' optical height, Utility Warehouse enlarged. Logos keep their own colours (honesty.md: no recolouring a mark the brand does not publish in mono; on Cerbos's page they appear in colour). Code ligatures off. Right-column line unified at column 8 for every intro, the answer column and the badges.
- Frame 3: both code blocks at 16 px; labels at 14 px, muted ink darkened to oklch(0.38); highlight bleed is 8 px on both sides in both tables.
- Frame 4: arrow labels 14 px; the five unnamed square marks named in type (Entra ID, Cognito, Kubernetes, Trino, MCP; file names and alts from Cerbos's site); the spine ends with the columns; the half-hidden tooth between Hub and the dog removed.
- Frame 5: the last row labelled "3,858th: ai-agent, view, salary_record"; word spacing opened on "This one did not get past."; the quote's hyphen set as an en dash.
- Frame 7: one quote size; "in-house" unbroken; the check-6 picture aligned with its head; section stubs lose the notched edge (that edge is the button's only).
- Frame 8: one style for the table heads; Security pulled out as its own lead line; "What it guards" widened so no item orphans; awards one per line.
- Frame 9: stamp and card inside the 1376 margin.
- Phone: card clear of the teeth; chips one width so arrows align; full phone capture saved as `rounds/r3/cap-mobile-full.png`.
Not changed: the logos are not set mono (honesty limit above).

## Status

final
