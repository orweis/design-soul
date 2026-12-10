# Stage 4 judgment

## Blind judge (self-review, labelled)
No subagent tool. The judge role was done by the lead after writing all three sketches, so it is not blind: the lead knew the brief and wrote the sketches. Recorded for completeness; it is the weakest evidence in this file.

Images: `A/A-desktop-fold.png`, `A/A-mobile-fold.png`, `B/B-…`, `C/C-…`, and the current site `../../before/before-desktop-fold.png`, `before-mobile-fold.png`. Name list given (shuffled): arXiv listing, Hacker News, SQLite, Lobsters, Techmeme, Slashdot, Berkshire Hathaway.

| | What is it, for whom | Could be mistaken for | Eye lands first | Remembered tomorrow | Made by habit |
| --- | --- | --- | --- | --- | --- |
| A | A dark ranked table of tech links with points; for HN-like readers | A HN dark-mode userscript; Lobsters in dark | the orange points column | "points in orange" | dark-plus-one-accent product table; slab serif on dark |
| B | A tech news front page with a featured lead story; general readers | Any blog/news theme; Techmeme-ish | the giant "1" and headline | the big headline, not whose it was | hero-plus-grid; humanist sans magazine |
| C | A packed three-column digest of tech links; for scanners | Techmeme; a newspaper-styled HN clone | the masthead "Hacker News" and big Y | the masthead | newspaper costume, serif-on-paper (saturated cream+serif) |
| Current | HN, unmistakably; returning readers | nothing | orange bar, then story 1 | the orange bar | nothing looks made by habit; it looks unmaintained |

**Which would a design lead fight for?** C, of the three: it keeps density and makes figures comparable. Made safer it would lose its columns and become the current page with a serif. **But the current site beats all three for its likely audience:** it is the only one of four that is recognisably HN at thumbnail size, it shows 25 stories above the fold at 1440 (A: 12, B: 10, C: 18), it keeps reading order single-column, and it obeys its own rule that no title is made to stand out (B breaks it outright; A makes points orange; C makes titles bold serif).

## The lead's look (order from `world.md`)
1. **Thumbnail.** Current and C have shapes; A reads as "dark table", B as "magazine". Only the current site is distinguishable from the generated baseline and from the cohort at a glance; B is close to the baseline.
2. **At 390.** A hides its age column, which removes half its demonstration. B gives 40% of the phone screen to one story. C survives best. Current survives but its subtext is gray-on-paper at 3.54:1 and the vote triangle is a small target.
3. **Headline aloud.** There is no headline. The first line is story 1's own title. Any headline would be invented copy.
4. **Subject's material removed.** All three lose facts if the stories go; only the current loses its identity if the orange bar goes. A and C removed or demoted the bar.
5. **Next screen obvious.** Current and C (the list continues). B's next screen is unclear (grid continues? new mass?).

## Decision
**Restraint.** None of the three beats the current first screen for returning readers. The direction is the current design with a short list of changes, each with its reason (`../intent.md`).

**Taken from the losers (tested pieces only):**
- From C at 390: subtext at phone size reads fine once its gray is darker; confirms the contrast fix, not C's serif.
- From A: the page can hold a dark ground with the orange bar intact and still read as HN's; used only under `prefers-color-scheme: dark`, never as the default.

**Given up:** A's visible ranking mechanism (points and age as aligned columns) and its quote from the FAQ; B's single dominant lead story and open air; C's 18-row packed columns with right-aligned figures, the newspaper masthead and the enlarged Y.
