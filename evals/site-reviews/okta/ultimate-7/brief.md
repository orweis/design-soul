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
- [ ] announcement bar: "Masterclass: Govern all identities at scale. Watch now →"
- [ ] phone +1 (800) 588-1656
- [ ] Search
- [ ] region (United States (EN))
- [ ] Login
- [ ] logo, home
- [ ] Products · Solutions · Learning & Support · Developers · Partners · Company
- [ ] Free trial
- [ ] Contact us (solid blue)
- [ ] Dive deeper (→ /solutions/secure-ai/)
- [ ] Contact sales
- [ ] the three hero tabs: Okta secures AI · Product innovation · Oktane 2026 (carry as three links, not a carousel; the pause control retires with the carousel)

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

Not verified: whether "nearly 20k" and "over 20,000" customers are the same count (both are Okta's; the page uses "over 20,000" from the commitment page). No figure is derived by arithmetic so far.

## Art (the brand's own pictures, and where each appears)

Okta's drawing hand: white tiles with soft shadows on electric blue or warm stone; one-weight ruled connectors with rounded corners; rows that blur as they recede; daylight street photography of people in motion.

Opening: the directory itself (drawn in type, labelled Example), with Okta's "Add AI agent" plate (specimen 14) or its people photography as the one small picture.
Peak: Okta's own "Aurora Auditor … deactivated successfully" art (specimen 12), at a size where it can be read, beside the row in its decisive state.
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

Chosen, and which test decided: **not yet chosen.** Boards handed back for a blind choice (logo swap, provenance, thumbnail, squint).

## Look block      (template in craft.md)

To be written after the choice.

## Ornament block  (template in ornament.md)

To be written after the choice. Candidate generator, common to all three boards: the directory row's status chip (specimens 10, 12).

## Wow             (template in wow.md)

To be written after the choice.

## Plan

To be written at step 5.

## Pre-build check (twelve lines)

To be answered at step 5.

## Status

boards ready
