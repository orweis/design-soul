# Round 1: Permit.io home page (redesign)

Frames are numbered as in `strip.png`.

## 1. The idea
The page asks one question ("Can this identity perform this action on this resource, right now?") at every gate and shows one decision record, about Dana's invoice, coming back as ALLOW and then as DENY. It is a real idea, not only a style. The dog-and-gate pictures are a separate idea about a mascot, and they sit beside the argument rather than inside it.

## 2. Reach
The idea is visibly at work in frames 1 (the question under the hero, with the check bar), 2 (the same check written in the handler and then asked of Permit), 3 (five steps and the ALLOW record), 6 (four enforcement points, each asking its own question, each with a bar), 9 and 10 (the injection line, the DENY record, the orange break), and 13 (the question again, ALLOW, then the page's two-line decision log).
Frames 4 (RBAC/ABAC/ReBAC plus a screenshot), 7 (factory, four numbered features), 11 (personas, then Monitor/Detect/Recommend) and 12 (stats plus a quote) could be lifted onto any developer-tools site unchanged. Frame 11 reaches for the idea with its `may:` lines, but only as small print.

## 3. Figure
In the squint, the one figure of the first screen is the dog's face. The headline is a clear second, so the split mostly holds.
- Frame 2: the purple code block wins.
- Frame 3: none. The five steps are equals and the ALLOW table sits under a bar.
- Frame 4: the screenshot, weakly.
- Frame 6: two of equal weight, the headline and the gate picture, and then four rows below them.
- Frame 7: the picture.
- Frame 8: the dog with the magnifier.
- Frame 9: the line of type.
- Frame 10: the orange headline.
- Frame 11: none, two lists of equal weight.
- Frame 12: "5.6ms".
- Frame 13: the gate.

## 4. Emptiness
On the first screen the empty space is scattered. There is a slot below "See how", a band between the CTAs and the question, and an 80px dark strip under the bar where the photo hangs on alone. It is not one shape.
Frame 9 is allowed to be quiet, and it earns it.
Several gaps frame nothing and read as columns that failed to load:
- the left column under the copy in frame 2 (about 450px of nothing beside the code);
- the left column under "Read the blueprint" in frame 7;
- the whole left column under "Developers first" in frame 11;
- the left half of the quote in frame 12, plus the hole between the quote and its attribution.

## 5. Grouping
The thick lavender bars under the hero and under each of the four enforcement rows (frame 6) are doing a rule's job, and loudly. The purple segment is the meaning. The pale 6px rail it rides on is just a separator, brighter than the text.
Background bands change four times in frames 2 to 5 (pale, lilac, pale, dark) where distance would do.
The five steps in frame 3 are set as equals, but the policy decision point is the subject (it only gets a purple label). In frame 11, Monitor/Detect/Recommend is a different kind of thing hung under the personas with a hairline.
The worst frame for edges is the page as a whole. The right-hand column starts at a different x almost every time: about 555, 603, 655, 660, 669, 856 and 878px at 1440 width (screenshot, decision table, gate image/deny copy, quote, code, stats, closing copy). Within frame 6 alone there are five left edges: label, question, mono check, image and full-bleed bar.

## 6. Tempo
It moves. Frames 2 to 5 are pale and explanatory. The turn is frame 6, where the page goes dark and the question is asked four times. The peak is frames 9 and 10: one quiet line, the DENY record, a full-width orange rule and the orange headline.
After the peak, frames 11 and 12 slacken into lists and stats. Frames 7 and 8 are interchangeable: each is headline + AI picture + list, both about agents.

## 7. The ending
Frame 13 answers frame 1 at the same weight. It asks the same question, gives the answer (ALLOW), shows the same dog now from behind and going through a gate, and repeats the same bar. The two-line decision log under it is a good coda, not a note above the footer. This is the strongest pairing on the page.

## 8. Pictures
The product itself is shown once, as the policy editor in frame 4. It is small, its text is unreadable at this size, and the sidebar is clipped at the bottom ("FoAz Proxy" cut off). The code in frame 2 and the decision records in frames 3 and 10 do more to show the product than the screenshot does.
The made pictures are not by one hand:
- a photoreal dog on a mountain (frame 1);
- neon cyberpunk gates (frame 6);
- a storybook workshop of chibi glowing ghosts (frame 7);
- a near-photoreal dog with a magnifier and "IDENTITY CARD" (frame 8);
- a fantasy rune portal (frame 13).
Only frame 6 shows something particular: gates labelled AI Agent Intent, API Gateway and Database Security. Even that one shows three gates for the four points listed under it. The rest are mascot stickers.
No page text sits on a busy picture.
Generated-image faults: the frame 13 portal is ringed with garbled pseudo-letters ("SYMJTH", "FYYRANT" and similar), and its right edge has an orange neon tube that runs off-frame.

## 9. The mark of a person
The decision records were written by someone who knows the subject:
- "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit";
- the deny reason, "approve is outside the intent dana delegated";
- the closing "Decision log for this page's two examples", which ties both records together.
The `may:` lines in frame 11 are the same hand.

## 10. Faults
- **Hero bar (frame 1).** The bar cuts across the photo through the dog's legs, and then the photo carries on about 70px below it while the left panel is flat. It looks like a misaligned image. A light bar with a moving purple segment also reads as a carousel or video progress indicator. The same thing happens in frame 13.
- **Frame 6 contradicts frame 10.** All four rows say "policy check: allow", but the deny in frame 10 is "decided by MCP gateway", which is the first of those four rows.
- **Frame 3.** The ALLOW chip floats far to the right of the table it labels.
- **Phone, announcement bar.** It shows "New" and "Learn more" with no message between them, so it reads as missing text.
- **Phone, first screen.** The header is one row (logo, Book a demo, Menu), and every main link is behind Menu. The dog takes about 60% of the first screen, the headline only starts near the bottom, and no button is visible.
- **Maker's notes.** None that read as notes to self. "Decision log for this page's two examples" is on the edge, but it works.

## 11. Seen before
The layout is a split hero (big geometric grotesk headline on the left, square photo on the right) on deep navy with a violet primary button, a big stat with a small unit, mono decision tables, and a labelled-rows comparison. That is the current developer-infrastructure template (Vercel, Linear, Resend and their imitators). The typeface is the familiar Manrope-style geometric sans. What is not template is the allow/deny thread and the orange DENY break.

## 12. Against the old page
**What the old page had that this one lost:**
- the full-bleed story world behind the dog (castle, mills, ship), which made the mascot feel like a place;
- orange as a brand accent (it was the "Book a demo" button);
- the large readable "Banker / Loan" policy toggle, which showed the product more plainly than the new screenshot;
- step icons.

**Would a regular visitor know where they are?** Yes. The dog, the headline, the nav and the purple are all kept.

**Which looks cared for, and which would you remember?** The new page looks more like one person cared about it. The old one was a pile of glowing cards, pills and seven pictures in competing styles. The new one has a thread that runs from ALLOW to DENY and back to ALLOW. Tomorrow I would remember the old hero's scenery and the new page's orange DENY break, and the new page's argument rather than the old page's.

## Verdict

**Three changes, in order of effect**

1. **Make the bar mean only "the check".**
   - Drop the pale 6px rail and keep the purple segment as a hairline on the dark ground.
   - End the hero bar exactly at the photo's bottom edge, so it no longer slices the dog or leaves photo hanging below it. Do the same in frame 13.
   - In the four rows of frame 6, let the segment step left to right row by row, as it nearly does now.
   - Set the MCP gateway row to `policy check: deny` in the orange it uses in frame 10. The page's own deny record says that is where the deny happened, so frames 6 and 10 become one story.

2. **Put every second column on one line, and close the dead left columns.**
   - Start the code, decision tables, screenshot, deny copy, quote, stats and closing copy all on the same edge. The policy editor's edge (about 555px at 1440) would do.
   - Make the section titles in frames 2, 7 and 11 stick while their right-hand lists scroll past, so the empty left columns hold the title instead of nothing.
   - Hang the quote in frame 12 on that same edge, directly under the stats.

3. **Make the pictures one hand, and give the two agent frames one picture between them.**
   - Merge frames 7 and 8 into one agents section, keep the magnifier dog, and drop the storybook ghost workshop, which is a second style.
   - Remove the garbled runes and the stray neon tube from the closing portal, keeping the gate shape plain.
   - If a picture is redrawn, redraw the frame 6 gates as four gates named like the four rows (MCP gateway, API gateway, application, database). It is the only picture that carries the argument. No new fact is needed: the names are already on the page.

**One thing to protect:** the decision-record thread. That is Dana's invoice: ALLOW in frame 3, DENY with "outside the intent dana delegated" in frame 10, then the two-line log at the very end, closed by the orange rule and "Denied at the gateway, with the reason."

**One word:** composed. It has an idea, a sequence and an ending that answers the opening. Its space is still the weakest of the three.

## Scores

| | Score |
|---|---|
| Idea | 7 |
| Reach of the idea down the page | 6 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 8 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **6** |

**Old vs new:** the new page is better.
