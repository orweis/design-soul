# Score: Phean (phean.ai), home page

Kind of page: narrative
Copy: may be rewritten (unofficial concept). In practice nearly every sentence is carried from the live page or the docs, cut and re-set; the few new lines are labelled in the True list as "concept copy".

## 1. Look

`look.js` on https://phean.ai, 2026-12-10 (`design-soul-3/before-*`): 14.6 screens, 12 sections, 6 ground changes, density range 0.18 (one texture throughout), section height variation 0.36, left edges per screen up to 11, nine boxes in the first two screens. The squint of the first screen shows two masses (headline left, boulder right) and a product mock crossing the fold. The strip: light, light, a dark Sisyphus band, light, light, a dark "fleet" band, then light to the end, every frame the same density. Two strong things (the Sisyphus story, the decision card) and a long run of evenly weighted feature sections in the source's order.

### Material (ten facts, no adjectives)

1. Phean is short for Sisyphean: work that is never finished. Its mark is a boulder (ember) on a slope (indigo). (home, #name; logo svg)
2. Agents capture tasks from email, chat and issues with one `capture_tasks` call (up to 100), each with a `source` and a stable `sourceRef`; two tasks can never share the same source and reference, so a second agent's copy is reported as a duplicate. (docs/concepts, docs/the-agent-loop)
3. A task's status is one of `inbox`, `backlog`, `todo`, `in_progress`, `done`, `dropped`. (docs/concepts)
4. An agent claims a task before it works on it, so no two collide; whoever holds it is its operator. (home; docs/concepts)
5. A decision is an agent's request for a person's call (`request_input`): one question, 2 to 5 options (up to 8 accepted), the context and the agent's recommendation, links, and a way back into the agent's session. (docs/decisions)
6. On the Decisions page number keys pick an option and J and K move between requests; you can tick several or write your own answer. (home)
7. The answer wakes the agent that asked through signed webhooks or a WebSocket stream; each answer is delivered once. (home)
8. Goals are proposed by agents; only a person can approve, achieve or abandon one, and the server enforces it. (docs/concepts)
9. A handoff carries a note and wakes the agent it is for (`hand_off_task`, `handBack`, the `handed_to_you` webhook). (home)
10. A morning digest email says what waits on you, what is late and what the agents finished overnight. (home)
11. Connecting is one command, `claude mcp add --transport http phean https://phean.ai/mcp`, approved in the browser, no key to copy; each agent gets a level and a lifetime. (home)
12. Phean is open source under the MIT license and can be self-hosted. (home footer, llms.txt)

Native object: the decision request, the one line in the ledger that waits on a person (question, numbered options, the agent's recommendation, the way back).
Its states: an agent's task moves `inbox` → `todo` → `in_progress` → (waiting on you) → `done`, or `dropped`; a request is waiting, then answered, then delivered to the agent.
The sentence only they say: "Camus said one must imagine Sisyphus happy. We imagine him delegating."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The mark (boulder on slope) and "Phean" in Bricolage Grotesque | carry: their own SVG paths, same place, top left |
| Headline "AI agents do the tasks. You make the calls." | carry, first screen, same words |
| The clay illustrations: violet figures, an ember boulder, lavender hills (one hand, theirs) | amplify: they become the page's clock, morning to night, five of their own pictures in sequence |
| The boulder hero picture in the first screen at about half the width | carry: first screen, right half, bleeding off the edge |
| The install command with Copy, in the first screen | carry, first screen, working copy button |
| The decision card: a question, numbered options, a recommendation, "Sent to … Undo" | amplify: it becomes the peak, full screen, and it works (1, 2, 3 keys, Undo) |
| The name story (Sisyphus, the hill, "The next one is waiting") and the Camus line | amplify: becomes the turn, the silent beat and the ending |
| Ember and indigo, Bricolage Grotesque over Inter | carry; ember gets one meaning |
| "Task management, flipped": the typed form against the agent-written list | carry, as a struck-through form beside ledger lines |
| The handoff story (Grok Bot → Claude → Grok Bot, six steps) | carry, condensed to six ledger lines |
| The sample morning of personal assistants with times | carry, merged into the fleet section as ledger lines |
| Agent names (Claude Code, Cursor, VS Code, Claude, ChatGPT, Grok, Dots, Muse, Instinct) and the trademark line | carry, as the "by" column of the ledger and as a set of names, no marks |
| The timetable: each task a track against a line for now | carry, drawn in code, one goal |
| Six feature cards (goals, views, digest, access, memory, webhooks) | carry, as six ledger lines |
| Five use cases (tabs) | retire the tabs, replaced by one ledger line each in the fleet section |
| Three steps to connect, and "Connect to Phean.ai" in one prompt | carry, in the ending |
| The footer link columns, blog posts, MIT line, GitHub | carry |
| The theme switcher (Dusk, Ledger, Ink, Console; Light, Dark, System) | retire, replaced by the page itself running from day to night (their Dusk palette across the scroll); noted in the summary as a loss of a control |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "AI agents do the tasks. You make the calls." | phean.ai home, h1 | 2026-12-10 |
| "Phean is the decision center for your AI agents and personal assistants. They capture, claim and finish the work; every call that needs you waits in one place, with a way back to the agent." | home | 2026-12-10 |
| `claude mcp add --transport http phean https://phean.ai/mcp`; approved in the browser; no key to copy | home | 2026-12-10 |
| Phean is short for Sisyphean, the boulder text, and "Camus said one must imagine Sisyphus happy. We imagine him delegating." | home, #name | 2026-12-10 |
| "Agents push", "You make the call", "The next one is waiting" and their sentences | home | 2026-12-10 |
| Trackers built for people to type in; agents read the email, thread and issue first; "people stop being data entry and start being the judgment" | home, #flip | 2026-12-10 |
| Sample tasks: Northwind renewal (Mail clerk, email), launch post from #marketing (Slack scout), flaky export test (Triage agent), W-9s (Mail clerk) | home, labelled sample | 2026-12-10 |
| Sample decision: "Which subject line goes out on Monday?" Meet the spring release / What shipped in March / Split the send 50/50; "Option 2 read best with the pilot list, so I recommend it." Copywriter agent | home, labelled sample | 2026-12-10 |
| Sample sample morning 06:40 to 07:30 (Inbox, Travel, Calendar assistants), "Illustrative" | home | 2026-12-10 |
| Handoff sample Grok Bot / Claude / Dana at Acme, six steps, "Illustrative" | home | 2026-12-10 |
| Timetable sample: Close the quarter (Reconcile November invoices, Chase the signed renewal, Draft the board update), "Sample data" | home | 2026-12-10 |
| Number keys pick, J and K move; tick several or write your own | home | 2026-12-10 |
| Webhooks and a realtime stream; each answer delivered once; `task.input_answered` → `collect_answers()` | home | 2026-12-10 |
| Statuses inbox, backlog, todo, in_progress, done, dropped | docs/concepts | 2026-12-10 |
| Only a person can approve, achieve or abandon a goal | home; docs/concepts | 2026-12-10 |
| Options: guidance 2 to 5, up to 8 accepted | docs/decisions | 2026-12-10 |
| Agents: Claude Code, Cursor, VS Code, Claude, ChatGPT, Grok, Dots, Muse, Instinct; "Names and marks are their makers' trademarks, and no partnership is implied." | home | 2026-12-10 |
| Use cases: Personal assistants, Marketing teams, Software factories, Finance & operations, Founders & chiefs of staff, with their one-line descriptions | home; llms.txt | 2026-12-10 |
| Open source, MIT; self-hosting on Vercel with Neon Postgres | home footer; llms.txt | 2026-12-10 |
| Blog post titles (three) | home footer | 2026-12-10 |
| The five illustrations used are Phean's own files from phean.ai/marketing/ | home | 2026-12-10 |
| Concept copy (new): section heads "The ledger, written by agents", "Day", "Dusk", "Night", ledger column labels. No facts in them. | this score | 2026-12-10 |

No customer, number of users, quotation from a person or metric is used. None exists on the source page.

## 2. The idea

The one fact true here and of no rival: Phean is a ledger the agents write; a person appears in it only where a line waits on them (and the work is never finished: Sisyphean).

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The work is a hill the agents push → the page is the slope; everything climbs to your question at the top. | layout | "The page is a hillside; every section steps up it until you reach the question." | No, but it is the name drawn as a picture (literal check fails unless it is a behaviour) | 5 (table rows climbing: strained; phone: fails; footer: the bottom of the hill; button: the boulder) |
| B. Agents write the ledger; you only sign the lines that wait on you → the page is that ledger, and ember marks your call. | material | "Every section is a line an agent wrote: its status, who wrote it, where from. The only coloured lines are the ones waiting for you." | Linear or Asana: no, their people write the lines. An agent dashboard: no "waiting on you" ledger with a Sisyphean end | 9 (table: is the ledger; button: your call, ember; quotation: the Camus line set as a line no agent wrote; number: status counts; empty state: "nothing waits on you"; picture: dated plates in the ledger; break: a ruled line with a status; footer: the ledger's index; phone: lines stack status above entry; last screen: the next line, back in `inbox`) |
| C. Everything waits for your call → every section ends with a question you can answer with 1, 2 or 3. | behaviour | "Each section asks you something and you answer it with a number key." | Typeform, any quiz | 6 (strains on features, footer, pictures) |

Two-frame sketches made for: A and B (`sketches/A-hill.html`, `sketches/B-ledger.html`, captures beside them). Middle frame for both: the six-feature list, the dullest content on the page.
Chosen, and what it did with the middle frame: **B.** The feature list became six ledger lines with a status column and a "kept as" column that shows a real value from each feature (`proposed → active`, `Copywriter · Write · 30 days`); the last line is the only one in ember. A's middle frame turned the same list into a diagonal no one can read and that cannot survive the phone. From A, B borrows one thing: the scroll is one day on the hill, using Phean's own pictures in order (morning push, the capture, dusk at the desk, night, the empty hill).

## 3. The rules

- Shape: the ledger line. A hairline across the measure with three columns: status (mono, as the API spells it), the entry, and who wrote it and from where. Sections open on one.
- Behaviour: every entry carries its status and its author, and the statuses advance down the page: `inbox` at the top, `in_progress` in the middle, waiting at the peak, `done` near the end, and a new `inbox` line last.
- Limit: Bricolage Grotesque for display, Inter for text, the system mono only for states, tool names and commands. No cards, no icons, no logo belt, no gradient except inside Phean's own pictures, no shadows, no centred text except the silent beat.
- Signal (colour and its one meaning): ember means "your call": a line waiting on you, and the one button that makes a call. Nothing else is ember. Indigo is the hill: night ground, links.
- Voice, with one sentence in it: the ledger's voice: present tense, who did what, from where. "Copywriter agent asked 2 minutes ago. It waits on you."
- The one place the rules break: the peak. The waiting line stops being a line: it fills the screen on an ember ground, and the question is set at display size with its options as large keys you can press.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The headline is entry 1 of the ledger; under it three lines (done, in_progress, waiting on you, the last in ember); the morning picture on the right |
| Section headings | Each heading sits on a ledger line with its status: `inbox`, `in_progress`, `todo`, `done` |
| Break between sections | A hairline with the next section's status at its left: the line is the hand-over |
| List or table row | Is a ledger line: status · entry · author and source |
| Buttons and links | The primary button is an ember "call" with its number key (`1 Create a workspace`); secondary is a plain underlined link |
| Numbers and data | Only sample values, in mono, marked "Illustrative" or "Sample data" as the source marks them; counts written like the digest ("3 waiting on you, 1 late, 6 done") |
| Pictures | Phean's own illustrations, entered in the ledger as plates with a time of day: morning, noon, dusk, night |
| Quotations and proof | The Camus line is the only line in the ledger with no author column: no agent wrote it |
| Footer | The ledger's index: the same three columns, link groups as entries |
| Phone layout | Each line stacks: status on top in mono, entry below, author under it; the picture moves under the headline |
| Last screen | A fresh `inbox` line: "The next one is waiting", the same three-line ledger as the first screen with nothing waiting on you yet, and the call to connect |

## 4. The score

### The story

1. Once, you typed the work into a tracker so other people could read it back to you.
2. Every day now, agents read the email, the thread and the issue first, and write the tasks themselves: they capture, claim, hand off and finish.
3. Because of that, a whole fleet keeps one ledger: every task on one line, every goal approved by a person, memory shared.
4. Until the boulder reaches the top: the work is Sisyphean, and the agents stop only for the calls that are yours.
5. Until finally the call is in front of you, one question with its options and a recommendation, answered in one key, and the agent hears it in seconds.
6. Ever since, the next one is waiting, and that is fine, because it is not you pushing: connect your first agent.

Source sections cut or merged, and why:
- "Made for the agents you already run" (logo row) → merged into beat 3 as the author column and one line of names; no marks (the source's grey mark row is a logo belt).
- "Built for personal assistants" + "A fleet of agents needs one place to ask" + "Agents pass the work along" + "For every team that runs agents" → one beat (3, "the fleet"): the handoff as six lines, the sample morning as five, the five use cases as five. They were four sections saying "many agents, one place".
- "A fleet… four decision features" (decide in one click, back into the session, answers that arrive, a record) → moved into the peak, under the question.
- "Every task on one line" + "Built for agents first" (six features) → one beat (4, "the record").
- "Why Phean?" moved from second screen to the turn: the source spends its best story before it has shown what the product does.
- "Connect your first agent in three steps" + closing band → the ending.
- The product mock in the first screen (Decisions page, Activity, Tasks) → retired, replaced by the three ledger lines; the full decision is held back for the peak.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 (and the promise) | promise | Ledger introduced (rev. 1): headline, lede, call, then the four ledger lines inside the first screen: inbox, in_progress, waiting on you (ember), and the install command as the 'your move' line | the headline, with the waiting line as the focal point under it | the picture now runs the full height of the first screen on the right, so no dead cream rectangle; the quiet is the picture's sky | light + picture | open | medium | 1 | the paper continues into beat 2 |
| 2 | 1 → 2 | compare | The form you typed, struck through; four ledger lines agents wrote | the four agent-written lines | right third beside the struck form, below the heading | light | open → dense in the lines | close | 1 | shared hairline; status `in_progress` |
| 3 | 2 → 3 | show | (rev. 1) The ledger under load: a handoff in six lines, then **one day in the ledger**: the sample morning plus the six features, each as an example event at an example time, then five teams in one sentence | the day ledger | a wide left margin column under the heading (the noon picture sits there) | light (noon) | dense | medium | 1.75 | hairline |
| 4 | 3 | prove | (rev. 1) Every task on one line: one goal's timetable drawn in code, alone (the six-feature table is gone, merged into beat 3) | the timetable | below it, short | light, late afternoon tint | dense, close | close | 0.9 | hard cut to the turn |
| 5 | 4 | turn | Dusk: hard cut to the night picture full-bleed; "Why Phean? Because the work is Sisyphean." with three lines: agents push / you make the call / the next one is waiting | the picture (boulder at the top of the slope) | the picture's dark sky, upper left | dark (picture) | open | wide | 1.25 | the dark continues |
| 6 | 4 | (silent) | One line no agent wrote: the Camus sentence, alone | the sentence | the whole screen around it | dark indigo | silent | wide | 0.8 | an ember edge rises from the bottom: the peak arrives |
| 7 | 5 | decide | **Rule broken**: the waiting line fills the screen; the question at display size; options as large keys 1 2 3; "Sent to Copywriter agent · Undo"; under it the four facts of how decisions work; the dusk desk picture | the question | right of the question (the measure is held to 8 columns) | ember | open | close | 1.5 | the line closes: `done`, back to dark |
| 8 | 6 | return | (rev. 1) Night: 'The next one is waiting.' with the call, the command and the three steps beside it in one two-column screen; then the first screen's lines again, states moved on; then Phean's empty-hill picture shown plainly, full-bleed, as the last frame | the empty hill (last frame) | the hill's sky | dark (night) + picture | open | wide | 1.5 | the footer follows on the same ground |

Turn is beat: 5 (about 0.5 of the page): the hard cut from day paper to the night picture; the page shows the story behind the name.
Peak is beat: 7 (about 0.65 to 0.8 of the page): the only ember ground, the only full-screen line, the only display-size question.
Silent beat: 6, the Camus line, just before the peak.
First frame and last frame, as a pair: First: morning, the boulder pushed up the slope, ledger lines `done` / `in_progress` / waiting on you (ember), headline "AI agents do the tasks. You make the calls." Last: night, the same slope empty, the same three lines now `done` / `done` / `done` (your call made), one new `inbox` line "The next one is waiting", and the ember call: connect your first agent.

### Space

Grid: 12 columns, 1440 with 96px margins. Three vertical lines: the status column (x = 96), the entry column (x = 280), the author column (x = 1040). Everything hangs from one of them; the picture in beat 1 hangs from x = 760 and bleeds right.
Distance tiers: inside a unit 8 px / between ledger lines 0 (lines touch, a hairline between, 18 px padding) and between groups 48 px / between sections 192 to 240 px (beat edges also carry ground change).
Type stance: calm headline. Display 84 px (first screen and the peak question at 96 px), section heads 44 px, text 18 px, mono 13 px. Ratio about 4.7 : 1 at the top, larger at the peak.
First screen: figure the headline (left, columns 1 to 7); emptiness: the picture's upper sky and the band above the headline; order of seeing: headline, the boulder, the ember waiting line.

### Pictures

Medium and line: Phean's own soft clay illustrations, as published on phean.ai. None made.
Palette: theirs: lavender, violet, indigo night, one ember.
Crop and frame: full-bleed or bleeding off one edge; never in a card; each entered in the ledger with a time of day caption.
Never in them: added text, frames, shadows, tilt, or a second style. No generated picture (pictures.md: the subject already has an illustrated world, and its own files serve).

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | Two masses, headline and picture; but the lede and headline ran under the picture (picture 52vw from x 691) | Day frames 2 to 7 one texture (density 0.2 to 0.4, all paper); dark turn at 8, ember peak 10 and 11, night 12 and 13; ground changes 15 | Picture narrowed to 44vw, lede held to 480px; timetable rows made taller (a close view); the five use-case lines became one display-size sentence (an open beat inside the dense fleet) |
| 2 | Headline the figure, picture second, the ember waiting line third; consolidation 0.20 (the picture's sky is not counted as quiet) | Day half still reads as one ledger texture (frames 2, 4, 5, 7 interchangeable); density range 0.18 → 0.23; ground changes 14, most of them picture plates in the day half and the dusk/ember/night bands | Phone: fixed a grid blow-out (nowrap command widened the column); dusk picture moved under its text on the phone |
| 3 (after lint fixes) | unchanged | unchanged; 14 screens | Hallmark lint fixes only (spacing tokens, dash, middle dots, quotes, weights, skip link, copy button height) |
| 4 (revision 1) | Headline the figure, picture full height on the right, four ledger lines (waiting line in ember) inside the first screen; nav right side now visible; consolidation 0.17 (picture sky still not counted) | 13.4 screens; the separate features table is gone (old frame 7); day half is now handoff + one day ledger + timetable, density range 0.23 → 0.32, section height variation 0.40 → 0.48; last frame is the empty night hill, plainly visible; ground changes 14 | Critic's three changes, see Revision 1 |

Self-check (not fresh eyes; questions 2, 3, 6, 7 of critique.md answered by me, cold, from the strip):
- Reach: the ledger line is visibly at work in frames 1, 2, 4, 5, 7, 8, 11, 12, 13. Frames 6 (timetable) and 9 (Camus) are this subject's own but not in the motif.
- Figure: 1 headline; 3 the picture; 6 the timetable; 8 the picture; 9 the sentence; 10 the question; 12 "The next one is waiting." Frames 2, 4, 5, 7 have no single dominant: they are ledger text at even weight.
- Tempo: the turn (8) and peak (10) are findable without reading. Frames 4, 5 and 7 could be swapped without anyone noticing. That is the weakest stretch.
- Ending: frame 12 repeats frame 1's three ledger lines with the states moved on, on night ground; the pair shows when read, less so at strip size because frame 1's figure is the morning picture and frame 13's night picture is faint.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed | 1. Merge the features table into the day ledger as timestamped rows. 2. One figure on the first screen: fill the dead cream rectangle or bring the ledger rows up; delete 'entry 1'; picture on the phone's first screen. 3. Make the night picture legible and end on it; move steps, CTA and command up beside the heading; cut dead bands; Sign in on desktop. | Frame 10, the decision as a poster on orange with numbered options, and the ledger rows that echo it from frame 1 to 12 | See 'Revision 1' below |


### Revision 1 (after critic round 1)

Changes taken, in order:
1. **Features merged into the day.** The six features left their own table and became rows in one illustrative day ledger in beat 3, after the sample morning, each with an example time and an example event built only from Phean's own sample names (the goal "Launch the partner portal", "Copywriter agent, Write, 30 days", "Preference: invoices on the 1st", "3 waiting on you, 1 late, 6 done", `task.input_answered`). The group is labelled: times and events are examples; the features are real. Beat 4 is now the timetable alone.
2. **One figure on the first screen.** The picture runs the full first-screen height on the right, which removes the dead cream rectangle; the ledger lines (including the command as the 'your move' line) moved up into the first 900px; "entry 1" deleted. On the phone, a crop of the morning picture now opens the page above the headline. Of the critic's two options I did the second plus the fill, not the full-bleed picture behind the headline: a painted scene with the headline in the sky is what the old page did and what idea.md calls yesterday's move.
3. **Ending on the night picture.** The steps, call and command sit beside "The next one is waiting." in one screen; the tonight lines follow; the empty-hill picture is then shown plainly, full-bleed, as the last frame before the footer. Dead bands after the timetable and above the noon picture cut. Partly declined: "the boulder at rest" in the night picture. Phean has no such picture; making one would mean generating a sixth picture in their style, a second hand next to five real ones. The empty hill is Phean's own and the story's ending ("the boulder is done and vanishes", from their own hero description) fits it.

Also fixed from the faults list: desktop nav Sign in, GitHub and Get started were hidden under the picture (z-index); strike line kept inside the form; "Recommended" set larger; phone command wraps instead of clipping.
Protected: the peak (beat 7) is unchanged.