# Phean home page, round 3: summary

Status: **one fresh-eyes round run** (critic round 1: *composed*), revised once. Draft captures kept in `design-soul-3/draft/`.

## The idea

Agents write the ledger; you only sign the lines that wait on you. So the page is that ledger, kept for one day on Phean's hill, morning to night, and the ember mark means "your call".

Rules
- Shape: the ledger line: a hairline with three columns, status (mono, as the API spells it), entry, who wrote it and from where.
- Behaviour: every entry carries its status and author; the statuses advance down the page (`inbox` → `in_progress` → waiting on you → `done`, then a new `inbox`).
- Limit: Bricolage Grotesque and Inter (Phean's own), system mono for states and commands only; no cards, icons, logo belt, shadows; no gradient outside Phean's own pictures.
- Signal: ember means "your call" (a line waiting on you, and the one button that makes a call). Indigo is the hill.
- Voice: the ledger's: present tense, who did what, from where.

## The story

1. Once, you typed the work into a tracker so other people could read it back to you.
2. Every day now, agents read the email, the thread and the issue first and write the tasks themselves.
3. Because of that, a whole fleet keeps one ledger: every task on one line, goals a person approves, memory shared.
4. Until the boulder reaches the top: the work is Sisyphean, and the agents stop only for the calls that are yours.
5. Until finally the call is in front of you: one question, its options, a recommendation, answered with one key.
6. Ever since, the next one is waiting, and that is fine, because it is not you pushing.

Turn: beat 5, "Why Phean? Because the work is Sisyphean." (strip frame 8, about 0.55 down): hard cut from day paper to Phean's night picture. Silent beat: the Camus line alone (frame 9). Peak: beat 7 (frames 10 and 11, about 0.7 down): the waiting line from the first screen fills the screen on an ember ground; the question is set at display size and the options are keys that work (1, 2, 3, Undo). Ending: night, "The next one is waiting.", the first screen's three ledger lines again with their states moved on; if the visitor answered at the peak, the waiting line now reads `done` with their pick.

## Kept, cut, merged

Kept: the mark (Phean's own SVG paths), the headline and lede word for word, the install command in the first screen, Phean's clay illustrations (five, in time order), the decision card (amplified into the peak), the Sisyphus story and Camus line (amplified into the turn and silent beat), ember and indigo, both typefaces, the flipped form, the handoff story, the sample morning, the agent names, the timetable (redrawn in code), the six features, three steps, the footer's links, the MIT line.

Cut or merged:
- Four sections that all said "many agents, one place" (personal assistants, fleet, handoffs, use cases) → one fleet beat of ledger groups.
- The five use-case tabs → one display-size sentence of five links (their one-line descriptions are gone from this page).
- The agent logo row → names in text, no marks.
- The product mock in the first screen → three ledger lines; the full decision is held back for the peak.
- "Why Phean?" moved from screen 2 to the turn.
- The theme switcher (Dusk, Ledger, Ink, Console; light, dark) → retired; the page runs through Phean's palettes by scroll instead. A lost control; judge it as one.

## Fresh eyes and revision

Critic's word: **composed**. Protect: the decision set as a poster on orange (frame 10) and the ledger rows that echo it from frame 1 to frame 12. The peak was not touched.

1. *Merge the features table into the day ledger as timestamped rows.* Done. The six features are now rows in "One day in the ledger", after the sample morning. Each row has an example time and an example event built only from Phean's own sample names, and the group is labelled as illustrative ("the times and events are examples; every feature named is real"). The separate table is cut, and beat 4 is the timetable alone.
2. *One figure on the first screen; delete "entry 1"; picture on the phone's first screen.* Done. The picture runs the full first-screen height, which fills the dead cream rectangle. The four ledger lines, with the command as "your move", sit inside the first 900px. "entry 1" is gone, and the phone now opens on a crop of the morning picture. I declined the critic's other option (picture full-bleed behind the headline): that is the old page's composition and the "yesterday's move" idea.md warns about.
3. *Make the night picture legible and end on it; move the steps, CTA and command up; cut dead bands; Sign in on desktop.* Done, except "the boulder at rest". Phean has no such picture, and generating one would add a second hand beside five real pictures. The empty hill is theirs, and their own hero text ends with the boulder vanishing. Sign in, GitHub and Get started were in the nav but hidden under the picture. That was a stacking bug, now fixed.

Also fixed: the strike line stays inside the form, "Recommended" is larger, and the phone command wraps.
Not fixed: in the dusk frame the 01 to 03 list still crosses the glowing ridge of the hill.

## Pictures

All five are Phean's own files from phean.ai/marketing/ (hero-light, capture, hero-dark, decisions, cta-band). None generated, none redrawn.

## Builder

Hallmark 2.0.0, custom route (stamp at the top of `after3/style.css`). Lint, last run (after revision): **1 FAIL, 9 REFLEX, 7 WARN**, with FAIL 58 now on the day ledger (247 words on one screen) (first run: 21 FAIL, 26 REFLEX, 9 WARN). Remaining, dismissed with reasons:
- FAIL 58: 228 words on one screen (the six-feature ledger): Phean's own descriptions set as the ledger.
- REFLEX 39b: peak option keys 76px tall: the peak is where the rules break.
- REFLEX 38iii: indigo second line of the headline is carried from phean.ai (Keep).
- REFLEX 59: one 90px section gap (silent beat into the peak; the ground change carries it).
- REFLEX 26b (no disabled controls exist), 24b (a few off-scale values), 49b (long footer blog links wrap on phone).
- WARN: 1,745 words vs 450 budget, nine-word h1, 35-word lede (owner's sentences kept), six-group footer.

## look.js, final

After revision: 13.4 screens, 9 sections; density range 0.32; section height variation 0.48; consolidation 0.17, largest quiet rectangle 0.11 (the quiet area is the picture's sky, which the script does not count; checked by eye); display:body 4.7 (calm headline, as scored); density range 0.23; section height variation 0.40; ground changes 14 (above the 0 to 5 reference: real grounds are paper, dusk, ember, night; the rest are picture plates); 0 boxes in the first two screens; left edges 1 to 3; phone overflow 0.

## Not checked, unsure

- Only one critic round; the revision has not been seen by fresh eyes.
- The day ledger's times and events are examples I wrote from Phean's sample names; they are labelled, but a reader may still take them as product behaviour at those times.
- The day half (strip frames 2, 4, 5, 7) reads as one ledger texture; frames 4, 5, 7 are swappable.
- Full-page captures stop at 12,000px; the footer is not in `after3-full.png` or the strip.
- Contrast judged by eye and from tokens, not measured. Keyboard use of the peak checked by reading code, not by a person.
- look.js does not load lazy pictures in full-page phone captures; checked separately: they load.
- All sample data is Phean's own illustrative content, labelled on the page. No number, customer or quotation invented.
- Fonts from Google Fonts; Phean self-hosts the same two faces.
