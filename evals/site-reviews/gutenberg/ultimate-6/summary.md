# Summary: Project Gutenberg, round 6

Status: **draft, critique packet ready** (packet at `ultimate-6/critique/`; critic's review not yet received).

## The idea
Every book in the library has a number, counted from No. 1 in 1971 → the page is that number line, with real books hung from their numbers.

## The signature object: the number line, No. 1 to No. 80,012 (log scale)
- **Opening (first screen):** the line almost empty: No. 1 (the Declaration of Independence, 1971) alone at the left in a gold frame; the ten new releases (Nos. 80,001 to 80,012) in a row, their leaders all converging on the 80,012 end. Search above.
- **Decisive (peak, about 55% down):** the line unfolded at linear scale into 81 rows of 1,000: one mark for every catalogue entry, with "79,824" set alone above it. Pins on No. 1 and the newest. Blue marks show books in another language. The scale turn is the one place the log rule breaks.
- **Answered (ending):** the same line at the same width, now hung with No. 1, the ten most read and the newest, under "Pick a number between 1 and 80,012." with the same search. Donate and the stickers line are the closing secondary.
- Between them: No. 1 zoomed with its real files (price/effort); the most read as bars of real 30-day downloads tied by leaders to their numbers (fit); the right end with No. 80,012's credits and an empty dashed slot, "The next number" (trust).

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
- Cut: the four "✓" selling points as a list. Their content is carried by the internal-problem line (no fees, no registration, no app) and the "55+ years" link.

## Critic
Pending.

## Pictures
- Book covers and the logo are real files downloaded from gutenberg.org (`after6/assets/pg*.jpg`, `pg-logo-new.jpg`).
- `after6/assets/field.png` was drawn in code (Python/PIL) from `pg_catalog.csv`: one 2-pixel mark per catalogue entry, a thousand numbers to a row. Ink = English, sky blue = any other language, gold = No. 1 and Nos. 80,001 to 80,012.
- No generated pictures.

## Derived figures
- "About one book in five in one of 69 other languages": 16,613 non-English entries (16,607 in the catalogue plus 6 non-English new releases) / 79,779 entries = 20.8%. 70 language codes in the catalogue, minus English = 69.
- Log positions on the line = log10(n) / log10(80,012).
- Download bar heights = downloads / 47,420.

## Skills used
Design Soul (look.js; material.md Finding/Keep/True; idea.md Finding it, Tests, habits; score.md §2; space.md §1–3), cro-methodology (Quick Diagnostic), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (3 Concrete, 4 Credible), top-design (Design Process 1–2), Hallmark (floor, lint twice). Not opened: refactoring-ui, web-typography, steve-jobs-design-review, ux-heuristics. Their checks were done from the fallback lines (phone at 390, every control, trunk test).

## Not checked
- The catalogue CSV runs to 8 Nov 2026 (79,769 entries, up to No. 79,956). The field fills Nos. 79,957 to 80,000 only where the home page listed them, so the last row shows gaps that may not be real.
- Download counts change daily. They were read on 12 Dec 2026.
- Links were written from the live site's hrefs and URL patterns (`/ebooks/1.epub3.images` and similar). Not every one was clicked.
- Keyboard order and screen-reader reading of the line were not tested beyond the markup.
- Tablet widths between 1000 and 1180 px were not looked at.
