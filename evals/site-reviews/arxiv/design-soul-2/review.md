# Review: arXiv, round 2

## Lead's five-second read (self-review, written from the screenshot before reopening intent.md)
"A red page from arXiv that tells me what came out on Wednesday 9 December: 2,085 papers, and how many in each field by its code. CoRR 963, math 433, hep-lat 1. I would click my code." Weaker than a blind read; labelled self-review.

## Beside the old page and round 1
Looking at `before/before-desktop-fold.png`, `after/after-desktop-fold.png` and `after2/after2-desktop-fold.png` together: the old page is a wall of blue links; round 1 is the same wall made orderly; round 2 is the only one of the three a stranger would describe tomorrow ("the red one with the codes and the day's numbers"). The honest risk is the opposite of round 1's: the red field is loud for a daily tool, and the numbers are a dated snapshot that only stays true if served live.

## Checks
| Check | Result | Who |
| --- | --- | --- |
| True | Pass, lead inspection: every count is the "New submissions (showing N of N)" figure on arxiv.org/list/<archive>/new for Wednesday, 9 December 2026, fetched 10 December (`work/fetch/`, `work/day.json`); 2,085 is their sum (derived, listed for the owner); the intro sentence, disclaimer, taxonomy, About, acknowledgement and footer are verbatim from the 9 December capture. No images. | lead |
| Particular (blind reader) | not run, packet ready (`readback/`) | parent session |
| Decided | Self-review: largest choice = the full-bleed red field of twenty code tiles with counts; typical thing left out = a search-pill hero, featured or trending papers, subject cards with icons, a stats strip. | lead |
| Deep | Self-review: named in advance, the econ row: "new 7" beside the code, the same pair as the red tile. Second place: the 404, which is the red field with the twenty codes and no counts. | lead |
| Character check | not run, packet ready (`readback/character-pair-*`, key in `key.txt`) | parent session |
| Task walk | Scripted Playwright (not a person): no horizontal scroll at 320, 390, 1280, 1440; no page errors; 283 links (round 1's 262 plus 20 tiles and one Catchup link); keyboard order skip link, logo, search field, Submit, Donate, Log in, then the tiles, all with a visible outline (white 2px on red, light blue on the bar, blue on white); headline, sum and fourteen tiles above the fold at 390 x 844 and all twenty at 1280 x 800. Reduced motion: only a border-colour hover transition exists and it is removed. Subject-form Search still needs JS (carried from the live page). Links not followed live. | lead, scripted |
| Builder | Hallmark 2.0.0 custom route, `sloplint --render`: 0 FAIL, 0 WARN, 1 DISMISSED (77), 3 NOTE (58, copy: verbatim). Waivers on 58 and 77 were rejected by the linter (58 is Floor; 77's reason shared no word with the page) and removed; 58 stays as NOTE and is recorded as an override. Hero and finish reviews in fresh context not run (no subagents). | linter; reviews not run |

## Findings acted on
1. Red token first set at oklch 47.6% (darker than arXiv's #b31b1b); corrected to oklch(49.3% 0.186 27.5) = #b31b1b. White on it is 6.8:1.
2. Hallmark 78 (section heads too small against the hero head): field heads raised to the section size.
3. Hallmark F17 ("Electrical Engineering and Systems Science" squeezed to four lines): field column widened from 3/12 to 4/12.
4. Hallmark F15 (three column gaps): unified to 40px.
5. 404 title had invented wording; changed to "Not found | arXiv.org e-Print archive".

## Human pass (marks)
1. Optical: the display headline is pulled left by 0.055em so the stem of "N" aligns with the sentence above it, and the date is broken by hand after "Wednesday," at desktop widths.
2. Copy only arXiv could write: the headline is its own listing-page phrase, "New listings for Wednesday, 9 December 2026", and the footer gives the source of the counts in one plain line.
3. A small pleasure in an ordinary place: the 404 is the red field with every archive by its code ("No archive has that address. Every archive, by its code:"), and text selection uses arXiv red.
4. A refusal made visible: hep-lat with 1 submission gets the same tile as CoRR with 963; arXiv order is kept instead of sorting by size.
Motion: none, on purpose. No fifth mark was found that was not paint.

## Misses
- No blind judge, blind reader, character check or Hallmark fresh-context reviews ran (no subagents); packet prepared.
- The counts are a snapshot dated 9 December 2026. The concept depends on arXiv serving them live at each announcement; that is an ask, not a fact.
- Direct competitors (bioRxiv, SSRN, OpenReview, Semantic Scholar) not seen; only-ness unchecked against them.
- info.arxiv.org refused again; About, Help and Submit pages not read.
- Masking cannot hide the subject: the codes are the content.
- Sketch round: the three sketches came from one agent in sequence; B's giant code had a descender collision left unfixed as sketch roughness.
