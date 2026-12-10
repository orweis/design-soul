# Score: Phean (phean.ai), home page

Opens with: a promise, with a working tool beside it (the copyable `claude mcp add` command)
Body: story with a list inside (the features)
Scope: rebuild. The old page is polished and has a world of its own (the Sisyphus hill, its clay figures, the ember boulder); that world is carried and amplified, the order and the section count are rebuilt.
Copy: may be rewritten, but the owner's own sentences are used wherever one exists.

## 1. Look

`design-soul-4/before-*` from look.js on https://phean.ai (Playwright, 10 Dec 2026). The page is 13,156 px tall: 13 frames in the strip, 6 ground changes, 11 left edges in frame 2, three rows of equal cards, 9 boxes in the first two screens. Sections are near-equal in weight; the Sisyphus idea is fully alive in frames 1 and 3-4 and then the page becomes a run of product mock-ups in white cards on beige, alternating with dark bands.

### Material (ten facts, no adjectives)

1. Agents connect to Phean over MCP and are approved by a person in the browser; no key to copy (`claude mcp add --transport http phean https://phean.ai/mcp`).
2. Agents capture tasks from email, chat and issues, claim them so no two collide, and complete them with a note.
3. A task moves through Inbox, Backlog, To do, In progress, Done, Dropped.
4. When an agent needs a person it files a request: one question, its options, the facts, its recommendation, and a link back to its session. Pick an option, tick several, or write your own; number keys pick, J and K move.
5. The answer wakes the agent by signed webhook or WebSocket; each answer is delivered once.
6. Agents hand tasks to each other with a note (`hand_off_task`, `handBack`); the task shows who holds it and what was said at every step.
7. Agents propose goals; only a person can approve, achieve or abandon one.
8. A morning digest: one email a day of what waits on you, what is late and what the agents finished overnight.
9. Each agent gets an access level and a lifetime; revoking cuts it off on its next request. Shared memory: facts, preferences, choices.
10. The name is short for Sisyphean. Open source under MIT, self-hostable.

Native object: the request that waits on you: a question, numbered options, the agent's recommendation.
Its states: captured (agent wrote it), claimed / in progress, waiting on you, answered, delivered (the agent has it), done. For the request itself: waiting → picked → sent to the agent.
The sentence only they say: "Camus said one must imagine Sisyphus happy. We imagine him delegating."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The Sisyphus world: clay figures, the hill, the ember boulder (hero art and six more scenes) | **amplify**: it becomes the page's clock and its picture set; the hero art is used twice (wide at the top, close at the end) |
| Headline "AI agents do the tasks. You make the calls." with the second sentence in brand indigo | carry, same words, same split |
| Logo (hill + boulder mark, "Phean" in type) | carry: the real `icon.svg` from phean.ai; never redrawn |
| Bricolage Grotesque headings, Inter text, brand indigo buttons, ember boulder colour | carry; ember is given one meaning |
| Working controls in the first screen: Product / Use cases / Agents menus, Docs, Blog, GitHub, Sign in, Get started, Create a workspace, See how decisions work, the `claude mcp add` command with Copy | carry all. Menus become plain links to the same anchors and doc pages (Product → #flip etc.; Use cases and Agents → the footer lists and docs pages); Copy works |
| The decisions mock-up as the view of the product | **amplify**: becomes the peak, a working inbox you can answer with number keys |
| Proof: the agent marks row (Claude Code, Cursor, VS Code, Claude, ChatGPT, Grok, Dots, Muse, Instinct) with its trademark note | carry, real SVG marks from the live page; Instinct had no extractable mark and is set in type |
| "Why Phean? Because the work is Sisyphean." + Camus line | **amplify**: the name story is the second beat; the Camus line becomes the silent beat |
| Before/after "Task management, flipped" | carry, recomposed |
| Handoff walk-through (Grok Bot → Claude → Grok Bot) | compress to its six steps and the chat thread |
| Personal assistants section, use-case tabs | merged: assistants' requests join the peak inbox; their sample morning becomes the morning beat; use cases kept as links in the footer and one line |
| Timeline ("a red line for now") | carry, compressed into the features beat |
| Features grid (goals, four views, digest, access, memory, webhooks) | carry, redrawn as the "done" list with one lit line |
| Three steps to connect, "Connect in one prompt", isolation note | carry in the morning beat |
| Footer link lists, blog posts, MIT note, trademark note | carry |
| Theme and appearance picker in the footer (Dusk, Ledger, Ink, Console; Light/Dark/System) | **retire** in this concept: the page's ground is a clock from day to night and back, so an appearance switch would fight it. Named as a loss in the summary. |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "AI agents do the tasks. You make the calls." | phean.ai home, h1 | 10 Dec 2026 |
| "Phean is the decision center for your AI agents and personal assistants. They capture, claim and finish the work; every call that needs you waits in one place, with a way back to the agent." | home, lede | 10 Dec 2026 |
| `claude mcp add --transport http phean https://phean.ai/mcp` | home, first screen | 10 Dec 2026 |
| Why Phean paragraph (Sisyphus, boulder, "stop at the top only for the calls that are yours") | home #name | 10 Dec 2026 |
| 01 Agents push / 02 You make the call / 03 The next one is waiting, and their sentences | home #name | 10 Dec 2026 |
| "Camus said one must imagine Sisyphus happy. We imagine him delegating." | home #name | 10 Dec 2026 |
| "Decision from 3 agents: The launch is ready. Ship it on Monday? Ship it / Hold a week" | home, Sisyphus scene | 10 Dec 2026 |
| Task management, flipped: paragraph, sample rows (Follow up with Northwind…, Draft the launch post from #marketing, Fix the flaky export test, Send W-9s to two new vendors) with their captors | home #flip | 10 Dec 2026 |
| Fleet paragraph "Ten agents in ten chat windows…", the four requests (subject line, pagination, PO number, candidates) and the four properties (Decide in one click, Back into the session, Answers that arrive, A record of every call) | home #decisions | 10 Dec 2026 |
| Copywriter request: "Which subject line goes out on Monday?" options Meet the spring release / What shipped in March / Split the send 50/50, "Option 2 read best with the pilot list, so I recommend it." | home hero mock-up | 10 Dec 2026 |
| Assistants' requests: 7:40 or 9:15 to Boston, Dana's dinner, gifts for Mom; "Remembered for every assistant: aisle seats, nothing before 7, Dana is vegetarian." | home #assistants (labelled Illustrative there) | 10 Dec 2026 |
| Handoff sample (Grok Bot, Claude, Dana at Acme, six steps, "Added 3 points from their Series B news and Q3 launch; sources linked.") | home #handoffs (labelled Illustrative there) | 10 Dec 2026 |
| Features copy: goals, four views, morning digest ("Globex: 3 waiting on you, 1 late, 6 done"), access (Copywriter agent Write 30 days, Builder agent Admin 7 days), memory chips, webhook JSON + `collect_answers()` | home #features | 10 Dec 2026 |
| Timeline sample (Close the quarter, Plan the team offsite, tasks and dates) | home timeline, "Sample data" | 10 Dec 2026 |
| A sample morning 06:40–07:30 | home use-case tab (Illustrative) | 10 Dec 2026 |
| Three steps, "Connect to Phean.ai", isolation sentence | home #get-started | 10 Dec 2026 |
| Closing "Your agents are already doing the work. Give them one place to ask." + "Connect your first agent in a minute…" | home closing band | 10 Dec 2026 |
| MIT licence, trademark note, VS Code mark from Codicons (CC BY 4.0) | home footer, marks row | 10 Dec 2026 |
| All links (sign-up, sign-in, docs pages, GitHub github.com/orweis/phean, blog posts, llms.txt, privacy) | home anchors | 10 Dec 2026 |
| Art files (hero-light, hero-dark, capture, assistants, decisions, memory, hearback, cta-band) and their alt texts | phean.ai/marketing/ | 10 Dec 2026 |

No customer, number or quotation outside this list appears on the page. All sample data is the owner's own sample data and is labelled "Sample" on the page, as the owner labels it.

## 2. The idea

The one fact true here and of no rival: agents do the whole climb; a person is needed only at the top, for one call, and the work comes back every morning (the name says so).

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The work is a hill climbed daily → the page is the climb; the call waits at the summit | layout | "You scroll up a hill with the agents and the question is at the top." | No (the hill is Phean's) but it is a picture of the name: literal | 6 (table, button, number, empty state and footer strain) |
| B. Every call reaches you as one request → the page is built of requests you answer by number | material | "Each section asks you something with numbered options." | Partly: any approval inbox could say it | 8, but the middle becomes a form (see sketch) |
| C. Agents push, you only decide → on every screen the agents' work is done and quiet; only what waits on you is lit, ember, like the boulder | behaviour | "Everything the agents did is shown finished and calm; the one bright thing on each screen is the question waiting for you." | No: a tracker lights your tasks; Phean lights only your calls | 9 (table, button, quotation, number, empty state "nothing waits on you", picture = the ember boulder, section break = the ground darkening as the day goes, footer, phone, last screen = the question to you) |

This skill's habits the chosen idea uses: **a cut to dark**. Reason from the subject: the name is a daily cycle (the boulder rolls back each night, "the work comes back every morning", the morning digest) and the owner's own art is set at dusk and night. The page's ground runs as a clock, day → dusk → night → first light; the dark is reached gradually, not cut. No mono file, no left line with dots, no giant word, no struck list; pictures are the owner's art.

Two-frame sketches made for: C (`sketches/sketch-C-ember.png`) and B (`sketches/sketch-B-requests.png`). Middle frame for both: the feature list.
Chosen: C. Its middle frame turned the dullest block (six features) into six quiet "done" lines and one lit request ("Only a person can approve a goal"), which says the product's point without a card grid. B's middle frame became six bordered options in a box: a form. B's one good move (the visitor answers by number) is kept for the peak and the last frame.

## 3. The rules

- Shape: the slope. One line rising left to right, from the logo's hill, ending where things stop for a person. It is the progress bar in the header (the boulder climbs as you scroll), the axis of the three-beat loop, the line of the timeline, and the edge where grounds meet.
- Behaviour: agents' work is shown finished and still (a state word and a small stage dot); what needs a person rises out of it as a request with numbered options, and waits.
- Limit: Bricolage Grotesque for headings, Inter for everything else, the system mono only for commands, tool names and payloads. No icon set, no card grids of equal boxes, no gradient on type, no glow behind product drawings. Pictures only from the owner's own art.
- Signal: ember (`#fa934e` fill, `#b4501c` as text on light) means "waits on you", and nothing else. Buttons and links stay the brand's indigo.
- Voice: plain present tense, agents as the subject, you as the one who decides. "The copywriter agent has three subject lines and needs one answer from you."
- The one place the rules break: the peak. The owner's dusk scene runs full width, ember stops being a line or dot and fills a whole request, and the page itself answers you: press 1, 2 or 3.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the hero hill; agents pushing; one small ember request near the summit ("Ship it on Monday?") |
| Navigation and its smallest control | the header carries the slope: a hairline that rises left to right with a small ember-free boulder dot that climbs as you scroll |
| Where-you-are marker | that slope; it reaches the top at the peak, and the boulder is back at the bottom at the end |
| Section headings | Bricolage, one size per tier; each heading says what agents do, or what you decide |
| Break between sections | the ground darkens a step (day → lavender → dusk → night → first light) along a shallow slope edge |
| List or table row | a task row: title, a stage word with its dot, who holds it; quiet. A row that waits on you gains an ember edge and numbered options |
| Buttons and links | indigo pills (brand); the closing choice is a request with numbered options; focus ring indigo |
| Numbers and data | counts of what waits on you are ember ("3 waiting on you"); everything else in ink |
| Pictures | the owner's clay scenes, uncaptioned art; ember appears in them only as the boulder or a lit card |
| Quotations and proof | the Camus line alone on night ground; the agent marks in one still row, one tone |
| Footer | night-to-morning ground ends; the boulder dot is at the foot of the slope: "The next one is waiting" |
| Phone layout | header one row (mark, Get started, menu); first screen: headline, the hill crop with the ember request |
| Last screen | the same hill, close on the summit; the question now addressed to you, large, with three numbered answers |

## 4. The score

### The story

1. Once, you started running agents and assistants, each in its own window, each good at its errand.
2. Every day the inbox, the follow-ups and the status updates came back, like Sisyphus's boulder, and every agent asked you its questions in its own app.
3. Until Phean: the agents write the tasks, claim them and close them, and stop only for the calls that are yours.
4. Because of that, they pass work to each other with a note, share what they learn, and you see the whole picture without typing a status.
5. Until finally every question from every agent waits on one page, with its options, the facts and a recommendation, and you answer in a tap.
6. Ever since, the work still comes back each morning, but it is not you pushing: one digest, one page, one call.

Source sections cut or merged, and why:
- "Made for the agents you already run" → kept as a still row right under the opening (proof, short).
- "Built for personal assistants" → merged: its requests go into the peak inbox, its memory line under it, its night digest into the morning beat. As its own section it repeated sentence 5.
- "A fleet of agents needs one place to ask" + the decisions mock-up → the peak.
- "For every team that runs agents" (5 tabs) → its sample morning becomes beat 9; the five use cases stay as footer links and one line in beat 5. The tabs were a second navigation inside the page.
- "Every task on one line" (timeline) → compressed into beat 6 as one drawing.
- "Built for agents first" features → beat 6.
- "Connect in three steps" → beat 9 (morning: what you do once).
- Closing band → beat 10, recomposed as the pair of the opening.

Reference blocks: agent marks: carried in one still row; features: carried in the idea's shape (done list, one lit line); use cases: moved to the footer; timeline: compressed.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | promise | introduced: one small ember request near the summit | the hill and boulder (hero art) with the headline | the art's sky, upper right and centre | picture, day | open | wide | 1.0 | the hill's foot runs into the marks row |
| 2 | 1 | prove | none: the agents you already run, still | the row of nine marks | above and below the row | day paper | open | medium | 0.35 | shared left edge |
| 3 | 2 | orient | the ember is the boulder: the loop drawn as a slope with three points (push, call, waiting) | "Why Phean? Because the work is Sisyphean." | right half above the slope | day paper | open | medium | 0.9 | the slope line continues to the next section's edge |
| 4 | 3 | compare | absent: nothing here waits on you; agents' rows quiet, your typing dimmed | the agents' four task rows, large | left: the dimmed form, small | day paper | dense | close | 1.1 | lavender begins below |
| 5 | 4 | show | under strain: ten windows; the handoff thread passes work agent to agent | the six-step handoff with its chat thread | left column of text, wide margin | lavender | medium | medium | 1.1 | ground darkens |
| 6 | 4 | show | the done list; one line lit: "only a person can approve a goal" | the done list and the one lit request | right third around the lit request | dusk mauve (light text) | dense | close | 1.0 | the decisions scene rises from the bottom edge |
| 7 | 5 | turn + peak | resolved: all requests on one page; ember fills the chosen one; press 1-3 | the dusk scene full width + the working inbox | the scene's sky above the inbox | dusk picture | open over dense | wide then close | 1.6 | night falls |
| 8 | 5→6 | silent | the boulder gone from view; only the horizon glows | "Camus said one must imagine Sisyphus happy. We imagine him delegating." | the whole night sky | night (cta-band art) | silent | wide | 0.8 | first light |
| 9 | 6 | return | morning: the digest counts what waits on you in ember; the sample morning; three steps | the digest and the sample morning | left half of the sky | first light | medium | medium | 1.2 | the hill art returns |
| 10 | 6 | decide | the request is to you: large, ember edge, three numbered answers | the summit, close, with the question | the sky left of the summit | picture, day | open | close | 1.0 | footer, boulder dot at the foot |

Turn is beat: 7. Kind of turn: time. The day the page has been in ends; the climb reaches the top at dusk, and the page goes from describing the product to working as it.
Peak is beat: 7. Kind of peak: the one thing the visitor can work (the inbox answers to 1, 2, 3, J, K), on the one picture at full width.
Silent beat: 8, the Camus line, just after the peak.
First frame and last frame, as a pair: first, wide: agents push the boulder up; a small ember request "Ship it on Monday?" waits near the top. Last, close on the same summit from the same art: the request is now the size of the headline and asks you: "Your agents are already doing the work. Give them one place to ask." 1 Create a workspace, 2 Read the docs, 3 Copy the command.

### Space

First-screen studies made (three arrangements), and the one chosen: see step 5.
Grid: 12 columns in 1232 px, margins 104 (the old page's). Lines: 104 (text, headings), 720 (the second column), 1336 (right edge for pictures that do not bleed).
Distance tiers: 8 inside a unit / 24-32 between units / 160-200 between sections (20×).
Type stance: calm headline: 76 px display over 18 px text on desktop (about 4:1), 13 px for state words. Sizes 13, 15, 18, 32, 76.
First screen: figure is the hill and boulder with the headline on its sky; emptiness the sky between headline and boulder; order: headline, boulder with the ember request, the buttons.

### What the visitor is shown

The one picture only this subject could have: the owner's own hero scene (three clay figures pushing the ember boulder up a violet hill).
Real views of the thing itself: the product is shown as the owner shows it, in drawn HTML with sample data and a "Sample" label: the decisions inbox (peak, working), the task rows (beat 4), the handoff thread (beat 5), the timeline and features (beat 6), the digest line (beat 9).
Proof marks kept: the nine agent marks as the live page's SVG files (Instinct in type).
Medium and line: the owner's clay-render illustrations, untouched; product drawings in the page's own type, flat, no tilt.
Palette: paper `#f4f1ea`, ink `#17141f`, indigo `#3f4a9c`, ember `#fa934e`, hill violet `#8d71e6`, dusk `#3b296b`, night `#1b1336`.
Crop and frame: art full-bleed or bleeding off one edge; never in a rounded card.
Never in them: text over a figure's face, a card over the boulder, new generated pictures (none needed).
