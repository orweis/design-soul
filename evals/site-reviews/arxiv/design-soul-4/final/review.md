# Review: arXiv home page, redesign concept (design-soul-4, final)

Strip frames: 1 = first screen down to Astrophysics; 2 = Condensed Matter, HEP list, physics.* grid; 3 = end of physics.*, Mathematics, start of Computer Science; 4 = Computer Science, Quantitative Biology, Quantitative Finance, Statistics; 5 = EESS, Economics, About arXiv, footer, closing margin stamp.

## 1. The idea
With frame 1 covered, the idea still holds: every paper carries its identifier and class up the margin, and the home page is laid out the same way. The class codes sit in a serif margin to the left of each archive, the way arXiv stamps the side of every PDF. This is an idea, not just a style.

## 2. Reach
- **The idea is at work in:** frame 1, which has the first-paper scan, the vertical stamp `arXiv:0704.0001v1 [hep-ph] 2 Apr 2007`, and the caption that explains it. It is also at work in frames 2 to 5 through the bracketed margin codes ([astro-ph], [gr-qc], [math], [CoRR], [q-bio] and so on) and the serif sub-codes (math.AG, cs.LG). Frame 5 closes with the generic stamp `arXiv:YYMM.NNNNNv1 [class] date` and the About paragraph.
- **Liftable unchanged:** the search block and subject-browse controls in frame 1, and the About links and footer in frame 5. In frames 2 to 4 the idea is present but faint. It is a grey serif in a narrow gutter, and the three-column link grids next to it could belong to any documentation site.

## 3. Figure
- **Squint:** the one figure of the first screen is the paper scan in the left column, a tall grey block. The dark Search button competes as a small second figure. The intro paragraph is a third mid-grey mass of about equal weight.
- **Frame 2:** none. It is an even grey of links, and the HEP run of one-line archives gives a little texture.
- **Frame 3:** the "Mathematics" heading dominates weakly.
- **Frame 4:** several of equal weight. "Computer Science", "Quantitative Biology" and "Quantitative Finance" are three headings with the same pull.
- **Frame 5:** none until the vertical stamp at the bottom left, which is the only thing with presence.

## 4. Emptiness
- **First screen:** the empty space is scattered.
  - There is a right-hand void beside the intro and search, which ends near x 1150.
  - There is a dead band of about 200px between the schedule note (y 487) and the subject links (y 715). It frames nothing and reads as a block that failed to load.
  - There is the empty area below the scan caption.
- **Quiet frames:** frame 5 is allowed to be quiet, and that works. The gutter left of the margin codes, x 0 to 290 through frames 2 to 4, is a long dead strip. It is quiet, but it is not composed, because nothing ever happens in it except at the very bottom.

## 5. Grouping
- **Boxes and rules:** distance mostly does the grouping, which is good. The boxed buttons (Search / Form Interface / Catchup) are the old form, kept as boxes. The scan's right edge is a hard crop line that acts as a rule against the content column.
- **Rows that are not equals:**
  - In Physics, archives with children (Astrophysics, Condensed Matter, Nonlinear Sciences, Physics) are set bold with a grid. Archives without children (gr-qc, hep-ex … quant-ph) are plain one-liners. That part is honest.
  - "Physics" as a group heading has no margin code, while [math] and [CoRR] do.
  - The three-column grids treat every sub-category as equal, which they are. But wrapped names make the row heights ragged: in physics.*, the rows at "Data Analysis, Statistics and / Probability" and "History and Philosophy of / Physics" break the horizontal reading.
- **Left edges in the worst frame (frame 1):** about six.
  - Vertical stamp at about 20
  - Caption and logo at 48
  - Scan text at about 73
  - Right-aligned margin codes ending at 368
  - Content at 392
  - Wrapped sub-category lines hanging at 416, under nothing in particular
  - (Plus the column starts at 733 and 1075.)

## 6. Tempo
This is an index, so it has no turn.
- **Rows:** the code-then-name pairing is well made. Wraps hang at the wrong place: they indent to 416, not under the name.
- **Groups:** clearly separated, but too generously. The page is 4,600px for a taxonomy the old page showed in 1,600, and frames 2 to 4 are interchangeable.
- **The one exception:** the paper scan in frame 1, answered by the stamp in frame 5. It is a real exception and the best thing here.

## 7. The ending
The ending answers the opening. Frame 1 shows a real paper with its stamp `arXiv:0704.0001v1 [hep-ph] 2 Apr 2007`. Frame 5 shows the stamp as a pattern, `arXiv:YYMM.NNNNNv1 [class] date`, at the same size and in the same place in the margin. The About paragraph explains the pattern, with [hep-ph] in the same red. It is at nearly the same weight, but the About text itself is body-size and sits over a small footer, so the stamp does most of the work alone.

## 8. Pictures
- **The thing itself:** yes. The only picture is a real paper, the first page of arXiv:0704.0001, which is exactly the object this archive holds.
- **One hand, something particular:** it is particular, not a sticker, and there are no generated-image faults.
- **The crop:** it cuts the title mid-word ("Calculation of prompt diphoton produ…", "Tevatron and LHC en…") and slices the last line at the bottom. That reads as an accident, not a choice.
- **Text on the picture:** none, apart from the stamp sitting beside it, which is right.

## 9. The mark of a person
Choosing 0704.0001, the first paper under the identifier scheme arXiv still uses, and setting each archive's class code in the margin the way the PDF stamp runs up the side of a paper. Only someone who has read many arXiv PDFs would put that there. The serif for codes against a sans for names is a second, quieter mark: codes look like what you type, and names look like what you read.

## 10. Faults
- The scan is cropped mid-word on its right edge and mid-line at its bottom.
- There is a dead gap of about 200px between the schedule note and the subject jump links (frame 1).
- In the subject jump row, "Economics" wraps alone to a second line.
- In the full-page capture, "Economics" in that row is shown in black bold, as if active, while the reader is at the top of the page. The active-section state is wrong.
- Wrapped sub-category names hang at 416 instead of aligning under the name (cond-mat.dis-nn, cs.CE, physics.data-an and others).
- **Phone:**
  - The header is one row, and Search / Submit / Donate / Log in are all reachable. The first screen shows what the page is about and the search box.
  - The scan arrives after the subject-browse controls. Its vertical stamp is clipped at the left edge ("ep-ph]  2 Apr 2007"), so the page's main idea is half cut off on mobile.
- **Maker's notes:** the caption ("the same code it is filed under below") is written for a visitor, as is the "Unofficial design concept" line. There are no maker's notes to themselves.

## 11. Seen before
- **Typeface:** IBM Plex Sans with a Computer-Modern-like serif for codes is a familiar academic-tool pairing.
- **Layout:** the margin-note column is Tufte-derived, and the three-column link grid is standard docs-site layout.
- **The big move:** the arXiv side-stamp as layout principle is not something I have seen used on a home page. It is the page's own.

## 12. Against the old page
- **What the old page lost:**
  - Density. The whole taxonomy fit in about 1.6 screens, and an expert could scan "includes:" lines in seconds.
  - Archive names were links in themselves (Astrophysics, Condensed Matter). Here they read as unlinked bold labels.
  - Search was in the header.
- **Would a regular visitor know where they are:** yes. It has the same logo, the same intro text, the same Subject search and browse controls, the same order of groups, and the same new / recent / search links.
- **Care and memory:** the new page clearly looks like one person cared about it. The new page is also the one I would remember tomorrow, for the scan and the stamp.

## Three changes, in order of effect
1. **Close the first screen's dead band and finish the scan as an object.**
   - Move the subject jump row directly under the schedule line, and put it on one row (set EESS as "EESS" with the full name on hover) so Economics is not orphaned.
   - Show the scan uncropped on its right edge (scale it to the column), or crop it at its own margin, not mid-word. End it on a whole line.
   - Let the scan and the search column bottom out together.
2. **Tighten the index to restore some of the old density.**
   - Cut the vertical space between archive groups by about 40%.
   - Hang wrapped sub-category names under the name, not at 416.
   - Make archive names (Astrophysics, Condensed Matter, Mathematics…) links again, as on the old page.
   - Aim for the taxonomy to read in about three screens, not five.
3. **Carry the stamp through the long middle and fix it on the phone.**
   - Give the empty left gutter of frames 2 to 4 one quiet vertical stamp per top-level group, built from a real identifier pattern in that group's class (e.g. `arXiv:YYMM.NNNNN [math]`). Do not invent paper numbers.
   - On mobile, place the scan before the subject controls and inset it so the vertical stamp is fully visible.
   - Fix the active state so no group is highlighted at the top of the page.

## One thing to protect
The serif class codes in the left margin, framed by the real 0704.0001 scan with its side-stamp at the top and the `arXiv:YYMM.NNNNNv1 [class] date` stamp at the bottom. That pairing is the idea, and it is arXiv's own.

## One word
**composed**: weakly. The idea, the bookends and the index rows are all there, but the empty space is not yet under control.

## Scores
| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Use of empty space | 4 |
| Grouping | 6 |
| Tempo | 5 |
| Ending | 7 |
| Pictures | 6 |
| Finish | 5 |
| **Overall** | **6** |

## Old vs new
**Better.** The new page has an idea, a real picture of the thing itself, and an ending that answers its opening, where the old one had none of these. It loses the old page's density and its linked archive names, and its first screen and phone view have visible finishing faults.
