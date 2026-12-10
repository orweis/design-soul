# Review: craigslist SF bay area home (redesign concept, design-soul-3 final)

The strip has two frames. Frame 1 is the first screen: the rail, the header and the top of all four category columns. Frame 2 is the lower half of the lists, gigs and resumes, the "rule #1" line and the footer. The old page's `before/full.png` is a broken capture: a squeezed mobile layout clipped at the left edge. So I compared the old page using its fold, squint and mobile captures.

## 1. The idea
Covering frame 1, the page's idea is this: craigslist without its boxes. It is the same directory with the grey header bands and hairline rules taken out, serif purple section names, and a closing line telling you to deal locally. That describes a style, a de-boxing, more than an idea. The one sentence that is an idea is "rule #1 is 'deal locally'", and it appears once, at the bottom.

## 2. Reach
- The style (serif purple heads, no rules, white sheet between two grey rails) runs through frames 1 and 2 evenly.
- The idea ("deal locally", meaning this is about your neighbours) is visible only in frame 2, in the closing line.
- Almost all of frame 1 and the upper two-thirds of frame 2 are plain category lists. They could sit on any classifieds site unchanged, which is also true of the old page.

## 3. Figure
- In the squint of the first screen there is no figure. The only marks that register are the filled purple "10" in the calendar and, faintly, the grey rails. The four columns blur into one even grey texture. The section names are too light to show up as landmarks. The old squint at least had a row of grey header bands to scan by.
- Frame 2 has several things of equal weight: forums, for sale, gigs. The "rule #1" line is the only thing that dominates, and only in the last tenth of the frame.

## 4. Emptiness
- On the first screen the empty space is scattered:
  - a strip about 190px wide down the right of the white sheet, from the jobs column (ending near x=1060) to the rail (x=1252)
  - the holes under "local news" and under "wanted: sublet / temp"
  - the empty lower half of the left rail below "craig newmark philanthropies"
- The quiet stretch is the band around the "rule #1" line in frame 2, and it is earned.
- The 190px dead strip on the right frames nothing. It reads as a fifth column that never loaded, and gigs' second column (x=1084) wanders into it.

## 5. Grouping
- Distance now does what the old boxes and rules did, and within each list it works.
- The grey rails, though, are still doing a box's job: the main sheet is a white panel between two grey bands. The language select is a boxed control floating alone at the top of the right rail.
- Rows of equal items that are not equals:
  - The four columns treat "jobs" (31 links, one column) like "housing" (12 links). That is why the column heights are so ragged.
  - Discussion forums are set in three narrow columns of smaller type. They are a different kind of thing (talk, not listings) and get no distinction except density.
- The worst frame is frame 1, with about nine left edges: 24 (rail), 264, 369, 428, 475 (forums' three columns do not share community's 264/428 edges), 592, 756, 920, 1280. Gigs adds a tenth at 1084 in frame 2.

## 6. Tempo
This is an index, so it has no turn. Taken on its own terms:
- The rows are well made: even leading, a single link blue, lowercase throughout, slashes and plus signs kept. They are readable.
- The groups are less well made. With the header bands gone and serif heads at roughly 20px regular weight, the nine groups do not announce themselves, and you read a wall.
- The one exception, the "rule #1" line, is well chosen but in the wrong place. It arrives after the visitor has already clicked away.

## 7. The ending
- Frame 1 opens with "SF bay area" in purple serif.
- Frame 2 closes with "rule #1 is 'deal locally'" in the same purple serif at a slightly larger size.
- That is a real answer to the opening: place, then how to behave in that place. It is at the same weight, not a small note.
- It is undercut by sitting directly above the copyright row, so it reads as the start of the footer. The line "Unofficial design concept. Not affiliated with craigslist." sits under it like an apology.

## 8. Pictures
- The thing itself is never shown, and on a craigslist index that is correct. The only pictures are the section emoji (rainbow, house, sun, car, books, wrench, coffee, moon, paperclip) and the row of animal emoji for the charitable link.
- They are system emoji, so they are consistently one hand, but someone else's hand. They are stickers, not particular to the bay area or to the section.
- No text sits on a busy picture, and there are no generated-image faults.

## 9. The mark of a person
- "rule #1 is 'deal locally'" with "avoid scams & fraud" and "personal safety tips" beside it. Only someone who knows craigslist's own safety advice would turn the scams link into the page's closing sentence.
- The region shortcodes (sfc sby eby pen nby scz) and the filled purple "today" in the calendar are inherited, but kept with care.

## 10. Faults
- Desktop:
  - There is a dead strip down the right of the white sheet. The gigs second column (x=1084) breaks the column grid.
  - Forums columns do not align with community's columns above them.
  - In the left rail, the gap above "help, faq, abuse, legal" is larger than the other gaps, so it looks unintended.
  - The safety links were moved from near the top of the old left rail to the very bottom of the page. That demotes the most important help text on a classifieds site.
- Phone:
  - The header is two rows: logo, "SF bay area" and three icons, then a row of six region links. With search, the first screen spends about 300px on chrome.
  - Every main section is reachable from the left tab list, and the first screen does show what the page is: jobs open, with categories.
  - "all jobs" in serif sits above the list well.
  - The old page's footer (help, safety, privacy, terms) does not appear on the phone's first screen. The safety line is far below.
  - The old mobile's big vertical "craigslist" watermark is gone. That calms the page but removes its only memorable mark.
- Maker's notes: "Unofficial design concept. Not affiliated with craigslist." is a disclaimer for reviewers, not visitor copy. It is acceptable for a concept, but it is the last line read.

## 11. Seen before
Yes. It is craigslist's own shape, minus the boxes. It is also the 2000s web-directory pattern (old Yahoo and DMOZ category columns, a Wikipedia portal page): a serif heading over sans link lists, rails on both sides. The big move, removing rules and boxes and adding serif heads, is the standard "quiet redesign" of a utilitarian site. It is coherent, and it is a familiar shape.

## 12. Against the old page
- What it lost:
  - the grey header bands, which were the scanning landmarks, and with them the old page's unmistakable look
  - the safety links near the top of the rail
  - the phone's "craigslist" watermark
- A regular visitor would know exactly where they are. Every link is where their hand expects it.
- Which looks more like one person cared: the new one, narrowly. The type is calmer, rules are gone, the purple serif ties heads to the logo, today's date is marked properly, and the deal-locally line has a voice.
- Which you would remember tomorrow: the old one. Its boxed grid is iconic, and this is a cleaner version of the same thing with less identity.

## Three changes, in order of effect
1. **Give the nine section names their landmark weight back through size and space, not boxes.** Set them larger, at about 26-28px, with more space above each group than between its rows. Let jobs flow into two columns, as autos and for sale already do, so the four columns end near the same height. In the squint, nine heads should read as nine stops.
2. **Bring "rule #1 is 'deal locally'" and its two safety links up into the left rail directly under the search box,** where "avoid scams & fraud" sat on the old page. Then end the page with a short echo of the same line, so the safety idea opens and closes the page and is no longer found only at the bottom.
3. **Close the dead strip and cut the left edges.** Either narrow the white sheet so the jobs column ends at its right margin, or widen the four columns to fill it. Put gigs and resumes in one column on the jobs edge (x=920). Set forums' three columns on community's 264/428 grid plus one more at the same step.

## One thing to protect
The purple serif voice: "SF bay area" at the top answered by "rule #1 is 'deal locally'" at the bottom, in the same type and colour. It is the one thing that makes this page say something rather than only list things.

## One word
**restrained**

## Scores
| | score |
|---|---|
| idea | 4 |
| reach of the idea | 3 |
| use of empty space | 5 |
| grouping | 5 |
| tempo | 4 |
| ending | 6 |
| pictures | 4 |
| finish | 7 |
| overall | 5 |

## Old versus new
**Better**, narrowly. The new page is calmer, more consistent and has one sentence with a voice. It gives up the old page's scanning landmarks, its identity and the prominence of its safety links. Change 1 and change 2 would recover most of that.
