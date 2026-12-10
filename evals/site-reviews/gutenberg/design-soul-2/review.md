# Review: Project Gutenberg home, round 2 (unofficial concept)

Date 10 Dec 2026. Renders: `../after2/after2-desktop-fold.png`, `after2-desktop-full.png`, `after2-mobile-fold.png`; Hallmark shots in `../after2/.hallmark/shots/`; readback packet in `readback/`.

**No subagent tool in this session.** Following the skill's "Without subagents" section: the blind judge, the blind reader and the character check were **not run on myself**. They are marked `not run, packet ready`. Everything below labelled "self" is the lead's own reading.

## Five-second read from the screenshot alone (self-review, written before reopening intent.md)
`after2-desktop-fold.png`: "A free ebook library: a big engraved library hall, the sentence 'Project Gutenberg is a library of 79,824 free eBooks', a search box, a volunteers' 'we're back' note, and a shelf of real book covers along the bottom, numbered from No. 1 (1971) to No. 80012 (2026). I'd type a book into the search." Matches the intent card. Not evidence.

## Beside the current first screen (self)
`before/before-desktop-fold.png`: gold sentence, notice, ten covers in a pale card panel, icon tiles starting. `after2`: the same sentence, search and notice, eleven covers in the same first screen, inside a hall. Which would a stranger remember? I think the hall: it is the only picture any page in this category has (in the captured set), and the books are still there. Round 1's first screen is the one I would remember least of the three (text only, olive on blue). The honest risk: the hall is generated, and a reader may remember "a stock library picture" rather than "Project Gutenberg". That is exactly what the character check and the blind reader must test.

## First-screen gate (self)
- Five-second read: as above. Not tested on a stranger.
- Swap test: with the name covered, "79,824 free eBooks", No. 1 = The Declaration of Independence and a shelf of mixed generated and scanned covers point to this library only. A different library could use a hall picture; it could not use this shelf.
- Headline, sentence, search visible at 1280 x 800 (`.hallmark/shots/index-1280x800.png`) and at 390 (`after2-mobile-fold.png`). Pass, measured. At 1280 x 800 the shelf's gilt labels are cut by about 15 px at the bottom; covers are in view.
- Not the generated baseline (no carousel, no icon tiles, no cream/serif/clay, no split) and not the category demonstration (no wall of famous covers beside a headline: the control's move).
- Hallmark hero review and finish review in fresh context: **not run** (no subagent).

## The four checks
1. **True** (lead, checked against captures): pass. Every title, author and number from the live home page links (before/before-text.txt and round 1's captured `home.html`); No. 1 = The Declaration of Independence of the United States of America by Thomas Jefferson, released Dec 1, 1971, and the release date Dec 3, 2026 for 80001 to 80012 are tier 2 facts from the site's own book and listing pages (round 1, fetched 10 Dec 2026), not on the current home page, listed for the owner. The two engravings are illustrative, generated, and show no product, person, place claimed as the subject's, or fact. The page never says the numbers run in order. The shelf shows 80001-80004 and 80007-80012 because 80005 and 80006 are not in the live New Releases row; no gap is claimed.
2. **Particular**: not run, packet ready (`readback/`).
3. **Decided**: self only. Largest choice: the hall with the shelf. Absent though typical: a cover carousel, icon tiles, a feature-card row.
4. **Deep**: self only. Named ordinary place, the footer: "Latest eBook: No. 80012" on the same gilt label as the shelf. Own choice: the New Releases list carries the same labels. The help and link sections are quiet as specified.
5. **Character check**: not run, packet ready (`readback/pair-*`, key withheld in `pair-key.txt`).

## Task walk (lead, Playwright headless, `work/walk.js`; a script, not a subagent)
Task: "I want a free copy of Pride and Prejudice."
- 390: search field and Go! in the first screen (input bottom at 453 px). Submitting builds `https://www.gutenberg.org/ebooks/search/?query=Pride+and+Prejudice`, the live form's URL. Pride and Prejudice is also the first book in Most Popular. Pass.
- Keyboard at 1440: logo, About, Frequently Downloaded, Main Categories, Reading Lists, Search Options, PayPal, Donate, Quick search, Go!, Newsletter, then each book on the shelf. Every stop has a 2 px solid outline; bar stops use the ink colour (fixed during the sweep: the blue ring was 2.73:1 on the bar). Pass.
- 320, 390, 1280: no horizontal scroll (scrollWidth equals viewport). Pass.
- Images blocked at 390 (`work/noimg-390.png`): logo alt text shows, the hall falls back to the paper colour, covers become cloth-coloured boxes with numbers. Readable; the browser's broken-image icon shows on the boxes. Minor, not fixed.
- Reduced motion: the book lift is off (`transform: none` on hover). Pass.
- Console: no errors. Links copied from round 1, which checked all 62 gutenberg.org links (200 on 10 Dec 2026); not re-checked this round. External links not checkable here. During captures the proxy refused googletagmanager.com and redirector.gvt1.com; the page references neither (browser or font infrastructure), recorded only.
- Not walked: search results and no-results (they live on the site's own pages); 200 percent zoom.

## Builder: Hallmark 2.0.0, custom route
- `sloplint --render`, final: **0 FAIL, 0 REFLEX, 0 WARN, 3 WAIVED (49b x3), 1 DISMISSED (42), 4 NOTE** (19: the em dash inside the title "Till death—"; 58: 561 visible words, 166 words on one screen at the footer, a 9-word h1). NOTEs stand under `copy: verbatim`: the words are the owner's.
- First run had 12 FAIL and 9 REFLEX: off-scale spacing (fixed to tokens), focus-ring contrast on the bar (fixed), controls at 56 px (to 52), a 110 px section gap (raised), three column gaps (one token), malformed waiver lines (rewritten in the gate format).
- Overrides of builder rules, recorded in the stamp: engraving / drawing of the thing (47c, Spent list) dismissed because the engraving is the subject's own kept mark; the owner's 9-word h1 kept against the 7-word limit; the owner's copy kept against the 450-word budget; 49b waived for a catalogue title and a legal link label.
- Hero review and finish review in fresh context: **not run**. No finish word.

## Human pass: the marks made (each tied to the subject)
1. **Optical, by hand:** the h1 rag set with breaks and non-breaking spaces so "79,824 free eBooks" always holds together on its own last line, the number leading.
2. **Motion with a reason:** a book rises 8 px on hover or keyboard focus, as if taken off the shelf. Nothing else on the page moves.
3. **A small pleasure in an ordinary place:** the footer ends on the shelf's open end: "Latest eBook: No. 80012" on the same gilt label as the books.
4. **A line only this subject could have written, from its own material:** "WE'RE BAAAACK!!!!" on a paper slip in the middle of the hall, and "just a page a day will help!" set as the large line of How to Help.
5. **A deliberate asymmetry:** the shelf keeps a wide empty aisle between No. 1 and No. 80001, standing for the books between, and the two end books sit on taller two-line labels, so they stand higher than the rest. (Honest note: the raised ends came from the label height first; I kept it because it reads as the two ends on plinths.)
Also restored, not authored: the owner's check marks and the PayPal pill button.
Rejected during the pass: tilting the notice slip and the stickers note by a degree (the skill names a tilted sticker as a painted-on mark; removed).

## Sorted findings
1. Broken or invented fact: none found.
2. Blocked task: none.
3. Failed read-back: unknown; not run, packet ready.
4. Craft: first-screen weight at 1440 is about 624 KB (target about 550): the hall is 395 KB and eleven covers are not resized. At 390 the hidden mid-shelf covers still download. Not fixed. Shelf labels cut by about 15 px at 1280 x 800. Broken-image icons when images are blocked.
5. Preference: none acted on.

## Changed copy (before → after)
- "Project Gutenberg is a library of 79,824 free eBooks": unchanged (round 1 had shortened it; restored).
- New, not on the current home page: "No. 1 / Dec 1, 1971" and "No. 80012 / Dec 3, 2026" labels on the shelf; numbers 80001 to 80012 as labels; "Latest eBook: No. 80012, released Dec 3, 2026." in the footer.
- Hero sentence "No fees, no registration, completely free." (from the owner's check list, repeated in the hero).
- Category tiles (no heading) → heading "Main Categories" (the nav's own label).
- "Get Help" moved under How to Help as a sub-heading; wording unchanged.
- PayPal image button → a text button "PayPal" with the accessible name "Donate via PayPal".
- "WE'RE BAAAACK!!!!", "We'll", "this month's", "we're giving out stickers!" → curly apostrophes only.
- The Donate heart icon beside "New this month: we're giving out stickers!" → plain Donate button (same link).
Everything else is verbatim, including the check-mark list with its hyphens and "find more".
