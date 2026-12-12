# Summary: Project Gutenberg, round 6

Status: **final** (one revision made after the outside critic's review, `ultimate-6/critique/review.md`; draft captures in `ultimate-6/draft/`).

## The idea
Every book in the library has a number, counted from No. 1 in 1971 → the page is that number line, with real books hung from their numbers.

## The signature object: the number line, No. 1 to No. 80,012 (log scale)
- **Opening (first screen):** the line almost empty: No. 1 (the Declaration of Independence, 1971) alone at the left in a gold frame; the ten new releases (Nos. 80,001 to 80,012) in a row, their leaders all converging on the 80,012 end. Search above.
- **Decisive (peak, about 55% down):** the line unfolded at linear scale into 81 rows of 1,000: one mark for every catalogue entry, with "79,824" set alone above it. Pins on No. 1 and the newest. Blue marks show books in another language. The scale turn is the one place the log rule breaks.
- **Answered (ending):** the same axis at the same width, under "Pick a number between 1 and 80,012." with the same search. Above it is one row of covers: No. 1, the ten most read and No. 80,012 last in gold, each tied by a leader to its number. After them is a dashed slot, "The next number", with the leader running past 80,012 and the two secondary links inside it: Proofread a page a day, and Donate.
- Between them: No. 1 as the opening of its own plain-text file, with its real formats (price/effort); the most read as bars of real 30-day downloads tied by leaders to their numbers (fit); the right end with No. 80,012's credits and an empty dashed slot, "The next number" (trust).

## The one action
Search by title, author or number. The old first screen had about 21 exits (logo, search, Go, PayPal, Donate, 5 nav links, 6 About items, Newsletter, 10 covers, find more). All of them are still reachable from the new first screen.

## Objections and proof
| Objection | Proof used |
|---|---|
| Price: what's the catch? | Internal-problem line built from their own "No fees, no registration"; Hart's "Literature should be as free as the air we breathe." |
| Effort/fit: will it work on my device? | No. 1's real formats and sizes (Plain Text 30 kB, EPUB3 2.3 MB, Kindle 2.6 MB, read online) |
| Fit: anything I'd read? | Ten most read with real 30-day downloads (12 Dec), the nine categories, reading lists |
| Trust: who made it? | No. 80,012's published credits (Rita Farinha, Laura Natal, the Online Distributed Proofreading Team, National Library of Portugal); the DP sentence |
| Legal | "Public domain in the USA." plus the permissions link |

## Kept, cut, merged, moved
- Kept: logo file (same place, same size), the gold headline sentence verbatim (amplified to 64px), the brand blues, teal and navy, search + Go!, Donate, all five nav items and the six About items (in a details menu), "WE'RE BAAAACK!!!!" verbatim, new releases (ten real covers, first screen), most popular (ten real covers), nine categories, and every link from Get Help, How to Help, Useful Links, Newsletter, Audio Books, Social, Greg Newby, and the footer.
- Merged: the PayPal badge into the Donate button (same destination family); the two-row header into one row.
- Moved: the help and link blocks to below the ending, compressed into one index.
- Moved: the stickers sentence now sits with Donate in the index under the ending.
- Cut: the four "✓" selling points as a list. Their content is carried by the internal-problem line (no fees, no registration, no app) and the "55+ years" link.

## Critic
Word: **composed** (overall 7, "much better" than the old page). To protect: the number line as the single motif, and the dashed "next number" slot.

| Change asked | What I did |
|---|---|
| 1. Redraw the closing axis with frame 3's leader method; 80,012 last in gold, the next slot after it, the donate/DP links beside it | Done. One row of 12 covers plus the slot, leaders to the log axis, a dashed leader from the slot past 80,012. Proofread and Donate links sit inside the slot. The stray stickers line under the search was removed. |
| 2. Explain 79,824 vs 80,012 with the project's real reason; show it in the grid legend; fix the orphan gold swatch | Done, from GUTINDEX.ALL: 121 numbers "Not Used", 30 reserved (182 to 199 for a Project Gutenberg Encyclopedia, 1984 for Orwell, 2001 for Clarke), and 27 (9116 to 9142) computer-generated audio books "missing and presumed lost". That accounts for 178 of the 188. The copy says "most of the 188". Those numbers are drawn in the library red from PG's own stylesheet (#a01f13). The legend is now four labelled rows, and No. 1 and the newest ten are drawn larger in gold. |
| 3. Replace the repeated Declaration cover with No. 1's plain-text opening; caption the hero's new releases | Done. The first twelve lines of `/ebooks/1.txt.utf-8` (Hart's note on the disk pack "the size of a large cake in a cake carrier") are set in IBM Plex Mono, linked to the file. On the phone they are reflowed as paragraphs. The hero's ten covers now carry short titles. |

Also fixed from the review: the Main categories sidebar moved under the chart as one row of links, so the chart's axis is full width like the others. Titles under the hero covers made room in the opening line (height 262 to 300 px).

## Pictures
- Book covers and the logo are real files downloaded from gutenberg.org (`after6/assets/pg*.jpg`, `pg-logo-new.jpg`).
- `after6/assets/field.png` was drawn in code (Python/PIL) from `pg_catalog.csv` and `GUTINDEX.ALL`: one 2-pixel mark per eBook number, a thousand to a row. Ink = English, sky blue = another language, library red = Not Used/Reserved/lost, gold = No. 1 and Nos. 80,001 to 80,012, drawn wider.
- The opening lines of No. 1's plain-text file, quoted verbatim from gutenberg.org.
- No generated pictures.

## Derived figures
- "Most of the 188 empty ones": 80,012 − 79,824 = 188. 178 of them have a published reason in GUTINDEX.ALL (121 Not Used + 30 Reserved + 27 lost).
- "About one book in five in one of 69 other languages": 16,613 non-English entries (16,607 in the catalogue plus 6 non-English new releases) / 79,779 entries = 20.8%. 70 language codes in the catalogue, minus English = 69.
- Log positions on the line = log10(n) / log10(80,012).
- Download bar heights = downloads / 47,420.

## Skills used
Design Soul (look.js; material.md Finding/Keep/True; idea.md Finding it, Tests, habits; score.md §2; space.md §1–3), cro-methodology (Quick Diagnostic), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (3 Concrete, 4 Credible), top-design (Design Process 1–2), Hallmark (floor; lint once to find and once to confirm on the draft; after the revision, four more runs to clear faults the revision itself introduced). Not opened: refactoring-ui, web-typography, steve-jobs-design-review, ux-heuristics. Their checks were done from the fallback lines (phone at 390, every control, trunk test).

## Not checked
- The field is drawn from the CSV (to No. 79,956), GUTINDEX.ALL (to No. 79,997) and the home page (80,001 to 80,012). Fourteen numbers stay blank: Nos. 79,998 to 80,000, 80,005 and 80,006, and a few listed in GUTINDEX but missing from the CSV. Four of them are real books that I could not place.
- On the phone the closing row has no axis or leaders; the covers carry their numbers as text instead.
- Download counts change daily. They were read on 12 Dec 2026.
- Links were written from the live site's hrefs and URL patterns (`/ebooks/1.epub3.images` and similar). Not every one was clicked.
- Keyboard order and screen-reader reading of the line were not tested beyond the markup.
- Tablet widths between 1000 and 1180 px were not looked at.
