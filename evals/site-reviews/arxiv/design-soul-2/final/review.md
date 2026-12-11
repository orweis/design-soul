# Review: arXiv home page (unofficial redesign concept)

Strip frames: 1 = red first screen (date headline + archive grid), 2 = subject search box, then the Physics directory, 3 = end of Physics and Mathematics, 4 = Computer Science to Statistics, 5 = EESS, Economics, About arXiv, footer.

## 1. The idea
Today's listing is the front page. The page opens on "New listings for Wednesday, 9 December 2026" and each archive appears as its code with that day's count, so the archive reads like a daily edition. That is a real idea and not only a style. Frames 2 to 5 drop it, though, and go back to being the old directory restyled.

## 2. Reach
The idea is visibly at work only in frame 1. Below that it survives as the grey "new 109" count in each directory row (frames 2 to 5), at the same weight as "recent" and "search", so it no longer reads as the day's news. Frames 2 to 5 could be lifted onto any well-typeset documentation index (large section heading on the left, link list on the right) unchanged. The only things that tie them to arXiv are the monospace archive codes.

## 3. Figure
In the squint, the one figure is the two-line date headline on the red field. The 5x4 grid below it is a clear second level. Later frames:
- Frame 2: several things of equal weight. The search box, the row of discipline links and the "Physics" heading all compete, and none of them wins.
- Frame 3: one dominant thing, the "Mathematics" heading. It is dominant only because it is huge, not because it matters more.
- Frame 4: several of equal weight. "Computer Science", "Quantitative Biology", "Quantitative Finance" and "Statistics" are all set the same size, although CoRR carries 963 of the day's papers and q-fin carries 8.
- Frame 5: several things of equal weight, then none.

## 4. Emptiness
On the first screen the space is one shape: the right half above the headline, beside the intro paragraph, which is a good quiet block. Further down the empty space is scattered. Under every section heading the left column runs empty for the whole height of its list. Under "Physics" (frames 2 to 3) that is a white column roughly 1,100px tall that frames nothing. Under the three-line "Electrical Engineering and Systems Science" the reverse happens, and the right column sits empty below a two-line entry. No frame is deliberately quiet. The Physics left column is the gap that reads most like something failed to load.

## 5. Grouping
- **Rules doing distance's work.** In frame 2 a grey full-width rule closes the search band, and then about 60px later a heavy black rule opens Physics. That is two rules where one gap would do. In frames 3 to 5 every section has a heavy black top rule, every archive row has a hairline, and there is extra padding as well, so all three devices are used at once.
- **Equals that are not equal.** The fold grid gives hep-lat (1) and CoRR (963) identical cells. The order mixes Physics archives with math, CoRR, q-bio and the rest, so you cannot see that eleven of the twenty cells belong to one discipline. Lower down, single-archive sections like Economics get the same 64px heading as the eleven-archive Physics group.
- **Left edges.** The worst frame is 2, with about six left edges: page margin 64, link row 528, archive code 528, name 635, "new" 1085, "recent" 1187, "search" 1289. The nav-link row at 528 does not align with the select box or the buttons above it.

## 6. Tempo
The strip moves once. Frame 1 is the peak and the turn comes right after it, at frame 2, where red becomes white and the edition becomes a directory. After that it does not move again. Frames 3, 4 and 5 are interchangeable: a heading, a list and a rule, repeated. Read as an index, the rows are well made (code, name, count, recent, search on steady columns, subcategories in a wrapped block). The groups are over-headed, and the one real exception (CoRR, nearly half the day) gets no special treatment.

## 7. The ending
Side by side, frame 1 is a red poster with the date at 80px, and frame 5 ends with "About arXiv" (four links) and a grey footer line, "Counts from each archive's new listing for Wednesday, 9 December 2026." The date does come back, but as a small note above the footer. It does not answer the opening at anything like the same weight.

## 8. Pictures
There are no pictures. The thing itself, a paper, is never shown: not one title, author or abstract from the 2,085 being announced. The only made picture is the logo, and it is consistent. No text sits on a busy image, and there are no generated-image faults. The type is doing all the work, which is defensible for arXiv, but the page talks about papers without ever showing one.

## 9. The mark of a person
The archive codes, set in monospace as the main label (astro-ph, hep-lat, CoRR, q-fin), are the codes researchers actually type and cite, and they are given the hero position. The twenty counts also sum exactly to the 2,085 in the subhead. Someone who knows arXiv made those choices. The bolded "Materials on this site are not peer-reviewed by arXiv," kept up front, is another.

## 10. Faults
- **Desktop.** Nothing is clipped or colliding. The intro paragraph on red is small (about 15px), with a ragged right edge. The frame-2 nav links do not line up with anything. The double rule (grey, then black) between search and Physics looks like a mistake.
- **Phone.** The header is one row (logo, Search, Submit, Donate, Log in), and every main link can be reached. The first screen shows what the page is about: the headline appears at about 520px, after a six-line intro paragraph that takes the top third. Two-column codes fit, but CoRR and q-bio are cut by the fold.
- **Text.** "Counts from each archive's new listing for…" in the footer reads a little like a methodology note to the maker. It is acceptable, but it is the only place the day returns.

## 11. Seen before
Yes. A full-bleed brand-colour block with a giant grotesk headline, a sans plus mono pairing (it looks like IBM Plex Sans and Plex Mono), and a ruled grid of mono labels with right-aligned numbers is the 2024–26 editorial/"Swiss" template: developer-tool changelogs, the Are.na and Read.cv family, many design-studio sites. The lower half (big heading in a left column, list on the right, black top rules) is a standard documentation/index layout. It is coherent, and it is this year's template; the arXiv red and the codes are what keep it from being generic.

## 12. Against the old page
- **What it lost.** The old page fit the whole directory into about 1,600px, roughly one and a half screens. A regular could see every archive and subcategory at once and jump anywhere. The new page is about 4,500px, nearly three times as long, and the huge headings and empty left column are most of the difference. The old "Subject search and browse" box sat directly under the intro. Now it is the start of frame 2.
- **Would a regular know where they are?** Yes. It has the same logo, the same red, the same order, the same codes and the same new/recent/search links.
- **Care and memory.** The new page clearly looks more like one person cared about it. The new first screen is the one you would remember tomorrow. The old page is memorable only as "the plain arXiv page."

## Three changes, in order of effect
1. **Draw the counts and group the grid.** In the fold grid, draw each archive's count as a red-on-red bar scaled from hep-lat's 1 to CoRR's 963. Group the cells under small "Physics" and other-discipline labels so the day's shape is visible. Then repeat the same bar beside "new N" in every directory row, so the motif runs through frames 2 to 5.
2. **Shrink the directory to the old page's density.** Replace the 64px section headings and their empty left column with a narrow sticky discipline label (or a heading inline with the first row). Fold the frame-2 search box into one line under the header search. Drop the duplicated discipline-link row, since the grid already does that job. Aim for roughly half the current length.
3. **End on the day.** Close with a red band that answers the fold: repeat the date and the 2,085, and link to Catchup, the next listing day as published in arXiv's real announcement schedule, and Submit. Do not end on a grey footnote. If showing the papers themselves is wanted, use real titles from that day's listing feed rather than placeholder ones.

## One thing to protect
The first screen's date headline over the grid of monospace archive codes with that day's counts. It turns a directory into a daily edition, and it is unmistakably arXiv.

## One word
**poster**

## Scores (1–10)
| Measure | Score |
|---|---|
| Idea | 7 |
| Reach of the idea | 3 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 4 |
| Ending | 3 |
| Pictures | 3 |
| Finish | 7 |
| **Overall** | **5** |

## Old page vs new
**Better.** The new page has a real first-screen idea and much better typography and row structure. It loses the old page's density, and its idea stops after frame 1, so it is better, not much better.
