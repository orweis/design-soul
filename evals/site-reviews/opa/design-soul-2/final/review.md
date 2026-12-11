# Review: Open Policy Agent home page (unofficial redesign)

Strip frames: 1 hero (village under mountains), 2 "Run your first Rego policy!" on dark, 3 KubeCon note + CNCF heading + logo grid, 4 three benefits beside a runestone picture, then "Context-aware, Expressive, Fast, Portable", 5 tabbed API example with policy/input/output, 6 longhouse interior with three cards, 7 footer.

1. **The idea.** With frame 1 covered: OPA as a Norse settlement, the helmet mascot's world made real, where policy is the law of the village, carved on stones and kept in the longhouse. Mostly it is a world for the mascot; the link to "policy" is carried by one picture (the runestones in frame 4), not argued by the layout.

2. **Reach.** The idea is at work in frames 1, 4 (runestone path beside Audit & Compliance) and 6 (inside the longhouse, door opening onto the mountains). Frames 2, 3 and 5 could be lifted onto any developer-tool site unchanged: a code pair on dark, a ruled logo grid, a tabbed code example.

3. **Figure.** In the squint the figure is the oversized helmet plus the two-line headline as a left column; the big mountain is a near rival, so the first screen has two weights, not one. Later frames: 2 one (the code pair); 3 several of equal weight (sixteen logos in boxes, and the large heading); 4 one (the picture) but it bleeds off the right edge while the text sits in a column; 5 several (policy, input, output panels and the tabs); 6 one (the longhouse with cards); 7 none, quiet.

4. **Emptiness.** On the first screen the empty space is the dark sky above the headline and between helmet and mountain: one shape, well used. Frame 7 is allowed to be quiet. Gaps that frame nothing: the dark band under the Rego pair before the light section (frame 2 bottom), the empty right half beside the KubeCon note and the CNCF heading (frame 3 top), and the blank area under the policy panel in frame 5, where the left column stops ~80px above the output box and the "Open in OPA Playground" link floats in space.

5. **Grouping.** The logo grid (frame 3) uses full cell rules where even spacing would do; the logos are not equals at their sizes (Bloomberg, BNY, Intuit shout; bankdata and zalando whisper). The KubeCon note is a bordered box sitting alone. In frame 6 the three cards are not equals in build: the Playground card has the helmet icon and the other two don't, so the Slack card's heading starts higher and its box runs deeper than its neighbours. Worst frame for left edges is 5: page margin, tab label inset, code text inset, the right column's code inset and the output box: four or five.

6. **Tempo.** Dark, dark, light, light, light, dark, dark. The turn is frame 4, where the picture reappears in daylight; the peak is frame 6, the longhouse. Frames 3 and 5 are interchangeable light sections of content in boxes, and frame 2 and 5 both say "here is Rego code" with the same build, so the middle repeats itself.

7. **The ending.** Frame 1 is the village from outside at dusk; frame 6 is inside the hall with the door opening on the same mountains. That answers the first at the same weight, a real bookend. It is slightly undercut because the three cards are generic link tiles and the footer then repeats the helmet a third time.

8. **Pictures.** The thing itself, the product working, is shown only as static code; the old page's running Evaluate and its maintainer video (a real person) are gone. The made pictures are by one hand: flat, faceted, dusk palette with amber windows and red-and-grey shields. Each shows something particular (village, rune path with tally marks, hall), not stickers. Text sits on a busy picture in frame 6 (cards over beams and shields, rescued by dark backing) and on the phone, where the description's left edge runs over the mountain slope ("for", "audit"). Generated-image traits: the hall is a mirror-symmetric render with shields repeated like wallpaper; the runestones have meaningless tally strokes rather than runes; no stray letters seen.

9. **The mark of a person.** The runestone path beside "Audit & Compliance": decisions kept as carved records you can walk back along is a real reading of what OPA's decision logs are for. The shields on the hall walls echo the helmet's split grey. That is someone who knows the mascot, and knows audit.

10. **Faults.** Rego pair in frame 2 repeats "Open in the Rego Playground to see the full example" as a code comment and again as the link directly below. No Evaluate button: the examples look runnable and aren't. Frame 6 middle card misaligned as above. Frame 4 picture bleeds off the right edge while every other block keeps the margin. The hero helmet duplicates the header logo at large size. On the phone: header is one row (logo + Menu), the main links sit behind Menu and are reachable, the first screen says what OPA is and has both buttons; the survey banner takes two lines and the description overlaps the mountain. No maker's notes to self seen. Search and Ask AI from the old header are gone.

11. **Seen before.** Dark flat-illustration hero with a big serif headline, short paragraph and an amber/outline button pair: the Firewatch-style "illustrated dusk landscape" landing page many dev tools and games have used. The ruled logo wall and the tabbed code demo are this year's docs-site template. The Norse world is the page's own; the layout under it is not.

12. **Against the old page.** The old page had the product working in the first screen: a live Rego editor with Evaluate, Edit and query, and interactive examples ("use the Evaluate button") further down, plus a talk video with a maintainer's face, plus Search and Ask AI in the header. This one lost all three. A regular visitor would know where they are: same nav, same copy, same order, same logos and helmet. This one looks far more like one person cared about it, and it is the one you'd remember tomorrow; the old one is a stock docs-template home with clip-art icons (gear, lightning, magnifier).

## Three changes, in order of effect

1. Put the live Rego example back into the first screen: set the payments policy with a working Evaluate button and its `allow: true` result as a panel on the dark sky to the right of the headline, drop the oversized hero helmet (the header already carries it), and delete frame 2 as a separate section.
2. Draw frames 3 and 5 into the world: hang the adopter logos as a single unruled row of optically equal marks along the bottom edge of the frame-4 picture (no cell rules, KubeCon note moved into the top banner slot after the survey), and restore Evaluate in the frame 5 example with input stacked over output in one right column so both columns end on the same line.
3. Rebuild the frame 6 cards as three equal tiles with the same icon slot, the same heading line and the same bottom, and give frame 4 back the real "OPA Introduction" maintainer video from the old page, framed in the runestone picture's margin instead of bleeding off the edge.

## One thing to protect

The illustration family, above all the bookend from village outside (frame 1) to inside the longhouse looking back at the mountains (frame 6), and the runestone path beside Audit & Compliance.

## One word

**composed**

## Scores

| | |
|---|---|
| Idea | 7 |
| Reach | 5 |
| Space | 5 |
| Grouping | 5 |
| Tempo | 5 |
| Ending | 7 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 6 |

## Old vs new

**Better.** Much stronger identity, sequence and craft than the old page, held back from "much better" by losing the live Evaluate, the maintainer video and search, and by a middle (frames 2, 3, 5) that is still the generic template.
