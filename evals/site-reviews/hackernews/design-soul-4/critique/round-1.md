# Round 1: Hacker News front page (redesign concept)

I looked at fold, full (in two crops), mobile, squint, strip (2 frames), and the same set in `before/` (strip has 1 frame).

## 1. The idea
With frame 1 covered, frame 2 is the bottom of a numbered list of links, then "More", an orange rule and a centred footer. Its idea is "the old front page, easier to read, and it marks the newest story". I can only see that idea at full size, on row 5: "46 minutes ago" has an orange underline and the words "newest here". Apart from that, what I'm describing is a style (the old one, with looser spacing), not an idea.

## 2. Reach
The idea shows only in frame 1, on one row (5). Frame 2 has no marker at all, so no story lower down is singled out. The footer line "Front page as of Thu 10 Dec 2026, 14:51 UTC" belongs to the same thought (time matters on this page), but nothing connects it to the underline. Anything else on either frame could be put back on the old site and nobody would notice.

## 3. Figure
In the squint, the only figure is the orange bar at the top. The list is an even grey texture with no single thing in it. Row 5's underline is too thin to survive the blur. Frame 2 has no dominant thing either: the rows are equal, and "More" plus the footer are as faint as the metadata. For a list that is right, apart from the fact that the one exception can't be seen at a glance.

## 4. Emptiness
On the first screen, the empty space is one shape: a tall field to the right of the titles, from about x=820 to the right edge of the band. That's the old page's space and it is honest. The new spacing between rows adds air, but it is spread evenly through the list, so the space is scattered and none of it gathers anywhere. Frame 2 is the quiet one: from "More" to the footer it settles down well. No gap looks like a section that failed to load.

## 5. Grouping
- **Boxes and rules:** the beige band on white and the orange rule above the footer are inherited and do their job. The added row spacing does the grouping now (title and meta read as one pair), which is better than before, where the rank floated above the baseline.
- **Equal rows that aren't equal:** the rows are equal on purpose, with one exception (row 5). Rows with many more points (1184, 1207) look exactly like rows with 23. That's faithful, so I don't count it as a fault.
- **Left edges, worst frame (frame 1):** four. The header logo is at about 110, the right-aligned rank numbers end at about 141, the vote arrows sit at about 154, and titles and metadata start at about 165. Frame 2 adds the centred footer as a fifth axis.

## 6. Tempo
This is a list with no turn. The rows are well made. The rank now sits on the title's baseline, which the old page got wrong. The metadata is a size you can read, and "N comments" is darker than the rest of the meta line, so the place you click stands apart from the facts. The groups are title over meta, and they hold. The one exception is weak: an underline 1px thick and two small words, and it is the only thing the redesign adds.

## 7. The ending
Side by side with frame 1, the last frame ends on a centred row of links, a wide search box and a line in small grey type. "Front page as of 14:51 UTC" is the only line that answers the opening, because the newest story is newest relative to that time. It is written as a small note at the very bottom, at a lower weight than anything above it.

## 8. Pictures
None, and none are needed. The Y mark is the only image and it is the real one. No text sits on a picture, and there are no generated-image faults.

## 9. The mark of a person
Two details:
- The orange underline on the youngest story's age. Someone who reads HN knows a regular scans for what's new since their last visit.
- "N comments" set darker than the points, author and time.

Both are small, but both are real.

## 10. Faults
- **"newest here"** reads like the maker's note to themselves. A visitor has to guess "here" means "on this page". Nothing explains the orange underline.
- **Phone, row 3:** the meta line breaks after "2 hours ago |", which leaves a pipe at the end of the line and "37 comments" orphaned on the next line. Row 5 does the same: "newest here |" then "3 comments". The separators should not end a line.
- **Phone, header:** it is two rows (the name, then the links), the same as the old page. Every main link can be reached and the first screen says what the page is.
- **Phone, density:** the first screen now shows 10 full stories where the old page showed 15. That is a real cost on a page people scan.
- **Footer:** the search box is about 300px wide and 34px tall, now the heaviest thing in the footer and much bigger than the old one. It outweighs the links above it.
- Nothing is clipped or colliding.

## 11. Seen before
Yes, it's Hacker News itself: the same orange bar, Verdana-like sans, numbered rows and beige band. It isn't this year's template, it's a 2007 one that people love, and the redesign rightly doesn't try to replace it.

## 12. Against the old page
- **What it lost:** density. On desktop the fold drops from 25 stories to 18, and on the phone from 15 to 10. It also lost the tight look regulars recognise.
- **Would a regular know where they are?** Yes, at once.
- **Which one looks cared for?** The new one looks more carefully set: baseline-aligned ranks, readable metadata, a darker comment link and an as-of timestamp.
- **Which one would I remember tomorrow?** Neither, apart from the orange underline, if it were bigger.

## Verdict

**Three changes, in order of effect:**

1. **Replace "newest here" with an explained key and give the underline enough weight to survive a squint.** Drop the words "newest here" from row 5. Make the underline 2px and full orange. Put the explanation on the as-of line at the foot: "Front page as of 14:51 UTC. Underlined: the newest story on it." Then the ending answers the one mark in frame 1, and the mark no longer reads as a private note.
2. **Win back most of the lost density.** Cut the gap between stories by about a third, keeping the larger metadata and the baseline-aligned rank, so the desktop fold holds about 22 stories and the phone about 13. On the phone, keep "| N comments" together as one unit that never breaks, so no line ends in a pipe.
3. **Calm the footer.** Shrink the search field back to roughly the old size: about 150px wide, at the same height as the metadata text. Put the as-of line from change 1 directly under "More", in the story column at the titles' left edge, so the list ends on its own timestamp and not under a centred search box.

**One thing to protect:** the new row typography. That means the rank sitting on the title's baseline, metadata at a readable size, and "N comments" darker than the rest of the meta line. That is what makes this better than the old page, and tightening the spacing must not undo it.

**One word:** restrained

## Scores
| Measure | Score |
|---|---|
| Idea | 4 |
| Reach of the idea | 3 |
| Use of empty space | 6 |
| Grouping | 7 |
| Tempo | 5 |
| Ending | 5 |
| Pictures | 6 |
| Finish | 6 |
| Overall | 6 |

**Old vs new: better.** It is more readable and more carefully set, but it lost density, and its one new idea is too faint and badly labelled.
