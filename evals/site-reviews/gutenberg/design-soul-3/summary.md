# Summary: Project Gutenberg home page, round 3

Status: one round of fresh eyes (critic's word: **composed**), revised once. The draft captures are in `design-soul-3/draft/`.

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

- Turn: beat 4, the silent "Before all of them, one." The count stops and a hard cut follows.
  - In the draft the turn was beat 3. I moved it after revision, because the critic read the turn at beat 4.
  - Beat 3 (the most-downloaded books in catalogue order, 11 to 2,701) is now the development.
- Peak: beat 5, No. 1 on the one dark screen.
- Ending: the same composition as the opening. "No." over six empty drawn digit cells at hero size, a drawn blank cover on the line, "The next number has not been given yet", the Distributed Proofreaders and Fix and improve lines, and Donate.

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
- **Merged (after revision):**
  - headline, notice, subjects and New Releases into the opening
  - "How to help" into the ending caption
  - Get Help, Newsletter, Audio Books, the four free statements, useful links and social links into the footer
  - The two social columns are kept as separate headed groups ("Our social media" and "Feeds of new books"), side by side, so they no longer look duplicated.

## Pictures

- Only Project Gutenberg's own cover images (21) and its logo, downloaded from gutenberg.org into `after3/assets/`.
- No generated pictures. No picture of No. 1's cover is used: its plain text is the picture.

## Builder

- Hallmark 2.0.0, custom route (scaffolded with `theme.mjs scaffold --custom`). The stamp is in `after3/styles.css`.
- Final sloplint after revision: **2 FAIL, 5 REFLEX, 8 WARN**. FAIL 58 now counts 226 words on the footer screen, which is all owner text that moved there. Overrides:
  - **FAIL 19, dash.** The dash is in the book title "Till death—" (No. 80,003). The title stays.
  - **FAIL 58, 178 words on one screen.** This is the ending: Distributed Proofreaders plus the three help columns, all the owner's own text carried from the old page. The Keep list wins.
  - **REFLEX 23, accent covers 10.5% of the first screen.** The gold "80,012" is the figure. Kept.
  - **REFLEX 49b.** Long footer link labels wrap. These are the owner's labels.
  - **WARN 58/77, the word and section budgets.** Dismissed as list and verbatim content.
  - **WARN 41, accent-ink against accent.** The two colours are never paired.
- I did not write a waiver into the stamp for these overrides. My first waiver for 38iii was rejected by its guard, so I fixed it instead.
- Hallmark's hero review, its finish review and its log step were not run.

## Fresh eyes

One round (`critique/round-1.md`). Word: **composed**. The thing to protect was the dark No. 1 spread, which is untouched.

1. **Land the ending at full size.**
   - Done: the next number is shown as six empty drawn digit cells at the size of 80,012, with a drawn blank cover. The proofreader caption has Donate beside it, and the help columns moved to the footer.
   - Declined: the specific "80,013". The next number is not known. 80,005 and 80,006 returned 404 on 2026-12-10, so numbers are skipped.
2. **Run the count unbroken.**
   - Done: the subjects moved to the right column of the first screen (below the number on the phone), and the value statements moved to the footer. Beats 1 to 4 are now one descent.
   - The 79,824 / 80,012 contradiction is resolved in the caption, in true words: "Numbers are not a count: the library holds 79,824 books."
3. **Captions and phone.**
   - Done:
     - the author is on its own italic, muted line
     - the new-releases row is filled to the measure with 12 slots, adding the real No. 80,000 (Audubon)
     - 80,006 and 80,005 are drawn as blanks with a dated note
     - wider gaps for the four-digit numerals
     - phone header: one row with logo, a Search toggle and Donate, then one scrolling menu row
   - Declined: "no gap in the numbers", because the gap is real.
   - Declined: the two-line title cap. Clamping hid title text under the author (Hallmark FAIL 73), and shortening titles would rewrite them.

The strip went from 7 frames to 6. The ledger frame is gone, and the ending frame now shows a large blank number where there was a thin bar. The cost: the first screen's quiet area is smaller and scattered (consolidation 0.31 to 0.16), because the subjects now sit in the right column. No second critic round was run.

## Not checked

- No second fresh-eyes round after the revision.
- The phone Search toggle needs JavaScript. Without it, the form simply shows.
- Screen reader pass not done.
- Contrast was computed only by the lint (no failures). It was not measured by hand on the gold over the dark ground.
- Not checked whether the downloaded covers may be reused off-site; they are PG's own images.
- 79,824 and the new releases are dated as read on 2026-12-10. The page itself does not print the date read next to 79,824, which is the site's own live count.
- Placement of "Before all of them, one." on the phone was checked only by one full-page phone capture.
- Fonts load from Google Fonts. Offline, the page falls back to Georgia and the system monospace.
