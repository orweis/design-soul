# Review: arXiv home page (unofficial redesign concept)

Strip frames: 1 = fold and the start of the subject index, 2 = rest of the index, 3 = "Until it has a number" announcement week and the start of "The number counts", 4 = the monthly-submissions chart and "Materials on this site are not peer-reviewed", 5 = two real first pages and "Given at 20:00. Readable by anyone.", 6 = closing search, "Free to read. Free to submit." and footer.

**1. The idea.** A paper on arXiv becomes real when it is given its number at 20:00. The page is built around the identifier stamp that runs up the margin of every arXiv PDF: it opens with the number still blank and ends with the number filled in.

**2. Reach.** The idea works in frame 1 (the vertical stamp `arXiv:2612.[_____] v1 [______] given at 20:00 ET`), frame 3 (`arXiv:YYMM.NNNNN` in the margin, the Sunday–Thursday week with "given 20:00" in each column, Friday and Saturday ruled out as "no announcement"), frame 4 (the bar chart of every month from 9108 to 2612, with the fifth digit arriving at 1501), frame 5 (real first pages with the stamp in their margins) and frame 6 (the filled stamp `arXiv:2612.17330 v1 [hep-th] 10 Dec 2026`). Frame 2 is the subject index and nothing else, and could sit on any archive's site unchanged. The index in frame 1 is also generic apart from the monospaced archive codes (`[astro-ph]`, `[cond-mat]`) set in a gutter.

**3. Figure.** In the squint the first screen has no single figure. The black header bar and the blue Search button are the darkest things. The vertical stamp, which is the idea, comes through only as a faint grey column with a few red marks. Later frames: frame 2 has none (an even grey of links); frame 3 has one each (the headline, then the week grid); frame 4 has one, the chart, which is the strongest image on the page; frame 5 has two of equal weight (the paired PDFs), which suits a comparison; frame 6 has one, the big filled stamp.

**4. Emptiness.** On the first screen the empty space is one shape: a block to the right of the intro and search (about x 1070–1440, down to the subject select). It is calm but says nothing. Frame 3 is allowed to be quiet: the week grid's tall empty columns between "received…" and "given 20:00" are the wait, and that space has a meaning. The chart's upper left in frame 4 is a large empty beige field above the 1990s bars. It reads as the chart's own space, not a failed load, but it is the biggest unused area on the page. Nothing reads as a missing section.

**5. Grouping.** Rules and bands are mostly earned. The tone change for the chart band and the hairline before "Until it has a number" mark real changes of subject. The boxes round the two PDFs are page edges, not decoration. In the index, every sub-category link is underlined blue. Each row becomes a block of underlines where weight alone could have ranked the archive name over its sub-fields. The `new, recent, search` triplets are equals and look it. Physics has thirteen archives in the left column, set against four whole groups on the right; the masonry also changes the familiar order (Statistics, EESS and Economics now sit under Physics). The worst frame is frame 1, with seven left edges: logo, stamp, intro/search, right-aligned code gutter, left list, right-column code gutter, right-column list.

**6. Tempo.** The strip moves, but late. Frames 1–2 are the index, and for a home page that is the right thing to put first. As an index it is well made: monospaced codes in a gutter, archive names in a larger weight, sub-fields below. The turn is frame 3 ("Until it has a number, nobody can cite it."). The peak is frame 4, the chart rising to `2610: 42,152` with the current month as a red stub. Frames 4 and 5 then share a second headline ("not peer-reviewed") that sits between the peak and the ending. No run of frames is interchangeable.

**7. The ending.** First and last side by side: the empty red slots in frame 1 are filled in frame 6 with a real identifier, the same size, in the same margin. The ending answers the opening at full weight. The search bar comes back under "Given at 20:00. Readable by anyone." with "Browse every subject" and "Submit a paper", so the loop closes on the page's job. The best part of the page.

**8. Pictures.** The thing itself is shown: two real arXiv first pages (0704.0001v2, the first paper in the current numbering, and 2612.17330v1 from this week), with their margin stamps and even the old hyperref link boxes. The made pictures (week grid, chart, stamp) are all by one hand: the same serif for identifiers, the same red for "the number", the same grey ink. Each shows something particular, and none is a sticker. No text sits on a busy picture, and there are no generated-image faults.

**9. The mark of a person.** The annotation at 1410, "Four digits nearly full. From 1501, five.", and the slot counts in the fold stamp: five boxes for the number, six for an archive code the length of `hep-th`. Also the week grid's "received Thu 14:00 to Fri 14:00", which only someone who has waited for a mailing would draw.

**10. Faults.**
- The empty slots in the fold stamp are drawn as hollow red rectangles, which look exactly like missing-glyph "tofu" boxes. On the phone the stamp is horizontal and set as the headline, so a visitor's first impression may well be that the font failed to load. This is the main finish risk.
- The search box appears twice in the fold (the big field, then a "Search" link beside the subject select) and again at the end. That is defensible, but the select's link reads as a second, competing search.
- The fold stamp reads bottom-to-top and is pale grey at its start, so it is easy to miss on desktop.
- Phone: the header is one row (logo and "Menu"). Search is on the first screen. Submit, Donate and Log in are behind Menu. The first screen does say what the site is. No text reads as a note from the maker to themselves. "Unofficial design concept. Not affiliated with arXiv." in the footer is a proper disclaimer.

**11. Seen before.** The parts are familiar: IBM Plex-style sans with a bookish serif, a large bold sentence headline over a short paragraph, a single-hue bar chart on a beige band, rotated marginal labels. Those are this year's editorial-explainer kit, as on many Stripe-Press-like or data-journalism story pages. The rotated label, though, is the arXiv PDF watermark itself, not a style borrowed for show. That keeps the page from being a template.

**12. Against the old page.** The old page was all index: one dense full-width list, Physics through Economics in the canonical order, bold archive codes inline, and an "About arXiv" list at the end. The new page keeps every archive, sub-field and `new, recent, search` link, along with the black header and logo, so a regular visitor knows where they are at once. What is lost:
- the canonical group order (the two-column masonry moves Statistics, EESS and Economics);
- the one-glance density of the old list (the index now takes two screens, not one and a half);
- the search icon in the phone header.

The new page plainly looks like one person cared about it, and it is the one you would remember tomorrow. The old page is remembered only for being unchanged since the 1990s.

## Three changes, in order of effect

1. **Draw the empty slots so they cannot be read as missing glyphs.** Draw them as red hairline underscores, or as the red `NNNNN` the page already uses in frame 3's `arXiv:YYMM.NNNNN`, with a small "next numbers Sunday 20:00 ET" taken from the real announcement schedule. Do this on the phone above all, where the stamp is the headline.
2. **Give the idea a foothold inside the index screens.** Put the archive code gutter (`[astro-ph]`, `[hep-th]`) in the same serif as the stamp, and add one line under the fold search that says when the next numbers are given (from the real schedule) and links down to frame 3. A visitor who only browses still meets the 20:00 idea, and frames 1–2 stop being liftable.
3. **Quiet the index texture and fix its edges.** Drop underlines from the sub-field links (keep the colour, underline on hover) so the archive names carry each row. Restore the canonical group order (Physics, Mathematics, Computer Science, Quantitative Biology, Quantitative Finance, Statistics, EESS, Economics) in reading order across the two columns. Move "The number counts" heading and paragraph into the empty upper left of the chart in frame 4, so the band is one figure, not text above a void.

## One thing to protect

The opening and closing stamp: `arXiv:2612.[_____] v1 [______] given at 20:00 ET` in the fold, answered by `arXiv:2612.17330 v1 [hep-th] 10 Dec 2026` at the end, beside the real first pages. Any revision must keep the blank-then-filled arc, the same placement and the same size.

## One word

**Composed.**

## Scores (1–10)

| Measure | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 8 |
| Finish | 6 |
| **Overall** | **7** |

**Old page or this one:** this one is **much better**. It keeps every function and link of the old index and adds an idea, a sequence and an ending that belong to arXiv alone. The one real regression is the tofu-like slots in the fold stamp.

## Extra metrics

| | Novelty | Wow | Cohesion | Compelling |
|---|---|---|---|---|
| New | 8 | 7 | 8 | 6 |
| Live (before) | 3 | 1 | 4 | 3 |

- **Novelty:** the blank stamp of frame 1, filled in frame 6, borrows the arXiv PDF margin watermark and could belong to no other site. The live page is a plain HTML list that only its age makes distinct.
- **Wow:** the chart in frame 4, rising from 9108 to 2612 with the fifth digit arriving at 1501, and the filled stamp in frame 6 are moments you would show a colleague. The live page has nothing that stops the eye.
- **Cohesion:** frames 3–6 run as one story from waiting, to counting, to the real paper, to the number given, and the end answers the start. Only the index frames 1–2 could be moved. The live page is one look and one list, with no arc.
- **Compelling:** you feel the 20:00 moment and the scale of 3.29 million papers, but the pull goes to search and browse rather than to anything urgent. The live page is merely usable.
- **Action the new page wants:** search arXiv or browse a subject's new papers (with submitting a paper second).
