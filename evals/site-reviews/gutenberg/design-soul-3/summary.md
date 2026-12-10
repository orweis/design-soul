# Summary: Project Gutenberg home page, round 3

Status: **draft**. Fresh eyes: not run, packet ready (`design-soul-3/critique/`).

## Idea

The catalogue runs from No. 1 to No. 80,012, so the page walks down the numbers, from the newest book to the first.

Rules
- Shape: the shelf line. A hairline that every book stands on, with its number under it.
- Behaviour: everything is filed by number. Books carry "No." and their number. Entries that are not books have no number.
- Limit: Literata for words, IBM Plex Mono for numbers only. Near-white ground. PG's blues only in the two carried top bands and the footer. No cards, icons, shadows or generated pictures.
- Signal: PG's headline gold, darkened, means "a catalogue number" and nothing else.
- Voice: a librarian with the ledger open. "Released 3 December 2026, free like every number before it."
- Break: No. 1 gets the only dark ground, a full-bleed line, the number at poster scale, and the book as plain text instead of a cover.

## Story, turn, peak

1. Once, a reader wanted a book and met fees, accounts and apps.
2. Every day, Project Gutenberg gives the next book its number, free. This week it reached No. 80,012.
3. Until you walk down the numbers and find that the books everyone reads have some of the smallest.
4. Because of that, any of them can be found by subject and read in a browser.
5. Until finally the line reaches No. 1, the Declaration of Independence, typed by Michael Hart in 1971.
6. Ever since, volunteers make the next number a page at a time, and that number has not been given yet.

- Turn: beat 3, the ten most-downloaded books, set in catalogue order. The numbers drop from 80,0xx to 11 through 2,701, and the covers and numbers grow.
- Peak: beat 5, No. 1 on the one dark screen. The silent beat ("Before all of them, one.") comes just before it.
- The only hard cut is at the peak, not at the turn. That departs from `score.md`.
- Ending: the same composition as the opening. "No." over an empty gold underline, with an empty dashed place on the line where a cover would stand, then "The next number has not been given yet" and the Distributed Proofreaders sentence.

## Kept, cut, merged

- **Carried:**
  - the real logo file, in the same corner and at the same size
  - both blue top bands, with search, Donate and all five menu items
  - the headline sentence
  - "WE'RE BAAAACK!!!!" as written (straight quotes made typographic)
  - both shelves of real covers
  - the nine categories
  - the four checkmarks and the link about Greg Newby
  - Get Help, How to Help, the Newsletter and Audio Books lines
  - the useful links, social links and feed links
  - the footer links and ibiblio
  - the stickers line
- **Amplified:**
  - the gold now marks every catalogue number
  - the New Releases shelf leads to the newest number, shown huge
  - Most Popular became the turn
- **Retired:**
  - the PayPal button. Donate stays, and the donate page offers PayPal.
  - The About dropdown items are no longer on the first screen. They are reachable through About and the footer.
- **Merged:**
  - headline, notice and New Releases into the opening
  - categories and checkmarks into one ledger
  - help, volunteering, newsletter and audio into the ending
  - links and social into the footer
- **Reordered:** the categories now come before Most Popular, so that the turn sits just before the peak.

## Pictures

- Only Project Gutenberg's own cover images (21) and its logo, downloaded from gutenberg.org into `after3/assets/`.
- No generated pictures. No picture of No. 1's cover is used: its plain text is the picture.

## Builder

- Hallmark 2.0.0, custom route (scaffolded with `theme.mjs scaffold --custom`). The stamp is in `after3/styles.css`.
- Final sloplint: **2 FAIL, 4 REFLEX, 8 WARN**. Overrides:
  - **FAIL 19, dash.** The dash is in the book title "Till death—" (No. 80,003). The title stays.
  - **FAIL 58, 178 words on one screen.** This is the ending: Distributed Proofreaders plus the three help columns, all the owner's own text carried from the old page. The Keep list wins.
  - **REFLEX 23, accent covers 10.5% of the first screen.** The gold "80,012" is the figure. Kept.
  - **REFLEX 49b.** Long footer link labels wrap. These are the owner's labels.
  - **WARN 58/77, the word and section budgets.** Dismissed as list and verbatim content.
  - **WARN 41, accent-ink against accent.** The two colours are never paired.
- I did not write a waiver into the stamp for these overrides. My first waiver for 38iii was rejected by its guard, so I fixed it instead.
- Hallmark's hero review, its finish review and its log step were not run.

## Fresh eyes

Not run, packet ready: `critique/{fold,full,mobile,squint,strip}.png`, `critique/before/` and `critique/brief.txt`.

Self-check (not evidence):
- Q2 Reach: the idea shows in every frame except the help columns in frame 6, which could be lifted onto any site.
- Q3 Figure: frames 1, 3, 4 and 5 each have one dominant thing. Frame 2 (categories) and frame 6 (help) are flat.
- Q6 Tempo: the turn and peak can be found in the strip without reading.
- Q7 Ending: the last frame pairs with the first, but the blank number is a weak figure.

## Not checked

- The page has not been through fresh eyes.
- Screen reader pass not done.
- Contrast was computed only by the lint (no failures). It was not measured by hand on the gold over the dark ground.
- Not checked whether the downloaded covers may be reused off-site; they are PG's own images.
- 79,824 and the new releases are dated as read on 2026-12-10. The page itself does not print the date read next to 79,824, which is the site's own live count.
- Placement of "Before all of them, one." on the phone was checked only by one full-page phone capture.
- Fonts load from Google Fonts. Offline, the page falls back to Georgia and the system monospace.
