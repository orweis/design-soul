# arXiv home page, redesign concept: final review

Strip frames: 1 = hero and chart, 2 = field index (Physics on the left, other fields on the right), 3 = end of the index, then "Find it. Read it. Post yours.", 4 = the dark "Run by researchers" band, then the footer.

## 1. The idea
Covering frame 1, the idea is that arXiv is a flood that never stops. It is new research arriving nearly once a minute, and you read it before any journal does. The headline says it and the chart proves it. This is an idea, not only a style.

## 2. Reach
- **Where the idea works:** frame 1, fully, in the headline, the bar chart (one bar per month since July 1991) and the red "the record" bar. Frame 2 carries it faintly: the intro line explains that listings are announced Sunday to Thursday and what "new" and "recent" mean.
- **Where it does not:** the index rows in frames 2–3 are arXiv's own content, but they no longer show the flow. Nothing in them says how much arrives or how fast. Frame 3's "Find / Read / Post" with 01/02/03 could go onto any SaaS or nonprofit site unchanged. So could frame 4's row of four big numbers. Only the wording would change.

## 3. Figure
- **Squint:** one figure, the headline block, with the chart's rising dark wedge at the bottom right as a strong second. The red Search button is the third accent. It holds together.
- **Frame 2:** one dominant thing, the long Physics column. The right column is seven fields of equal weight.
- **Frame 3:** several things of equal weight: the end of the index, a big headline, and three equal columns.
- **Frame 4:** one, the dark band, but inside it four numbers fight at the same size.

## 4. Emptiness
- **First screen:** the empty space is mostly one shape. There is a block to the right of the headline, and it flows down into the empty triangle above the chart's slow early years. The chart makes the emptiness mean something: 1991–2005 is low because it really was.
- **Quiet frames:** there is a quiet stretch in frame 3, where the left column ends well before the right and the space runs into a rule. It reads as rest, not as a section that failed to load. The space under the last footer line is just page bottom.
- **Gaps that frame nothing:** none.

## 5. Grouping
- **Boxes doing distance's job:** every archive row carries three boxed buttons, "new / recent / search", 23 times over. The boxes add a grid of small rectangles that distance and plain text links could handle. Each right-column field also sits under its own heavy rule with a large gap, though each holds a single archive.
- **False equals:** the two columns pretend Physics (13 archives) is a peer of seven one-archive fields stacked opposite it. In frame 3, Find / Read / Post are set as equals, but "Post" is a different audience's task.
- **Left edges:** the worst is frame 2, with about five: the left column text, the left button stack at ~547px, the right column text at ~781px, the right buttons at ~1191px, and the intro paragraph at ~752px. That intro paragraph does not line up with the right column below it (781px).

## 6. Tempo
The strip starts at its peak in frame 1. Frames 2–3 are the long index, which is the page's real job. The turn comes at frame 4, where the page goes dark.

Because the middle is an index, here is how its parts are made:
- **Rows:** well made. Name in serif, code in mono, quiet hairlines.
- **Groups:** uneven, as above.
- **The one exception:** there isn't one, so nothing in the index is lifted out.

Frames 3 and 4 could swap places without anyone noticing. Both are "three or four facts in a row" sections.

## 7. The ending
Frame 4 answers frame 1 at real weight: a full dark band, a large headline, and "Run by researchers, for anyone." But it answers "who," not "read before it's published." The flood from frame 1 never returns. The 284,486 submissions are just a number, not the chart's last bar. It is a strong ending, but not the same thought.

## 8. Pictures
- **Is the thing shown?** No. A paper, an abstract, or today's listing never appears. The page is about papers and shows none.
- **The one made picture** is the submissions chart. It is one hand, particular, and true to its subject, the opposite of a sticker. No text sits on a busy picture, and there are no generated-image faults.

## 9. The mark of a person
Several details show someone who knows the subject:
- the chart's "Jul 1991 · 2 papers" at the start;
- the red "Oct 2026 · 42,152 the record" bar;
- "a month of 43,200 minutes" (November does have 30 days);
- the explanation that new listings appear Sunday to Thursday and what "new" and "recent" cover;
- "Moderated by researchers. Not peer-reviewed by arXiv." set right under the pitch, where an outsider would have buried it.

## 10. Faults
- **Stat labels:** in frame 4, the mono labels ("scholarly articles", "monthly active users, 2025") sit almost touching the tops of the big numerals below them.
- **Intro paragraph:** in frame 2 it starts at a different x than the right column it introduces.
- **CS code:** Computer Science's code shows as "CoRR", which a newcomer cannot parse. The old page spelled out "Computing Research Repository".
- **Phone:**
  - The header is one row: logo, Search, Submit, Log in. Donate is dropped, but it is still reachable lower down.
  - The first screen says clearly what the page is and puts search first.
  - The chart starts at the very bottom of the phone's first screen, so the phone's first view loses the chart's payoff.
- **Maker's notes:** the line "Figures: arXiv home page and 2025 Annual Report; chart: arXiv monthly submission statistics." reads slightly like a note, but it is a fair source credit. "Unofficial design concept" is honest and fine for a concept.

## 11. Seen before
Yes, in part. Several moves are this year's editorial template:
- warm off-white page, a high-contrast text serif with an italic red word, and mono small caps with a short red rule as eyebrow;
- 01/02/03 three-column "how it works";
- a dark band of four big stats before the footer.

You see these on studio sites, AI-lab and fintech landing pages, and many "editorial" Framer templates. The chart is the one move that isn't stock. The italic "before" is common, but it is earned here.

## 12. Against the old page
- **What was lost:** the old page named every subject in place ("Astrophysics of Galaxies; Cosmology and Nongalactic Astrophysics; …"), so any subcategory was one click away and the whole archive could be read in one scan. The new page hides them behind "+ 6 subjects". The old page also opened with the subject list almost at once. Here the index starts below the desktop fold.
- **Would a regular know where they are?** Yes. The archive codes, the "new / recent / search" trio and the field order all survive.
- **Which looks cared for, and which would I remember?** The new page looks far more like one person cared about it, and it is the one I'd remember tomorrow, for the chart. The old page is cared for in a different way: complete and dense, built for experts.

## Three changes, in order of effect
1. **Spell out the subjects under each archive** in small mono text links, wrapped, as the old page did, and drop "+ N subjects". This makes the index complete and one click deep again. Write out "Computing Research Repository" next to "CoRR".
2. **Carry the chart down into the index.**
   - Give each field heading a small bar strip of its own yearly submissions since its start, in the same bar style. Use arXiv's published submission statistics by category, which the maker already cites as a source.
   - Mark the field's record year in the same red.
   - Replace the three boxed buttons per row with plain "new · recent · search" text links spaced by distance.
   - If per-field yearly figures are not available, use one stacked bar of each field's share of 2025 submissions across the top of the index instead.
3. **Merge frames 3 and 4 and end on the flood.**
   - Fold Find / Read / Post into one sentence under the dark band's headline ("Free to read, free to post, moderated within days, the same ID forever").
   - Remove the 01/02/03 columns.
   - Replace the four-number row with the closing piece of the hero chart: the last 12 monthly bars at large size, with 284,486 as the 2025 total. The page then ends on the same picture it began with.

## One thing to protect
The hero chart with its headline. "Nearly one new paper a minute" over one bar per month since July 1991, with the record month in red, is the page's idea, its proof and its mark of a person all at once.

## One word
**poster**. The idea is fully present in the first screen. Below it is a well-made index followed by template sections that don't continue the idea.

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 4 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 5 |
| Ending | 6 |
| Pictures | 6 |
| Finish | 8 |
| Overall | 7 |

## Old page vs this one
**Better.** This page has an idea, a real picture of the archive, and a finish the old page never had. It loses "much better" because it hid the subject names that regulars navigate by, and it pushed the index below the fold.
