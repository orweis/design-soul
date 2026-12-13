# Brief: Okta (okta.com home page)

Kind of page: story. One part is a list (the three product lines and the reference links), carried inside the story as rows of the directory.

## Material (ten facts)

1. Okta's mark is the "aura": a ring of radial spokes around an empty centre. The same mark stands beside an owner's name inside the product (specimens 01, 10).
2. Okta co-authored "The blueprint for the secure agentic enterprise" with the Blueprint Alliance. It is organised under four questions: Where are my agents? What can they do? What are they doing? How do I respond? (blueprint-alliance page; specimen 06).
3. Okta for AI Agents puts agents in "one directory", with "a verified identity, an accountable owner". Okta's own pictures show that directory as a table with three columns: NAME, STATUS, OWNER (specimen 10).
4. The kill switch "instantly revokes tokens, kills sessions, or quarantines rogue agents". Okta's own picture shows one agent set to INACTIVE with the notice "AI agent deactivated successfully" (specimen 12).
5. The System Log has event types for this: `workload_principal.ai_agent.register`, `.activate`, `.deactivate`; Agent Gateway logs a DENY whose reason reads "AI agent is deactivated" (developer.okta.com, Event Types).
6. The Okta Integration Network lists 8,464 integrations, 17 of them AI agent providers (okta.com/integrations, 13 December 2026).
7. Quoted on Okta's Blueprint page: Gartner predicts that by 2028 an average global Fortune 500 enterprise will have over 150,000 agents in use, up from fewer than 15 in 2025; only 13% of organisations think they have the right AI agent governance in place.
8. Cross App Access "moves authorization from individual apps to your identity provider"; 25+ early adopters including Anthropic, Zoom and Slack. Agent SSO is included in the core SSO plan.
9. Founded 2009 by Todd McKinnon and Frederic Kerrest; "nearly 20k customers"; two-thirds of the Fortune 100; over a 90-day period 1 billion+ attacks denied and >255M malicious access attempts blocked; 99.99% 12-month availability; 10B+ logins.
10. Customers named on the home page: McLaren Racing (100% growth in partner users being onboarded), PGA of America, Hitachi, Booking.com, Mars, FedEx. Analysts: a Leader in the 2026 Gartner Magic Quadrant for CIAM; a Forrester study finding Okta Identity Governance "can result in 211% ROI".

Native object: **the directory row.** One identity on one line: its name, its status, its owner.
Its states: not in the directory (unmanaged, no owner) → registered (ACTIVE, with an owner) → deactivated (INACTIVE, access denied) → and back, "restore them safely".
The sentence only they say: "Where are my agents? What can they do? What are they doing? How do I respond?" Also theirs: "Bring agents out of the shadows" and "You can't secure what you can't see."

## Keep (amplify or carry; first-screen controls ticked off when built)

Marks and voice
- The Okta logo, real SVG: carry in the header and the footer; **amplify** the aura where the look allows (as the owner's mark in the row, as in specimen 10).
- The headline "Bring agents out of the shadows": **amplify**. It is the page's spine.
- The four questions: **amplify**, from a sub-page to the page's structure.
- Okta blue (about #0131ff in the art, #3f59e4 in the interface) and the blue-to-orange horizon: carry; amplify in one place.
- SeasonMix for display and Aeonik for text: identity. The font files are licensed and not on a public host, so a nearest free stand-in is used and the substitution is reported.
- The voice: short, declarative, "&" in headings, questions asked as the buyer would ask them. Carry.

Every control on the old first screen (20 exits)
- [x] announcement bar: "Masterclass: Govern all identities at scale. Watch now →"
- [x] phone +1 (800) 588-1656
- [x] Search
- [x] region (United States (EN))
- [x] Login
- [x] logo, home
- [x] Products · Solutions · Learning & Support · Developers · Partners · Company
- [x] Free trial
- [x] Contact us (solid blue) — built as "Talk to us", white on the blue stage, same destination
- [x] Dive deeper (→ /solutions/secure-ai/)
- [x] Contact sales — merged into "Talk to us" (hero, ending); "Contact Sales" stays in the footer
- [x] the three hero tabs: Okta secures AI · Product innovation · Oktane 2026 (carry as three links, not a carousel; the pause control retires with the carousel)

Proof
- Customer marks as real files: McLaren, PGA of America, Hitachi, Booking.com, Mars, FedEx. Carry, in their own colours.
- McLaren story with its photograph and "100% growth in number of partner users being onboarded". Carry.
- Gartner and Forrester marks and their two claims. Carry.
- Blueprint Alliance lockup, real file. Amplify.

Graphics on the old page (the lost-character check, live page only)
- The painted office scene with neon stars (hero): retire as a full-bleed ground; **replaced by** the directory as the first screen's figure and by Okta's own product art (specimens 10, 12) at readable size. The blue-to-orange horizon it sits on is carried.
- The Blueprint Alliance panel with grid and four-point stars: amplify (the four questions become the page's sections).
- The three glass product tiles on the blue field: replaced by three rows of the directory, one per product line, each keeping its link.
- McLaren photograph: carry, at no smaller size.
- Three article thumbnails (Blueprint lockup, identity-provider diagram, padlock): carry two of the three as real files; the padlock is a category cliché and is replaced by the article's title set in type.
- The lilac closing band with three tiles: replaced by the ending (the row answered, with the action).
- "Some images on this page were generated using the AI tool Midjourney": carried only if a Midjourney picture of Okta's is used.

## True (fact — source)

- Headline, sub-line, section headings and link names as captured — okta.com home page, `before/before-text.txt`.
- The four questions and their one-line answers — okta.com/blueprint-alliance and /products/govern-ai-agent-identity/.
- "Give every AI agent an identity"; "Detect unmanaged agents from browsers to endpoints. Bring them into one directory … to assign human owners and govern access." — /products/govern-ai-agent-identity/.
- "Put identity, policy, and audit controls in the path of every tool call." — same page.
- "Enforce a kill switch to rapidly revoke access, with a full audit trail for compliance." — same page. "Stop risky agents quickly, then restore them safely when the threat is resolved." — /blueprint-alliance/.
- Kill switch definition: "instantly revokes tokens, kills sessions, or quarantines rogue agents upon threat detection" — /blueprint-alliance/ FAQ.
- Event types `workload_principal.ai_agent.register`, `.activate`, `.deactivate`, `.credential.create`; Agent Gateway denial with outcome DENY and reason "AI agent is deactivated" — developer.okta.com/docs/reference/api/event-types/.
- Gartner prediction (150,000 by 2028, fewer than 15 in 2025, 13%) — quoted on /blueprint-alliance/; attributed to Gartner on the page.
- 8,464 integrations; AI Agent Providers (17) — okta.com/integrations, 13 December 2026 (changes; carries its date).
- "25+ early adopters including Anthropic, Zoom, and Slack" — /products/govern-ai-agent-identity/ and /solutions/cross-app-access/.
- "Agent SSO in your core SSO plan" — /products/single-sign-on-workforce-identity/.
- 1 billion+ attacks denied over a 90-day period; >255M malicious or risky access attempts blocked over a 90-day period; 99.99% uptime; 10B+ logins; "over 20,000 customers"; "16+ years" — /secure-identity-commitment/ (the page's own asterisked figures).
- "12-Month Availability: 99.99%" — trust.okta.com, 13 December 2026.
- "Two-thirds of the Fortune 100" — /company/ and /customers/.
- McLaren: "100% growth in number of partner users being onboarded"; goal of doubling active partner users from 500 to 1,000; quotation by Dan Keyworth, Director, Business Technology, McLaren — /customers/mclaren/.
- Quotation: "Adherence to standards-based management is critical for securing our agentic enterprise, right down to user lifecycle and access controls. Okta adds a critical identity layer for AI agents to help us innovate with speed and confidence." Bryan Meister, Sr. Principal Architect, Yahoo — /products/govern-ai-agent-identity/.
- Quotation: "Okta gives us the visibility to let our teams innovate at speed, seamlessly integrating security as they build." Tunde Oni-Daniel, Deputy CTO, OneMain Financial — /solutions/secure-ai/.
- Gartner: "a Leader in the 2026 Magic Quadrant for Customer Identity and Access Management"; Forrester: "Okta Identity Governance can result in 211% ROI" — home page.
- FastPass: "~91% of all daily authentications use FastPass", an estimate from Okta's internal implementation — /products/fastpass/ (footnoted there; kept with its footnote or not used).
- Free trial is 30 days — home page.
- Founded 2009; offices in 15 countries; San Francisco headquarters — /company/.
- Agent names in Okta's own illustrations (Travel Concierge, AgentForce, Zoom AI Companion, Aurora Auditor, IT-Admins) — specimens 10 and 12. Used only in rows marked "Example".
- Scopes `read:jira-work`, `write:jira-work`, `manage:jira-configuration` under "Only include", and "Connected resources" Jira, Google, GitHub — Okta's own scopes illustration on /products/govern-ai-agent-identity/ (it shows them beside other agents). Round 1 sets them in Aurora Auditor's opened row, labelled "Example".
- "Actions › Deactivate", "Managed status INACTIVE", "Name / agentName", "AI agent deactivated successfully" — Okta's own deactivation illustration (specimen 12). Redrawn flat in round 1, labelled "Example". "Activate" in the restored state follows the documented `.activate` event type.
- Derived (round 1): one dot = 100 agents, so 150,000 / 100 = 1,500 dots; 15 / 100 = 0.15 of a dot, "less than a sixth of one dot" (0.15 < 0.167).

Not verified: whether "nearly 20k" and "over 20,000" customers are the same count (both are Okta's; the page uses "over 20,000" from the commitment page). The dot chart's two figures (1,500 dots; 0.15 of a dot) are derived, arithmetic above.

## Art (the brand's own pictures, and where each appears)

Okta's drawing hand: white tiles with soft shadows on electric blue or warm stone; one-weight ruled connectors with rounded corners; rows that blur as they recede; daylight street photography of people in motion.

Opening: the directory itself (drawn in type, labelled Example), with Okta's "Add AI agent" plate (specimen 14) or its people photography as the one small picture.
Peak: Okta's own "Aurora Auditor … deactivated successfully" screen (specimen 12), redrawn flat in round 1 as the agent's record with its Actions line, beside the row in its decisive state; the aura as owner's mark on the black band.
Ending: the Blueprint Alliance lockup (real file) beside the action; the aura as the owner's mark in the answered row.

## Three lines

The one action (and how many exits the old first screen had): **Talk to us** (contact sales). The old first screen had 20 exits and two filled buttons of equal weight. "Start a free trial", "Get the blueprint" and Login stay reachable, ranked below.
The alternative / villain: doing nothing. Agents get adopted team by team with shared credentials, static API keys and one-click consent, and security finds out later. The villain is **the agent nobody listed**, Okta's own "shadow AI".
The problem — external: agents connect to apps and data outside any directory. Internal (as copy): **"You can't answer for an agent you can't name."** Philosophical: nothing should act for your business without an owner who answers for it.

## Idea

Three candidates (truth → what the page does):
- A, material: "Okta asks four questions of every agent → the page asks them of one unnamed agent until it has a name, an owner and an off switch."
- B, one drawing: "Gartner counts 15 agents now and 150,000 by 2028 → the page draws all 150,000 to scale and lights them as they are found."
- C, layout: "Every action lands in the System Log → the page is one agent's log, from first unknown call to DENY." (Not sketched: it is the "page as a log in monospace" habit.)

Chosen, and why by the middle frame: **A.** Sketches in `sketches/` (`a1`–`a3`, `b1`–`b3`, `contact-sheet.png`). A's middle frame turns the dullest block, the three product lines, into rows of the same directory, with the agent's row among them. B's middle frame could only lay the field under three plain columns. B's drawing is kept as the graphic for "Where are my agents?".

Tests: phone — "the page follows one agent with no name through Okta's four questions until it is a row in the directory with an owner and a switch". Swap — the four questions, the NAME · STATUS · OWNER table and the event names are Okta's; a rival's page could not carry them. Ten questions — table: the directory; button: "Register AI agent" in Okta's own wording for the secondary, "Talk to us" as the one action; quotation: an owner speaking, set in the OWNER column; number: a count of rows; empty state: the unmanaged row; picture: Okta's art of the same table; section break: the next question; footer: the directory's last rows (reference links); phone: one row per screen-width, columns stacked; last screen: the row answered. Ten of ten. Literal — no shield, no padlock, no shadow drawn; "out of the shadows" is a row gaining its name.

Rules — shape: the row (three cells: name, status, owner). Behaviour: things get named and gain an owner; blanks are filled in, never left. Limit: no cards floating free of a row, no icons that stand for "security". Signal: one warm orange, meaning unmanaged; Okta blue means the action and links. Voice: the four questions, asked plainly, answered in one line. "Where are my agents? One of them is here."

## Signature object

What it is: one row of Okta's AI agents directory: NAME · STATUS · OWNER.
Opening state (first screen), at full ink: the directory with every row written out, and one row that reads "No name yet · UNMANAGED · No owner". That row is the heaviest thing on the screen.
Decisive state (peak), and how its scale or role changes: the row alone at the width of the screen, switched to INACTIVE, with Okta's own "deactivated successfully" art and the real event type beside it. From one line in a table to the whole screen; from a record to a control.
Answered state (ending), how it changes again, and where the action sits: the row at stamp size, now with a name, ACTIVE and an owner, sitting inside the closing block directly beside "Talk to us". From the figure to a receipt.
Sameness check: considered — text left with a dark panel right ending in a verdict (avoided: the verdict is at the peak, staged with Okta's own art and event name, not a DENY panel on the first screen); a headline beside a table shown empty or pending (avoided: the table is full and the odd row is the darkest thing); the page as a log in monospace (dropped with candidate C); bare 01/02/03 steps (the four questions replace numbers); a dark band of statistics (the 90-day figures go into rows). Kept on purpose: a table on the first screen, because it is Okta's own picture of its product (specimen 10).

## Look

Do not use (from the category audit and the house looks): the full list with reasons is in `peers/peers.md`. In short: navy-to-blue glow gradient as a default; centred headline with two pill buttons; a sans headline with one accent-coloured line; a floating dashboard or device frame as the hero picture; "every identity, human and AI" as the headline; a grey customer strip under the hero; a row of statistics under the buttons; an analyst chart as hero; glowing flow diagrams; the dark developer-tool kit; the data-journalism kit; and the first-screen and whole-page habits from `core.md`.

Specimens (number — what is striking): 28 in `specimens/specimens.md`. The ones the code rests on:
- 01 — the aura: radial spokes round an empty centre.
- 03 — SeasonMix, a light flared semi-serif, with Aeonik for text.
- 06 — the Blueprint sheet: four questions as four column heads of unequal width, one-weight cyan outlines, caps labels.
- 10 — the directory: NAME · STATUS · OWNER, a tracked-caps status chip, blurred lower rows, black action tags.
- 12 — one agent set INACTIVE; field names in monospace under their labels.
- 13, 14 — warm stone ground, white tiles, a thin orbit line.
- 26 — dotted lower-case event types.
- 20 — daylight street photography.

Design code (rule — specimen):
1. Display type is a light flared semi-serif, set large and tight, never bold and never italic; text is a plain neo-grotesk — 03.
2. The page's unit is the row with three cells, heads in bold tracked caps on a band — 10.
3. Status is a small rectangular chip in tracked caps: green ACTIVE, red INACTIVE, and one more colour for unmanaged — 10, 12.
4. The four questions are the section heads, set as the sheet sets them: four boxes in a line, the current one filled — 06.
5. Machine names are set as Okta's log sets them, lower-case, dotted, in monospace, directly under the human label — 12, 26.
6. Tiles are white with a soft long shadow on a flat ground; connectors are one-weight lines with rounded corners; nothing glows — 13, 14, 18.
7. What has not been attended to yet is shown out of focus, as Okta's own art shows it — 10.
8. The owner is marked with the aura, small, as in the product — 01, 10.

Three territories (one sentence each):
- **A. The directory, on stone** (from the interface and the stone plates: 10, 13, 14, 03): warm stone ground, the directory as one wide white tile, the flared serif very large in carbon, Okta blue for the action only, orange for the unmanaged row. Board: `boards/a.png`.
- **B. The blueprint sheet** (from the document: 05, 06, 07): navy drawing sheet with a ruled grid and nodes, the four questions as the sheet's column heads, heavy grotesk as in the Alliance lockup, cyan line work, the unmanaged agent as the one orange plate with a leader line. Board: `boards/b.png`.
- **C. The Oktane stage** (from the mark, the colour and the people: 01, 02, 18, 20): the screen drenched in Okta's electric blue with the orange horizon, the real aura at giant scale cropped by the edge, a light grotesk at poster size, the directory as a white tile, a daylight street photograph. Board: `boards/c.png`.

Chosen, and which test decided: **C, the Oktane stage, combined with two borrowings.** A blind chooser ranked C, A, B (`boards/choice.md`). Logo swap decided: the rays of Okta's own mark at page scale on Okta's blue could not sit behind a rival's name. Taken from the chooser's notes: A's unmanaged row at full width, overhanging the table, as the figure's partner; A's sharper standfirst; B's orange for the unmanaged state and "found on an endpoint". Dropped from C: the street photograph, the corner gradient, monospace for labels (kept only for machine names), light rays behind the headline (now darker than the ground). The combination was rendered and looked at as first-screen study S2 (`sketches/s2.png`) before it was accepted.

## Look block

Spacing     base 8 px. Three tiers:
            inside a group  --s-in: 16px
            between groups  --s-between: 40px
            between sections --s-section: 128px (64px on the phone)
Type        display face — Onest 400, tight, for the headline, section heads and the name in a row. Stand-in for Aeonik, the face in Okta's header and product art (specimens 04, 10).
            text face — Onest 400 and 500. Labels: Onest 600, capitals, tracked +0.1em, as the column heads in specimen 10.
            third face — Geist Mono, only for things a machine prints: event types and scopes (specimens 12, 26).
            body size: 18px       display size: 176px at 1440 (12.2vw)       ratio 9.8 : 1
            sizes used: 13 · 18 · 32 · 72 · 176. The phone uses 13 · 17 · 24 · 40 · 60.
            first screen (round 1): four sizes only, 13 (labels, top bar, chips) · 18 (nav, standfirst, buttons, every cell) · 72 (the unmanaged row's name) · 176 (headline).
Grid        12 columns, gutter 24px, max width 1296px, margin 72px (20px on the phone).
            the three lines the page hangs on: the left margin (column 1), column 6 (where the directory starts), columns 9 to 10 (STATUS; moved one column left in the build so the owner's name fits on one line).
Enclosure   a ground change: a white tile on blue or on stone. Cards: only the directory tile and Okta's own art plates. Rows are separated by one hairline because they are a table.
Colour      blue ground  oklch(0.45 0.29 264)  #0635fb — the first screen and the ending, and nothing between.
            stone ground oklch(0.93 0.008 70)  #ece8e4 — every middle section (specimens 13, 14).
            tile oklch(0.99 0.002 90) #fbfbfa · ink oklch(0.21 0 0) #191919 · tints: band #efeeea, hairline #e3dfd8, soft ink #55535c.
            the one saturated colour is the blue. It is a ground twice, and otherwise only links and the one action.
            orange #ff6a2b means "unmanaged" and appears only on that chip. Green and red are status chips only.
Radius      18px tile and plate · 12px the row band and controls · 6px chips.       Shadow: one light from above, two layers, tinted to the ground.
Pictures    Okta's own product art and photographs, as published, with no filter; anything drawn here is flat ink marks on stone, no gradient, no glow.
            every image sits on an 18px plate at its own ratio (Okta's plates are 15:14; the photograph is 2:1).

## Ornament block

Generator (and its specimen): the directory row, a band with three cells, NAME · STATUS · OWNER (specimen 10). The aura is not a device built from it; it is the brand's mark, used once at giant scale and small as the owner's mark, as the product uses it.
Devices (device — specimen — structural job — where it appears):
1. The question line — 06 — section numbering: the four questions in a row of plain text over one hairline, at the sheet's unequal widths; the current one in ink under a 3px rule with "2 of 4", the answered ones marked ANSWERED in green text. Grouped by distance, no boxes (round 1) — opens each of the four question sections. On the phone only the current question shows.
2. The status chip — 10, 12 — states: UNMANAGED, ACTIVE, INACTIVE, ANSWERED — in every row and in the question bar.
3. The aura — 01, 10 — giant and cropped behind the first screen with its empty centre on the "No owner" cell; whole behind the ending with the owner at its centre; small before each owner's name.
4. The machine line — 12, 26 — the real event type, scope or field name in monospace under or beside the human label — the found row, the opened row (scopes), the log, the peak's record.
5. The row rule — 10 — one hairline between rows; the only divider on the page.
Ornament ink(s): ink #191919 on stone; white on blue.        Stroke weight: 1px (1.5px for the question bar's outline).
The motif at three sizes — giant: the black row across the first screen, then the peak's row across the whole page.      medium: the question bar and the table rows.      small: the chip.
Rich sections: first screen, the peak, the ending.        Quiet sections: Where, What can, What are, the owners.
Hand-overs (boundary — method):
- first screen → Where: a crossing element. The directory tile runs over the boundary and its last rows sit on stone.
- Where → What can: the question bar (folio): box 1 turns ANSWERED, box 2 fills.
- What can → What are: the question bar again, and the product rows end with a rule that the log picks up.
- What are → the peak: a folio. The log stops at "continued" and its last two lines are printed under the peak's row.
- the peak → the owners: a crossing element. Okta's deactivation art hangs across the lower edge of the black band.
- the owners → the ending: a ground hand-over. The owners' last band takes the blue early.

## Wow

The wow screen (first screen or peak): the first screen. The peak is strong, not loud: one black row at page width.
Technique, and the specimen behind it: type as the picture, crossed by the object. The headline at 90% of the screen's width over the mark's rays (01), crossed below by the black row (10).
First-screen studies (three, one line each) and the one kept: S1 object dominant, the row at 150px with a small headline: the row broke and the table read as wreckage. S2 headline dominant with the row crossing the table: one figure in the squint, the row second. S3 the row alone at the centre of the aura: calm, but two equals. **Kept: S2.**
Opening state at full ink — what is drawn: the directory with two named, ACTIVE rows, and across it a black band reading "No name yet · UNMANAGED · No owner", with "Found on an endpoint" under the name. The aura's empty centre sits behind "No owner".
How the object changes at the peak and at the ending: at the peak it leaves the table and becomes the whole width of the page, named and set INACTIVE, and it is a working switch. At the ending it is a single white row, small, ACTIVE, with the visitor as owner and the action in the row.
Motion (purpose, resting still) or none: one load on the first screen. The black row rises 24px into place after the table, in 600ms, to say "this one was found after the list was written". It rests exactly as the still. Off under reduced motion. The peak's switch is a control, not an animation; it works without scripting.

## Plan

Six sentences:
1. Once, everything that acted for your business had a row: a name, a status, an owner.
2. Every day now, an agent starts work without one, and you can't answer for an agent you can't name.
3. Until Okta finds it on the endpoint and writes it into the same directory as your people.
4. Because of that, its owner decides what it may reach; and because of that, every tool call passes policy and is written down.
5. Until finally, on the day it goes wrong, one switch makes it INACTIVE everywhere, and the next call is denied.
6. Ever since, every agent has a name, an owner and a switch, and the next row is yours.

Objections and published counters:
| Objection | Counter Okta publishes | Rung | Where |
|---|---|---|---|
| Timing: "we only have a handful of agents" | Gartner, quoted in the Blueprint: fewer than 15 in 2025, over 150,000 by 2028; 13% think they have the right governance | 1 | Where are my agents? |
| Fit: "is this another silo beside our people and apps?" | one directory; Workforce, Customer and agent identity on one platform; 8,464 integrations, 17 AI agent providers; 25+ Cross App Access adopters | 1, 3 | What can they do? |
| Effort: "do we have to rebuild our agents?" | "without making code changes to your agents or tools"; Agent SSO included in the core SSO plan; the real event types | 5, 6 | What are they doing? |
| Risk: "what happens when one goes wrong?" | the kill switch; the documented DENY, "AI agent is deactivated"; "restore them safely" | 5 | How do I respond? (peak) |
| Trust: "why you?" | McLaren's figure and photograph; Yahoo's sentence; two-thirds of the Fortune 100; Gartner Leader; Forrester 211%; 99.99% | 1, 2 | Who answers for it (owners) |

Beat table:
| # | Section | Sentence | Objection | The idea here | Figure | Picture (claim · job · kind · says) | Devices | Ground, density | Emptiness | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | First screen | 1, 2 | — | the row, unmanaged, across the directory | the headline | "an agent is at work with no name" · set identity · type crossed by the object, over the giant aura · that the owner's place is empty | aura (giant), chip | blue, open | right of the standfirst, above the table | the whole list, from the front | 1 | tile crosses |
| 1 | Where are my agents? | 2, 3 | Timing | the row gets its name and owner | the field of 1,500 dots, one dot = 100 agents (round 1) | "15 now, 150,000 by 2028" · show scale · unit chart drawn in code at a stated ratio, the 2025 count a 15% wedge of one dot inside a finder ring, caption beside the key · how small 15 is | question bar, chip | stone, open | left of the field, under the 15 | from far | 1.2 | question bar |
| 2 | What can they do? | 4 | Fit | Aurora Auditor's row opened (round 1) | the opened row | "only what its owner allows" · show the thing · the agent's own row drawn flat, with the scopes and connected resources from Okta's illustration, labelled Example · what this agent may reach | question bar, row rule | stone, dense | none: the dense screen | close, from the side | 1 | question bar |
| 3 | What are they doing? | 4 | Effort | the row as a list of what it did | the log | "every tool call, on the record" · prove · the real event types set as a log · the names an auditor will search for | question bar, machine line | stone, medium | right of the log, around the quotation | as a list | 0.9 | folio: "continued" |
| 4 | How do I respond? **(peak)** | 5 | Risk | the row alone, page-wide, INACTIVE, a working switch | the black row | "one switch" · show change · the object at a new scale, with its record redrawn flat (Actions › Deactivate, INACTIVE, the notice) that follows the switch · the state after the switch | machine line, chip | stone with one black band, open | above the band, left | one item, very close | 1 | art crosses |
| 5 | Who answers for it | 6 | Trust | owners: customers set in the OWNER's voice | McLaren photograph | "the owners so far" · show a person/prove · published photograph, marks, one quotation · that real organisations own these rows | aura (small), row rule | stone, dense | none | portraits and marks | 1 | ground hand-over |
| 6 | Ending | 6 | — | the row answered: ACTIVE, owner "you", the action in the row | the row tile with the action | "the next row is yours" · set identity · the aura whole with the owner at its centre · the pair to the first screen | aura, chip | blue, open | all round the tile | one item, from the front | 0.9 | — |
Below the ending (round 1): "One directory, three kinds of identity", the three product lines as the directory's last rows (moved out of question 2 on the structure review), then the latest articles (three rows) and the footer. This gives the old bare section a graphic: the row.

Counts (round 1) — sections: 8 (adding the directory's last rows below the ending).   without a graphic: 0.   commonest graphic form and its share: the drawn row or record, 4 of 8 (first screen, What can, peak, ending) = 50%, over the 40% line; written reason: the row is the generator and the reviewer asked that one hand draw every picture; each appearance is a different state and scale. Okta's product art no longer appears as pictures; its screens are redrawn flat.
Lost-character check (old graphic — kept where / replaced by): painted office scene — replaced by the aura at giant scale and the directory (the scene's blue is carried; its orange horizon survives only as the unmanaged chip); Blueprint Alliance panel — kept as the real lockup in the ending and amplified as the question bar; three glass product tiles — replaced by three product rows, below the ending since round 1; McLaren photograph — kept, larger; six customer marks — kept as real files; Gartner and Forrester marks — kept; three article thumbnails — replaced by three titled rows below the ending (a loss of two small pictures, noted); lilac closing band — replaced by the ending.
First and last frames, as a pair: first — on blue, the aura's rays with an empty centre behind "No owner", a black row with no name. Last — on blue, the aura whole, a white row at its centre reading "Your next agent · ACTIVE · You", and "Talk to us" in the row.
Reference blocks — carried / compressed / moved: product lines carried as rows (below the ending since round 1); customer marks carried (owners); analyst claims compressed into two rows (owners); "Go inside the minds…" articles moved below the ending; "Ready to secure your next big move?" three tiles merged into the ending's secondary links; footer links carried.

## Pre-build check (twelve lines)

1. The idea: Okta's four questions are asked of one unnamed agent until it has a name, an owner and an off switch.
2. The object is the directory row: unmanaged inside the table on the first screen; alone, page-wide and INACTIVE at the peak, where it is a control; small, ACTIVE and owned at the ending, holding the action.
3. The one action is "Talk to us": in the header, beside the standfirst, and inside the ending's row.
4. "You can't answer for an agent you can't name." It sits beside the table's last rows where the first screen hands over.
5. Where: timing, the row gains a name. What can: fit, the row sits among people's rows. What are: effort, the row becomes its log. Respond: risk, the row is switched off. Owners: trust, customers speak as owners.
6. First: an empty owner's place at the centre of the mark. Last: the owner's place filled by the visitor, with the action.
7. Okta's electric blue and stone, its neo-grotesk at poster size over the rays of its own mark; the face follows the lettering in specimens 04 and 10.
8. Avoids: centred hero with two pills, accent-coloured headline line, floating dashboard, verdict panel, statistics band, logo strip under the hero, monospace labels. Uses a table on the first screen (specimen 10) and a saturated blue ground (specimens 10, 12, 18).
9. The first screen is the wow screen: type as the picture crossed by the object. At full ink: two ACTIVE rows and the black unmanaged row.
10. Aura and row; unit chart; Okta's scopes art with product rows; the log; the page-wide row with Okta's deactivation art; McLaren photograph and marks; the aura and the answered row. None is bare.
11. Generator: the row. Devices: question bar, chip, aura, machine line, row rule. Hand-overs: crossing tile, question bar, question bar, folio, crossing art, ground hand-over.
12. A rival's page made this way would follow its own object; none has the four questions, the NAME · STATUS · OWNER table, the aura as the owner's mark, or these event names.

## Status

round 2 revised, packet 3 ready

## My own look at round 0 (skill step 7)

look.js on after7/index.html: 9 screens, 9 sections; sideways overflow 0 px; phone header 60 px; families onest, geist mono; left edges per screen 2 to 4.

1. First frame covered: the question bar, the row, the log, the black band and the aura are on every later screen but the owners section, which is the most ordinary (a photograph, a tile of marks, three rows).
2. The row three times: unmanaged, black, overhanging the directory (first screen); INACTIVE at screen width with a working switch (peak); "Your next agent · ACTIVE · You" inside a tile with the action (ending). A fourth, the found-and-named row, sits in question 1.
3. Delete the visual: the headline and standfirst still say what is offered. Hide the navigation: the logo and headline still say whose page it is.
4. Bare sections: one, the articles index below the ending.
5. Finish checklist, faults found and left for the rounds: the first screen carries seven type sizes (13, 16, 18, 22, 32, 84, 176), not three or four; the 150,000 field reads as dots only at full size on desktop and as flat grey on the phone; the 2025 mark (15 dots) is close to invisible, which is the point but may read as a fault. Fixed in this pass: event name wrapping mid-word on the phone, "Learning & Support" wrapping at 1024, phone-menu links wrapping, four off-scale spacings.
6. Keep: every old first-screen exit is present (list above). Smaller or gone: the three article thumbnails are now titled rows (the plan said carry two); the blue-to-orange horizon is not carried as a ground, orange survives only as the unmanaged chip; the painted hero scene is retired as planned.
"Show me" (steve-jobs-design-review 3, 5) and the trunk test (ux-heuristics): site, page, sections (the question bar says where you are, 1 to 4), the action and search are all answerable from any screen; the bar is not sticky, so mid-section the position is carried by the bar at each section's head only.

Lint after build (Hallmark, --render): first run 90 FAIL, 67 REFLEX, 9 WARN; after fixes 23 FAIL, 2 REFLEX, 5 WARN. Standing, with reasons: 63 ×12 arrow glued to a link label (Okta's own link style); 67 ×7 tracked capitals (specimen 10's column heads and chips are tracked capitals); 19 ×2 "Empower", "seamless" (Okta's published sentences, quoted); 58 ×2 word count on the first screen and three text blocks before the action (to settle in the rounds); 39b button heights 58 and 70 px; 26b no :disabled (no form controls); 46a 100% and 99.99% (both on the True list).

## Round 1 revision (structure review)

Review: `critique/1-structure/review.md`. Word: *composed* (not poster, stack or restrained, so no forced return to step 3). Protect: the Aurora Auditor thread, all five states kept in one row drawing.

Plan changed first (beat table rows 1, 2, 4, "Below the ending", counts, Look and Ornament blocks above), then the page.

1. **Questions 2 and 4 drawn as Aurora Auditor's own flat row.** Q2: the isometric collage (AgentRFP, SupportRocket) is gone; in its place the agent's row opened, NAME · STATUS · OWNER, with "Only include" `read:jira-work` `write:jira-work` `manage:jira-configuration` and "Connected resources" Jira · Google · GitHub, set in type (no logos redrawn). All from Okta's own illustration, labelled "Example". Q4: INACTIVE band, switch and DENY log kept; the blue-gradient screenshot card is redrawn flat as the agent's record (AI agents · Aurora Auditor · Actions › Deactivate · Managed status INACTIVE · Name `agentName` · "AI agent deactivated successfully"), hanging across the band's edge as before, and it follows the switch (Activate / ACTIVE, notice hidden, when restored). Okta's own art files are no longer on the page; the cost is that the brand's drawing hand (soft gradients) is gone from the middle, the gain is one hand throughout.
2. **"Three kinds of identity" moved out of the four questions.** Now below the ending as the directory's last rows, above the articles: question 2 runs straight into question 3.
3. **Dot chart.** One dot = 100 agents, stated in the caption: 1,500 dots in a 100 × 15 field (30 × 50 on the phone), about 195 px tall instead of 464, 7 px dots on a 13 px pitch: no moiré. 2025 is drawn as 0.15 of one dot (a wedge) inside a 48 px ring, with "Less than a sixth of one dot". The key and the Gartner caption sit in one row directly above the field.
Extra note taken: the ending carries "How Okta finds unmanaged agents" beside "Talk to us", to /products/govern-ai-agent-identity/ (the page that claims detection). Worded as a link to how it works, not as a scan the page cannot run.

My own faults from round 0:
- First screen type sizes: 7 → 4 (13 · 18 · 72 · 176). Nav, header button, standfirst, every cell and the unmanaged row's sub-line and owner are 18; the unmanaged name is 72 (the Look block's head size). look.js still lists 32: that is the next section's first line at the very bottom edge of the 900 px viewport, not the first screen.
- Tab rows: boxes removed; the question line groups by distance with one hairline and a 3px rule over the current question.
- Bare section: the articles index now sits under the directory's last rows, so the section has the row as its graphic.

Strip compared with r0 (`rounds/r1/cap-strip.png` against `rounds/r0/cap-strip.png`): frames 3, 4, 5 and 8 changed visibly; frame 2's grey slab is now a field of dots. Readings: boxes in the first two screens 7 → 4; phone overflow 0; page 9 screens → 8.6.
Not done this round: the lint (the brief runs it after the build and after the finish pass); "Continued under question 4" left as the folio.

## Round 2 plan (look review, written before the build)

Pairwise r1 vs r0: **new** (r1 preferred in both orders by both judges). Their one note for r0: it ended better, on the blue band with a real button; r1 trailed the identities table and articles after the call to action. Answer: the blue ending goes back to being the last thing before the footer.
Look review: `critique/2-look/review.md`. Finding: below the fold the page slides into the warm-paper SaaS kit; the white rounded shadow card carries 7 of 10 sections; the middle shows the object at one size three times. Protect: the breaking-out row and the Aurora thread.

Look block changes:
- Enclosure: the white shadow tile is kept only where the object is a record a person would open: the hero directory, the found row, the peak's record and the ending's row. Elsewhere the object sits on its ground with rules: Q2 flat on stone at full width; Q3 on a dark full-bleed ground (night #0b0b10), no card, no shadow; proof rows on stone.
- Colour: one warm accent back from the old blue-to-coral horizon, coral #ff6b4a, with one meaning: something acting without permission. UNMANAGED chip, DENY in the log, the kill switch's off state. Nowhere else.
- Scale through the middle: Q1 found row 32 (tile) → Q2 opened row at full width, name 72 → Q3 the row as a stream across the full bleed → Q4 the name at 134 on black.

Ornament block changes:
- Device 1, the question line, is shown once: a slim sticky index of four numerals in the left margin across the four question sections (CSS position: sticky, the page scrolls normally, links are plain anchors), and a one-line eyebrow ("2 of 4 · What can they do?") at each section head. The four ruled rows are cut.
- The ring beside 2025 is redrawn as one dot enlarged, with its 15% wedge, captioned as such.

Plan / beat table changes:
- First screen: "You can't answer for an agent you can't name." moves into the hero table's last row (replacing "Every row has an owner. One does not."), so the orphan line and the half-empty row are both gone.
- Q2: the opened row at full width, flat on stone, larger (graphic changes scale and surface).
- Q3: the log as a dark full-bleed stream; heading, lead and Yahoo quote above it, ending level.
- Q4: the continued log runs inside the black band under the switch; the record hangs across the band's lower edge; owners pulled up.
- Owners: logos unboxed on stone, analyst rows ruled; the McLaren block top-aligned with "100%" leading.
- New order at the end: owners → the directory (three kinds) → articles → **ending** → footer.
- The directory: one list where an agent, its owner group and your customers sit as rows together (IDENTITY · KIND · PRODUCT), the agent row leading; every cell filled. Avatars: the sunburst glyph for the agent, initials for people. No faces.
- Articles: Okta's own three thumbnail files from its home page (Blueprint Alliance, Agent SSO, Okta secures AI), small, Blueprint leading.
- No real Okta console crop exists in the material I have that is a published, unaltered screen of this flow; Q2 stays a drawn record labelled Example (allowed by the coordinator's honesty limit).

## Round 2 revision (look review), as built

Done as planned above. Notes from building and looking:
- Pairwise r1 vs r0: new. The judges' point about the close is answered by order: the blue ending is again the last section before the footer, and its "Talk to us" is a filled blue button inside the answered row, with "How Okta finds unmanaged agents" set under the row's sentence. (While building I found the round 1 ending's button had been pushed out of its tile at 1440 by a no-wrap link: the judges were right; fixed.)
- Change 1, bare sections: the orphan line is now the hero table's last row; the three-kinds list is one directory with the agent (aura glyph), its owner group IT-Admins (initials) and your customers (initials), the agent leading at 72, every cell filled; the articles carry Okta's own three thumbnail files (downloaded from okta.com/content/dam/okta-www/en_us/homepage/), Blueprint leading. No faces anywhere.
- Change 2, card monotony: Q2 flat at full width (name at 72, scopes as larger mono plates); Q3 a full-bleed night stream, no card; Q4's continued log sits inside the black band and the record crosses its edge; proof unboxed. White shadow cards now: hero directory, found row, peak record, ending row (4 of 10). No real console crop used: none in the material is a published, unaltered screen of this flow. The stepper is shown once, as a sticky numeral index (CSS sticky, anchor links, a small script only marks the current number; scrolling is the browser's own), hidden on the phone where each section's eyebrow does the job.
- Change 3, dead space and warmth: McLaren block top-aligned with "100%" leading; owners pulled up under the band; the directory follows the proof with one section gap; the ending's link list starts level with the tile. Coral #ff6b4a carries UNMANAGED, DENY, "AI agent is deactivated" and the switch's off state.
- The 2025 mark is now one dot enlarged with its 15% wedge (the ring that read as a clock is gone).
- Readings r2: first screen sizes 13 · 18 · 72 · 176; phone overflow 0; boxes per screen 2.1 → 1.4; worst left-edge count 6 (frame 3, the Q2 heading row with the opened record). Strip compared with r1: frames 4, 5, 7, 8 and 9 changed visibly.
Not done: lint (runs after the finish pass); the giant-word-on-dark peak kept as the protected thread.
