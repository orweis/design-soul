# Phean home page, redesign: critic round 1

## Answers

**1. The idea.** The page is one working day in the ledger. Each section is a time of day (Morning, Noon, Afternoon, Dusk, Night) and a row status (inbox, in_progress, waiting on you), so the page reads as a log of agents pushing the boulder while you make the calls. That is an idea, not just a style. The Sisyphus clay figures carry the myth, and the ledger rows carry the product.

**2. Reach.** You can see the idea working in frames 1 and 2 (the hero ledger with the orange "waiting on you" rule), 3 and 4 (the handoff log and the timestamped 06:40 to 07:30 morning), 6 (the timetable with its "now" line), 8 and 9 (dusk, the 01/02/03 boulder steps, Camus), 10 (the decision itself, set huge in orange), and 12 (the same three rows "tonight"). Frame 5 (the underlined list of teams and the agent names) could go on any site unchanged. So could frame 7 (the features table): it is drawn as ledger rows, but nothing in it is about the day. It is a spec sheet with a status-style label column. Frame 13's three steps are generic too.

**3. Figure.** In the squint, the headline block wins, and the illustration pulls almost as hard from the right edge. That makes two figures, not one. The ledger rows below the fold are not in the squint at all. Later frames: 2 has none (two half-columns of equal weight); 3 has the illustration; 4 has none (a table); 5 has the team headline; 6 has the timetable; 7 has none; 8 has the boulder; 9 has the Camus line; 10 has the question; 11 is split between the list and the picture; 12 has "The next one is waiting."; 13 has none.

**4. Emptiness.** On the first screen, the empty space is the cream band under the illustration (x 806 to 1440, y 640 to 900) plus the gutter to the left of the headline, where the stray "entry 1" label sits. These are two shapes, and the lower-right one looks like a leftover from where the picture stops, not a choice. Frame 9 (the Camus line on flat navy) is the one frame allowed to be truly quiet, and it works. The gap above the illustration in frame 3, and the grey band after the features in frame 7, are empty without purpose.

**5. Grouping.** Rules do almost all of the grouping. Every list in frames 1, 3, 4, 7, 8, 11, 12 and 13 is a run of full-width hairlines at about 60 px spacing, so the rules stop meaning anything. The six features in frame 7 are not equals: "Goals people approve" and "access" are the product's spine, while "views" and "webhooks" are plumbing, yet each gets one identical row. In frame 13, the three steps sit in ruled rows and then repeat the CTA and the command from the hero. Worst frame: frame 2 to 3, with left edges at 0 (the bleeding picture), 96, 280, 376 (the form fields), 723, 752 (the heading), 853 and 1178. That is about eight.

**6. Tempo.** Yes, the page moves. The colour arc runs cream, then lilac-grey, then navy, then orange, then navy, and it follows the day. The turn is frame 8, where the background goes to dusk and the boulder returns. The peak is frame 10, the huge orange "Which subject line goes out on Monday?". Frames 3, 4 and 7 can be swapped for each other: three ruled tables with a mono label column, one after another apart from the timetable.

**7. The ending.** Yes, the end answers the start. Frame 12 brings back the hero's three rows: Captured 9 tasks is now done, Paginate is still in progress, and the subject line is "Still yours to call." Frame 1 is morning on the hill, and frame 13 is "Night, the hill empty". The ending lands on the rows, though, not on the picture. In frame 13 the empty-hill illustration is so faint that it reads as a purple gradient, so the caption promises an image the eye never gets.

**8. Pictures.** One hand made them all: the clay figures, lilac and orange, with soft light, and every one is captioned with its time of day. The hero and dusk boulder images show something particular. The dusk table (frame 11) is the best: one person at a table, agents queuing up the path with lit cards, which is the product drawn exactly. The noon picture (frame 3, envelopes drifting to a glowing stack) is closer to a sticker for "integration". In frame 8 the 01 to 03 list runs onto the hill slope, and its body text crosses the orange ridge. I found no generated-image faults (no stray letters, no warped hands).

**9. The mark of a person.** Three details: the "1" key badge inside the Create a workspace button, which echoes "Press 1, 2 or 3"; the 07:05 Boston train choice, "so your 8:30 call stays put"; and the aisle seat recalled from what you told the calendar assistant. Someone who uses agents daily wrote these. The Camus line is the signature.

**10. Faults.**
- Mobile: the hero illustration is gone from the first screen, so the phone gets a text-only page.
- Mobile: the command field cuts off mid-word ("http p") with no fade or scroll cue.
- Desktop nav: there is no Sign in, GitHub or Get started on desktop, although mobile has "Get started". A returning user has no way in.
- Hero: "entry 1" in the left gutter means nothing to a visitor.
- Frame 2: the strike-through line on the "Before" form starts outside the form and cuts through the "Due date" label. It reads as a rendering glitch.
- Frame 10: the option boxes leave the right 40% of the orange panel empty, and "Recommended" is set at caption size.
- The page appears to end mid-footer at the capture limit.

**11. Against the old page.** The old page lost its product screenshots: the decision card in the hero, the four-agents-to-one-inbox diagram, and the logo row with real marks. A regular visitor would still know where they are, because the headline, the colours, the boulder and the command are all kept. The new page looks far more like one person cared: the old one was a stack of SaaS cards with an empty dark box in frame 7. The new one I would remember tomorrow for "We imagine him delegating" and the orange question. What it gave up is proof that the product exists as a UI.

## Three changes, in order of effect

1. **Merge frames 4 and 7 into one "the day so far" ledger.** Fold the six features into the morning log as timestamped rows (goal approved at 09:12, digest at 07:00, access revoked at 16:40), and cut the separate features table. This removes the run of three interchangeable tables, and it lets the day carry the features instead of a spec sheet.
2. **Give the first screen one figure.** Either run the illustration full-bleed behind and below the headline so it fills the dead cream rectangle under it, or bring the hero ledger rows up into the first 900 px with the orange waiting row as the figure. Delete "entry 1". Put the illustration (or a crop of it) on the phone's first screen.
3. **Make the night picture legible and end on it.** Give frame 13 a visible empty hill with the boulder at rest. Move the three steps and the duplicated CTA and command up beside "The next one is waiting." Cut the grey dead band after frame 7 and the empty space above the noon picture in frame 3. Also add Sign in to the desktop nav.

## One thing to protect

Frame 10: the decision request set as a poster on orange, "Which subject line goes out on Monday?", with the numbered options. Together with the ledger rows that echo it from frame 1 to frame 12, it is the page.

## One word

composed

## Scores

- Idea: 8
- Reach of the idea down the page: 7
- Use of empty space: 6
- Grouping: 5
- Tempo: 7
- Ending: 7
- Pictures: 7
- Finish: 6
- Overall: 7

## Against the old page

The new page is **better**: it has a real idea and a day-long arc where the old one was a card stack. It loses the product UI and the desktop sign-in, and its mobile first screen is weaker.
