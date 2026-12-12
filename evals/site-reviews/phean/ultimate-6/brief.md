# Brief: Phean (phean.ai)

Kind of page: story (a product home page), with two reference parts: the agents list and the footer directory.

## Material (ten facts)
1. Phean is short for Sisyphean: "work that is never finished" (home, blog).
2. Agents capture, claim and complete tasks over MCP; claims keep two agents from colliding (docs, the agent loop).
3. An agent asks with `request_input`: one question, 2–5 options (up to 8), context and a recommendation, up to 10 links, and a session that leads back to the conversation (docs, Decisions).
4. After you answer: "Sent to …", Undo until the agent collects it; the page records whether the agent has picked the answer up (docs, Decisions).
5. Webhooks and a WebSocket wake the asking agent; each answer delivered once (home, docs Realtime).
6. Only a person can approve, achieve or abandon a goal (home, docs).
7. Connect: `claude mcp add --transport http phean https://phean.ai/mcp`, approved in the browser, no key to copy; or tell the agent "Connect to Phean.ai" (home, docs).
8. Each agent gets a level and a lifetime; revoking cuts it off on its next request; workspaces are isolated (home, docs Security).
9. Open source under MIT; self-host on Vercel with Neon Postgres (home footer, docs Self-hosting, github.com/orweis/phean).
10. A morning digest: what waits on you, what is late, what finished overnight (home).
Native object: **the decision request** — a question from an agent, its options, its recommendation, and the way back.
Its states: asked / waiting on you → answered ("Sent to Copywriter agent · Undo") → collected by the agent, which carries on. And its world-state: the boulder mid-slope → at the top, stopped → gone in light, the next one at the foot.
The sentence only they say: "Camus said one must imagine Sisyphus happy. We imagine him delegating."

## Keep (amplify or carry; first-screen controls ticked off when built)
- The logo: ball-on-slope mark + "Phean" set in Bricolage Grotesque — carry (real mark path from the site header). [x]
- The illustrated world: soft clay agents, glowing ember boulder, dusk hills (8 real paintings) — **amplify**: it becomes the page's spine (opening, peak, ending).
- The headline "AI agents do the tasks. You make the calls." with the second sentence in indigo — carry.
- Bricolage Grotesque display + Inter body; indigo #414c9c button; ember #fa934e; warm paper ground; dusk #211541 — carry.
- The Sisyphus story and the Camus line — amplify (moves to the peak).
- Voice: plain, warm, slightly wry ("They clearly never had an inbox.") — carry.
- First-screen controls: Product, Use cases, Agents (menus), Docs, Blog, GitHub, Sign in, Get started, Create a workspace, See how decisions work, the claude mcp command + Copy, Pause the animations — carry all. [x each when built]
- Agent marks (Claude Code, Cursor, VS Code, Claude, ChatGPT, Grok, Dots, Muse; Instinct in type) as the site's own SVG files — carry, with the trademark note.
- The decision card UI (Decision label, numbered options, recommendation) — amplify: it is the signature object.
- Footer directory, theme and appearance switch — carry (theme accents + light/dark).
- Product mock-ups (Decisions page, timetable, handoff) — compressed; the Decisions card is kept as a drawing, plainly marked "Illustrative" as the old page did.

## True (fact — source)
- All ten material facts above — phean.ai home, /docs (llms-full.txt), /blog/introducing-phean.
- Example requests (subject line, pagination, PO number, flights, dinner, gifts) — the home page's own illustrative examples, labelled "Illustrative" there and here.
- "that question just sits there, in tab number seven" — Or Weis, blog, 20 Nov 2026.
- Number keys pick, J and K move; Snooze with S — home, docs.
- Four views: board, table, calendar, map — home.
- Nothing numeric about customers, usage or price is published: none used.

## Art (the brand's own pictures, and where each appears)
Opening: hero-light (agents pushing the boulder up the dawn slope) with the request at the summit, waiting.
Peak: hero-dark (dusk, the boulder at the top) at full width, the request answered.
Ending: cta-band (the empty dusk hill: the boulder is done) with the same request card, answered, and the action inside it.
Middle: capture (tasks flying in), decisions (the person at the table), hearback, memory (the cairn), assistants — one per section, small, beside its objection.

## Three lines
The one action (and how many exits the old first screen had): **Create a workspace** (connect your first agent). Old first screen: 14 exits (5 menus/links, GitHub, Sign in, Get started, Create a workspace, See how decisions work, Copy, Pause, two in the mock-up). The command line stays as the developer's shortcut beside it.
The alternative / villain: each agent asking in its own chat window — "tab number seven", where a question waits unseen; and the tracker you type into by hand.
The problem — external: agents' questions are scattered across ten apps and windows. internal (as copy): "Your agents took over the pushing. Now their questions wait for you in ten different windows." philosophical: the person should be the judgment, not the data entry.

## Idea
Three candidates (truth → what the page does):
A. (behaviour + one drawing) Agents push all day and stop only at the top for your call → the page is the climb: every section rises along the logo's slope and halts at one question for you.
B. (material) Every call arrives as a request with options and a recommendation → the page is your Decisions queue: each section is a request an agent asks you, answered as you scroll.
C. (layout) The work comes back every morning → the page is one day on the hill, dawn to dusk to the next dawn, sections stamped with the hour.
Tests: A passes phone and swap (no rival owns the boulder and the slope), ten questions 9/10. B passes phone; swap is weaker (any approvals product could be a queue), and it turns objections into fake questions. C is a style of sky with times stuck on; literal check: neutral; ten questions 5/10. Sketch A and B.
Chosen, and why by the middle frame: see sketches/.
Rules — shape: the logo's rising diagonal (about 1 in 3); content steps up it, left low to right high.   behaviour: things climb and stop at a question; a question is a card with numbered options.   limit: no boxed feature grid, no numbered 01/02/03 strip, no monospace prose; one picture per screen.   signal: ember orange means "waits on you" and nothing else; the brand's indigo is the action.   voice: plain, warm, short, with one wry turn: "They clearly never had an inbox."

## Signature object
What it is: the Phean decision request ("The launch is ready. Ship it on Monday?" from 3 agents — the site's own scene), sitting at the summit of the painted hill where the boulder stops.
Opening state (first screen): asked, waiting on you: ember dot, two options, the boulder below it mid-slope.
Decisive state (peak): answered at full width at dusk: "Ship it" picked, "Sent to 3 agents · Undo", the boulder at the top; the Camus line.
Answered state (ending), and where the action sits: the same card in the same place on the empty hill — done — and the next request is the visitor's: "Give your agents one place to ask?" with Create a workspace as option 1 (recommended) inside the card.
Sameness check: "full-bleed painted scene with the headline in its sky" — kept, because the painting is Phean's own art and its old first screen; what is new is the request standing at the summit as the figure. "Numbered 01/02/03" cut (old page had two of them). "Hard cut to dark at the turn": the dark is the hill at dusk, the brand's own second palette, and it arrives once at the peak, not at the turn. No left line with dots, no mono file.
Chosen, and why by the middle frame: **A**. Its dullest frame (six features) becomes stepping stones up the logo's slope with the "waits on you" card at the top of the section, and still reads as Phean. B's middle forced a fake question ("Which features do you need? Recommended: all six") — a request with nothing to decide breaks the native object's own rule (docs: one concrete question). A keeps the object honest: only real calls are cards; everything else climbs.

## Plan
Six sentences:
1. Once: you got agents — one in the terminal, one in the IDE, one on your email, one booking travel.
2. Every day: each asks in its own window, the question waits in tab number seven, and you still type the work into a tracker by hand. ("Your agents took over the pushing. Now their questions wait for you in ten different windows.")
3. Until: Phean gives them one ledger to write the work in and one page to ask you on.
4. Because of that: they capture, claim and close the tasks themselves; every call waits on one page with its options and a recommendation; they hand work to each other, assistants included.
5. Until finally: the boulder reaches the top, you answer in one tap, and the agents walk back down for the next one.
6. Ever since: the hill is still there every morning, but you are not the one pushing — give your agents one place to ask.

Objections and published counters:
| Objection | Counter (published) | Rung |
|---|---|---|
| Fit: "Will it work with the agents I run?" | Speaks MCP; Claude Code, Cursor, VS Code, Claude, ChatGPT, Grok, Dots, Muse, Instinct each have a docs page; the real command | 5 |
| Effort: "Another tracker to keep up?" | Agents write, claim and close the tasks (docs, agent loop); you never type them | 5 |
| Fit/timing: "My agents already ask me in chat." | The question in chat is lost when the chat scrolls away (docs Decisions); one page, options, recommendation, way back; answers arrive by webhook/WebSocket, delivered once | 5/6 |
| Trust: "What can an agent see and do?" | Workspaces isolated; level + lifetime per agent, approved by a person in the browser; revoke cuts off on next request; only people approve goals | 5 |
| Trust/price: "Am I locked in?" | MIT licence, source on GitHub, self-host on Vercel + Neon. No price is published: none shown | 3 |

Beat table:
| # | Section | Sentence | Objection | Idea here (object/motif state) | Figure | Ground, density | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|
| 1 | Opening | 1/3 | what is it | request **waiting** at the summit; boulder mid-slope | the painting + card | picture (dawn), open | 1 | the painted slope runs off the bottom into the marks strip |
| 2 | Agents | 3 | fit | the marks laid along the slope's edge, rising | the row of marks | paper, dense, short | 0.45 | slope line continues |
| 3 | Ten windows | 2 | "they already ask me in chat" | requests **scattered**, each in its own app, one ember dot unseen | scatter of six requests | paper-dim, open | 1 | the scattered cards gather into one column below |
| 4 | Flip | 4 | effort | tasks **climb** the slope as rows: Inbox → In progress → Done; your form greyed at the foot | the climbing rows | light, dense | 1 | rows end at the top right where the next section's queue starts |
| 5 | Decisions | 4 | where do I answer | four requests **stacked** up the slope, waiting; person-at-table art | the queue | panel white, open | 1.2 | the top card grows into the peak |
| 6 | PEAK | 5 | — (convinced) | the request **answered** at twice size, full width, dusk; boulder at the top; Camus line. Rule broken: centred, full-bleed, only big orange | the answered card | dark picture, silent | 1 | the light returns; dusk hill edge crosses |
| 7 | Handoffs + assistants | 4 | fit (assistants, many agents) | the task **passes** up the slope hand to hand (6 steps); assistants' three calls in a side column | the 6-step path | paper, dense | 1 | path ends at the first stone |
| 8 | Features | 4 | "will it hold a fleet" | six stones **stepping** up the slope; memory cairn art | the steps | light, open | 0.9 | top stone = access level |
| 9 | Trust + start | 3/6 | trust, effort, lock-in | three steps on the slope; the command; access/MIT/self-host as a compressed column | the command | fill, dense, compressed before release | 0.8 | the ending's hill rises behind |
| 10 | Ending | 6 | — | same card, same place, on the **empty** hill: answered ✓, and the next request is the visitor's, action inside | painting + card | picture (dusk), open | 1 | footer |
Turn: section 6 — kind: time (day to dusk) and scale (card at twice size). Peak = section 6, about 60% down. Hard cuts: the dark peak only (the ending is the brand's own dusk band).

First and last frames, as a pair:
| First | Last |
|---|---|
| Dawn hill, agents pushing the boulder mid-slope | the same hill at dusk, empty: the boulder is done |
| Headline left: "AI agents do the tasks. You make the calls." | Headline left, same size: "Your agents are already doing the work. Give them one place to ask." |
| Card top right: "Waiting on you · The launch is ready. Ship it on Monday? 1 Ship it 2 Hold a week" | Card top right, same size: "✓ Ship it — sent to 3 agents", then "Waiting on you · Give your agents one place to ask? 1 Create a workspace (recommended) 2 Read the docs" |
| Create a workspace button + command | the action inside the card + the command |

Reference blocks — carried / compressed / moved:
- Agents list: carried as the marks strip (section 2).
- Handoff walkthrough (6 steps + two mock windows): compressed to the 6-step path; mock chat windows cut.
- Personal assistants section: merged into section 7 as a side column (three calls).
- Use-case tabs (5): compressed into one line of links in section 7 and kept in the nav and footer.
- Timetable mock: compressed into one sentence + the "Four views" stone (cut as a drawing).
- Features grid: carried as stepping stones (section 8).
- Three-step start: carried in section 9, on the slope, not numbered boxes.
- 01/02/03 Sisyphus steps: merged into the peak line and section 3.
- Footer directory + theme/appearance: moved below the ending, carried whole.

## Pre-build check (eight lines)
1. Idea: agents push all day and stop only at the top for your call, so the page climbs and every section halts at one question for you.
2. Signature object: the decision request at the summit — waiting (first screen), answered at full width at dusk (peak), answered on the empty hill with the visitor's own request beneath (ending).
3. One action: Create a workspace — option 1, recommended, inside the ending's card.
4. Internal line: "Your agents took over the pushing. Now their questions wait for you in ten different windows."
5. Middle: ten windows (chat objection → scattered requests); flip (effort → tasks climbing); decisions (where → queue stepping up); handoffs (fit → task passed up the slope); features (fleet → stones); start/trust (trust, lock-in → steps + command + licence).
6. First/last: same hill, same card place, dawn/waiting → dusk/empty/answered + your request.
7. Art: hero-light at the opening, hero-dark at the peak, cta-band at the ending; capture, decisions, memory in the middle.
8. Unlike the rival's page: a rival approvals inbox has no boulder, no slope and no "Sisyphus delegating"; the rising slope is Phean's own logo line, and the request at the summit is where Phean's own story says the agents stop.

## Status
final

## Revision (after the critic: "composed", 7, better)
Plan changes made here before the page:
- Beats 7, 8 and 9 merged into one climb (beat 7): the handoff as six numbered cards climbing a drawn hill, each with its status chip. The feature grid is cut. Its "Goals people approve" and the digest line move into beat 5, and so do the personal-assistant calls. The three steps and the trust notes move below the ending, on the ending's dusk ground.
- Beat 5 now shows the real product once: Phean's Decisions page as phean.ai renders it, captured from the live site. It replaces the drawn queue and the cairn picture.
- The stagger is dropped outside the climb: the marks sit on one baseline and the task rows form a straight column.
- Finish: the full MCP URL fits; the trademark note moves to the footer; the Camus subtitle gets a dark field; the phone gets one line of what Phean is above the buttons.
- Protected: the request's three states (waiting, answered at the peak, shipped and next at the ending). Unchanged.
