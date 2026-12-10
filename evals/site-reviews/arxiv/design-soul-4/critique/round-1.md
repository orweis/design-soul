# arXiv home page redesign: fresh eyes, round 1

Strip frames are numbered 1 to 6. Frame 1 is the first screen. Frames 2 to 5 are the subject index. Frame 6 is Economics, About and the footer.

## 1. The idea
With frame 1 covered, the idea is this: every subject is filed under its arXiv code, and the code sits in a left margin the way a paper's class is stamped up its margin. That is a real idea and not only a style. But it is told in the caption under the picture ("Every paper carries its class up the margin, the same code it is filed under below"). It is never drawn. The margin codes below are ordinary horizontal grey monospace labels. They look nothing like the vertical stamp on the paper.

## 2. Reach
The code margin runs through frames 1 to 6: astro-ph, cond-mat, gr-qc … econ, then URL paths beside About in frame 6. So the idea is at work all the way down, but only as a labelled column. The paper and its stamp appear in frame 1 only. Frames 3 to 5 (Mathematics, Computer Science, Quantitative Biology/Finance, Statistics, EESS) could be any well-set documentation index of codes and names, such as an API reference or a package registry, and nothing would need to change.

## 3. Figure
In the squint, the strongest marks are the black header and the black Search button. The paper is a pale grey rectangle of about the same weight as the grey intro paragraph, so the first screen has two or three figures of similar weight and none that leads. Later frames:
- Frame 2 has one dominant thing, the Physics block, which is long, but the single-line archives (gr-qc to math-ph) read as a run of equal headings.
- Frames 3 to 5: in each, one section title leads (Mathematics, Computer Science, and so on) over a grid of equal weight.
- Frame 6 has no figure. "About arXiv" is set the same as any section head.

## 4. Emptiness
On the first screen the empty space is scattered:
- a 190px gutter between the paper column (ending near x=420) and the intro column (starting at x=612)
- a pocket under the caption
- a block to the right of the Search / Form Interface / Catchup buttons
- a band above the subject nav row

These do not form one shape. Between groups, frames 3 to 5 get generous quiet bands (Mathematics to Computer Science is about 150px), and these read as pauses, not failures. Frame 6 has a large empty right half beside the four About links. It frames nothing and looks like a column that did not load.

## 5. Grouping
Distance does most of the work, which is right. The only box is the paper's border. The faults are elsewhere:
- **Doubled headings.** Seven of the eight groups repeat their title as both section head and archive head: "Mathematics / math Mathematics", "Statistics / stat Statistics", "Economics / econ Economics", and so on. Only Physics has more than one archive, so the second heading is noise everywhere else.
- **Rows that are not equals.** In Physics, gr-qc through math-ph and nucl-ex/nucl-th have no subcategories, while nlin and physics do, and all are set as equal H3 rows.
- **Too many left edges.** The worst frame (2, the physics.* grid) has seven left edges: the margin code at 48, then 208, 356, 613, 761, 1019 and 1167. Each sub-code and its name take two columns, three times over.
- **Mismatched edges in frame 1.** The subject nav row starts at 208, an edge used by nothing above it (the paper is at 48, the intro at 612).

## 6. Tempo
This page is an index, so it has no turn. The rows are clean: mono code, then blue name, set in even columns, with good line height. The groups are clearly separated. The one exception, Physics with its many archives, is handled by the margin code column, which works. The run that sags is frames 3 to 5: every group is the same doubled heading over the same three-pair grid, and they are interchangeable. The page is also about three times the length of the old one. Physics alone fills most of two frames.

## 7. The ending
Set frame 1 beside frame 6. The first frame has a real paper, a clear sentence about what arXiv is, and a large search. The last frame has four bold links with URL paths in the margin, a funders line, a link row and "Unofficial design concept. Not affiliated with arXiv." It answers nothing from the top: it is a small note above the footer. The "info.arxiv.org/ab / out" margin path breaks mid-word.

## 8. Pictures
Yes, the thing itself is shown: the first page of arXiv:0704.0001, with its title, authors, abstract and vertical margin stamp. It is particular and true, not a sticker. Problems:
- At desktop size the stamp (the very detail the caption points to) is tiny pale grey type about 10px high, so a visitor has to search for it.
- The red link boxes around the author footnote marks and the cyan box around the ID come from the PDF. At this scale they read as markup errors.
- On the phone the crop drops the title and cuts the abstract off at the bottom.
- No text sits on the picture, and nothing looks generated.

## 9. The mark of a person
The caption names "arXiv:0704.0001v1 [hep-ph] 2 Apr 2007, the first paper given the kind of identifier arXiv still uses". Only someone who knows arXiv would choose that paper. The line "New submissions are announced at 20:00 ET, Sunday to Thursday" is a second detail written by someone who knows the subject.

## 10. Faults
- About section margin: "info.arxiv.org/ab" wraps to "out" mid-word.
- Phone, header: one row, and Search, Submit, Donate and Log in all show. Good.
- Phone, first screen: it says what the site is, but the paper picture (about 550px tall) sits between the search box and "Subject search and browse", so browse is pushed below the second screen. On the old page browse was on the first screen.
- Phone, caption: the long monospace line runs almost to the right edge.
- Footer: "Unofficial design concept. Not affiliated with arXiv." is the maker's note, not something written for a visitor.
- The margin codes come in two sizes: about 20px for archives and about 12px for sub-codes. In frame 2 the two read as different systems.
- The section nav row in frame 1 is small grey text with no clear sign that it can be clicked.

## 11. Seen before
IBM Plex Sans with Plex Mono codes, a wide left gutter of monospace keys, blue links in a quiet grid on off-white: this is the 2023–25 documentation-index look, as in Stripe's API index, the GOV.UK service lists and many design-system reference pages. The big move, a real artifact with a scholarly caption in the hero, is less common and is the page's own.

## 12. Against the old page
**What was lost.** The old page showed the whole taxonomy at a glance. Physics, Mathematics and most of Computer Science fit on one screen, and the whole page was two frames long. The new page is six. The old page also had the browse form on the phone's first screen.

**Would a regular visitor know where they are?** Yes. The black header, the logo, the same intro sentence, the same Physics select with Search / Form Interface / Catchup, and the same order of groups and links are all still there.

**Which looks cared for, and which would you remember?** The new page looks like one person cared about it: the paper, the caption, and the codes given a column of their own. It is also the one I would remember tomorrow, because of that first paper.

## Verdict

**Three changes, in order of effect**

1. **Draw the margin idea instead of captioning it.**
   - Recrop the frame-1 paper to its left half at roughly twice the scale, so the vertical stamp "arXiv:0704.0001v1 [hep-ph] 2 Apr 2007" is readable at a glance. Drop or soften the PDF's red and cyan link boxes.
   - Set the margin codes down the page (astro-ph, cond-mat, math, cs, econ) in the stamp's own face and grey, at one size, so the page's margin visibly is the paper's margin.
   - Put the stamp-style code in that margin beside "About arXiv" too, instead of the URL paths that wrap. That also fixes "info.arxiv.org/ab out".
2. **Cut the index back toward the old page's density.**
   - Where a group has one archive, collapse the doubled heading into one line: "Mathematics · math · new, recent, search · detailed description". That removes seven redundant H3s.
   - Set sub-codes directly in front of their names in four tight columns instead of three code-and-name pairs. That takes the worst frame from seven left edges to four.
   - Group the one-line archives gr-qc to math-ph and nucl-ex/nucl-th as a compact list, so they no longer read as peers of nlin and physics.
   - The target is Physics and Mathematics within about one and a half screens.
3. **Put the first screen on fewer edges, and give the phone its browse form back.**
   - Align the subject nav row to the intro column at 612 (or run the index from 612 throughout), so frame 1 has two left edges, not three.
   - On the phone, place "Subject search and browse" directly under Advanced search, and move the paper and caption below it at a crop that keeps the title line.
   - End the page by answering the top. Set the About block at the weight of a section, with one line in the stamp's voice drawn from the caption's own facts, for example the first-paper identifier beside "How to Submit to arXiv". Do not use a new statistic.

**One thing to protect.** The first-screen paper, arXiv:0704.0001, and its caption explaining the identifier. It is the real object, chosen by someone who knows the archive, and it is the only thing on the page nobody else could have made.

**One word:** *poster*. The idea is drawn only in the first screen. Below it, the code margin carries the idea as labels but never looks like the stamp it refers to, and the page ends as a stack of links.

## Scores

| | |
|---|---|
| Idea | 7 |
| Reach of the idea down the page | 5 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 5 |
| Ending | 3 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 6 |

**Old vs new:** this one is **better**. It is clearer, more cared for and has a real idea. But it is three times longer, it lost the old page's at-a-glance density, and on the phone it pushes browse down. That keeps it short of "much better".
