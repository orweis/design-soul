# Fresh eyes, round 1: OpenFGA home page (redesign)

## Answers

**1. The idea.** The page asks one real authorization question ("Can user:anne view document:roadmap?") and then answers it step by step: model, tuples, check, `allowed: true`. That is an idea, not a style.

**2. Reach.** The idea is visibly at work in frames 1, 2, 3, 4, 5 and 6. Frame 6 is good because it asks the same question over HTTP and adds bob's `false`. It fades in frame 7. "Built in the open", the two link columns and the adopter table could be lifted onto any open-source site unchanged; the `org:` prefix is the only trace of the idea. Frames 8 and 9 bring the motif back as a fully lit grid, but that grid is decoration, not the answer.

**3. Figure.** In the squint, the headline block is the figure. The two lit nodes in the grey grid are the only other bright marks, and they pull the eye off to the right while saying nothing: they are not labelled, and no path joins them. Later frames: frame 2 has one dominant thing (the model with its highlighted lines). Frame 3: the tuple table, but it is weak, a lot of grey on grey. Frame 4: one dominant thing, the lit path. Frame 5: one, the green slab. Frame 6: two things of equal weight, the heading and the two JSON responses. Frame 7: none; it has a paragraph, eight links and a 21-cell table, all at the same weight. Frames 8 and 9: one, the lattice, but it is louder than the heading it sits next to.

**4. Emptiness.** On the first screen the empty space is one clean shape, the dark band under the buttons that runs into the grid's quiet left half. That works. Further down, the emptiness is scattered and accidental: the right half of frame 2 beside "Most apps answer…", a dead gap of about 250 px between the tuple caption and the centered question (frames 3 and 4), and a gap of about 400 px between the adopter table and "Ask it on your own machine" (frames 7 and 8). The quiet frame is frame 4's centered question, but it gets its quiet by repeating the hero in a weaker, generic form ("user U… relation R… object O").

**5. Grouping.** Rules do work that distance could do in two places: under every row of the 21-name adopter table (frame 7), and above and below the docker command (frame 8), where the rules end before the "Copy" pill, so the pill floats outside its own group. The three numbered captions under the drawing in frame 4 are set as equals across three columns. They are equals as steps, but the third (the inference "editor implies viewer") is the point and is given no more weight than the others. The worst frame is frame 7: the rail at about 120, the text at 184, the link column at 769, the link column at 1097, and the table columns at 581 and 979, which makes six left edges. Frame 4 is close behind, with a full-bleed grid starting at 36, a centered heading, and text at 184, 592 and 1000.

**6. Tempo.** The strip moves. The turn is frame 4, where the check is drawn as a lit path through the grid. The peak is frame 5, `allowed: true` on a full-width green slab. After the peak the tempo goes flat. Frames 2, 3 and 6 are the same layout (rail dot, heading on the left, code or table on the right) and could swap places visually. Frame 7 is a slow list, and the page is twice the length of the old one, mostly because of the empty gaps.

**7. The ending.** First and last side by side: frame 1 is a grey grid with two lit nodes, and frame 9 is the same grid fully lit and wired. So the ending echoes the opening in its form, and the rail also ends in a dot there. But it does not answer it. The lit lattice is random wiring, with no anne, no roadmap and no path. The page asked a particular question and ends on "everything is connected", which is a generic tech image.

**8. Pictures.** All the pictures are made by one hand: one dot grid, one green, one stroke. The frame 4 path is particular: it is labelled, and it matches the model and the tuples. The hero grid and the closing lattice are stickers. The grey link stubs in the hero are scattered at random, and the closing lattice is a pattern. No text sits on a busy picture. Two problems in the frame 4 path: the "member" label floats below its segment instead of on it, and "editor" sits jammed against the line where the path turns down. The path's mountain shape (up to team:product, then down) is arbitrary rather than meaningful. No generated-image faults.

**9. The mark of a person.** Several. `team:product#member` written as a userset in the tuple table; the highlighted `define editor: [user, team#member] or owner` line in the model; the third step, "editor implies viewer, so the path is complete"; bob getting a red `{"allowed": false}` for the same question; the adopters written as `org:` objects. These are things only someone who knows ReBAC would put there.

**10. Faults.**
- Desktop: the "Copy" pill sits outside the ruled code block (frame 8). The path labels collide or float, as described in question 8.
- The nav star count "GitHub ★ 6,267 (10 Dec 2026)" is set in a second, smaller mono face. It reads like a debug annotation, not navigation.
- Both hero buttons carry a dot bullet inside the pill, which reads like a radio button.
- Phone: there is no menu. The nav wraps into three loose rows: logo, a right-aligned lone star-count line, then the links. Twitter and CNCF Slack have dropped off the first screen.
- Phone: the hero text is indented to about 105 px while the logo and links sit at 40, which gives two left edges.
- Phone: the decorative grid follows the buttons and is cropped at the right edge, so the figure is no longer a figure.

**11. Against the old page.** The old page had the following, which this one has lost:
- the logo strip: real adopter logos, now plain text names;
- the "Ask AI" button;
- the big OpenFGA wordmark;
- a short page, under 4,000 px;
- the docker quick start in the second screen, which is now at the very bottom.

A regular visitor would know where they are, because the nav, the copy and the buttons are unchanged and the green is the same. The new page looks far more like one person cared: it teaches the product in its own notation. The old one is a generic dark SaaS template, with a gradient dot grid and four icon-card features. This one is the one I would remember tomorrow, because of the green `allowed: true` slab.

## Three changes, in order of effect

1. **Make the ending the answer.** In frame 9, redraw the closing lattice as the frame 4 grid with the anne → team:product → roadmap path lit and labelled, and add bob's path stopping dead in red. In the hero, label the two lit nodes `user:anne` and `document:roadmap`, so that the first frame poses the exact question the last frame shows solved.
2. **Cut the generic interlude.** Delete the centered "Does user U have relation R with object O?" block and the empty bands around it (frames 3 and 4). Let `Check (user:anne, viewer, document:roadmap)` follow the tuple table directly, and keep the left rail unbroken through the drawing.
3. **Compress frame 7 and the gap after it.** Fold the two link columns into one list under the paragraph. Set the adopters as a dense, rule-free run of `org:` tokens (wrapped text, or three tight unruled columns at half the row height). Remove the roughly 400 px gap before "Ask it on your own machine". Aim for a page about a third shorter.

## One thing to protect

The turn and the peak: the lit path through the dot grid in frame 4 landing on the full-width green `allowed: true` slab in frame 5.

## One word

composed

## Scores

| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 5 |
| Pictures | 6 |
| Finish | 6 |
| **Overall** | **7** |

## Against the old page

This one is better: clearly more particular and more memorable. It is held back from "much better" by the generic frame 7, a closing picture that does not answer the question, the loss of the logo strip, and a phone header that falls apart.
