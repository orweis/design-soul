# Review: Project Gutenberg home (unofficial concept)

Date 10 Dec 2026. Renders: `../after/after-desktop-fold.png`, `after-desktop-full.png`, `after-mobile-fold.png`; Hallmark shots in `../after/.hallmark/shots/`; masked renders in `captures/masked/`.

**No Agent/Task tool was available in this session. Every reader below is the lead, who wrote the brief, the soul statement and the page. None of these readings is blind. They are self-review and are reported as such; they are not evidence that a stranger would read the page this way.**

## First-screen gate (stage 6, self-review)
- Five-second read: "a free ebook library with a search box; it numbers its books and the newest is from last week." Right for the intent. Not tested on a stranger.
- Swap test: with the name covered, "No. 1, Dec 1, 1971, The Declaration of Independence" and "No. 80012, Dec 3, 2026" belong to no captured cohort site. Pass (self).
- Headline, sentence and search visible at 1280×800 (`.hallmark/shots/index-hero-1280x800.png`) and in the first 390 screen (`after-mobile-fold.png`). Pass, measured.
- Leads on: the No. 80012 entry points to the release sheet directly below. Pass (self).
- Not the generated baseline: no shelf photograph, no cream/serif, no carousel, no icon tiles. Pass (self).
- Hallmark hero review in fresh context: **not run** (no subagent).

## Blind reader (not blind: self-review)
Masked renders were made (logo replaced by a grey "[LOGO]" block, the name replaced in text, links removed). **The masking leaks**: several captured covers (Rocambole 4 and 5, Ödlan) print "Project Gutenberg" on their artwork, and the subject's numbers are its own famous ones. A real reader would likely identify it from those covers too.

First pass, answered by the lead from `captures/masked/masked-1440-full.png` and `masked-390-fold.png`, names list shuffled: arXiv, Berkshire Hathaway, Project Gutenberg, SQLite, Hacker News.
1. "A free public-domain ebook library you search or browse, for anyone who wants an old book without paying or signing up; I'd type a title into the box."
2. Project Gutenberg: the eBook numbers, the old covers, "free eBooks", No. 1 in 1971. (Answer known in advance: worthless as a test.)
3. Believes access should be free and unconditional and that its catalogue is the product; leaves out the hero photograph, sign-up, testimonials, feature tiles.
4. Gold headline count, then No. 1 / No. 80012, then the search box. The search box arguably should be second; it is large enough that it is not missed.
5. "No. 1 was 1971; No. 80012 was last week."
6. The packed release sheet could read as an admin table to a casual visitor. No fact on the page doubted.

Second pass, with `intent.md`:
7. Idea in the first screen: the two ends. In the named ordinary place, the footer: "Latest eBook: No. 80012, released Dec 3, 2026." Own choice: the popular shelf captions ("No. 1342", "No. 11").
8. Never list: no sign-up (none in header); no icon tiles (categories are a typeset list); no check-mark list (definition list); no cream, grain or drawn engraving (none; only the captured logo); no mono (all figures in Alegreya Sans). All found.
9. Sanctioned exception: the "WE'RE BAAAACK!!!!" strip. No other irregularity found.
10. What the old site did better: covers above the fold at 1440, so the books are visible within one second; the new page shows only text in the first screen at 1440.

## The four checks
1. **True** (lead, checked against captures): pass. 79,824 (home h1); ten releases, their numbers (home link targets) and date Dec 3, 2026 (release listing and each book page); languages and the author of #80012, António Cândido (each book page, fetched 10 Dec 2026); No. 1 = The Declaration of Independence of the United States of America by Thomas Jefferson, released Dec 1, 1971 (book page /ebooks/1); popular numbers (home link targets); all help, newsletter, audio and feature lines verbatim from home. Items not on the current home page (No. 1 and its date, languages, the #80012 author, the release date) are tier 2 subject facts and are listed for the owner. A correction made during the run: numbers are not a strict chronology (#11 shows Release Date Jun 27, 2008), so the page never says "in order".
2. **Particular**: not testable in this session (no blind reader). Self-reading picks the subject, but that is not a test. **Miss.**
3. **Decided** (self): largest choice is the gold count plus the two ends of the register; a typical page has a cover carousel and category icon tiles, and this one has neither.
4. **Deep** (self): footer latest-entry line and the shelf captions carry the number; the help and link sections stay quiet as specified.

## Task walk (lead, Playwright headless; script `scratchpad/walk/walk.js`)
Task: "I want a free copy of Pride and Prejudice."
- 390 by touch: search field and Go! are 52px tall, first screen. Pride and Prejudice is also the first cover in Most popular, linked to /ebooks/1342. Passed.
- Desktop by keyboard: tab order logo, About (summary), Frequently Downloaded, Main Categories, Reading Lists, Search Options, Donate via PayPal, Donate, Newsletter, search input, Go!, No. 1, No. 80012, All new releases. Every stop has a 2px solid focus outline. About opens with Enter (native details). Typing and submitting builds `https://www.gutenberg.org/ebooks/search/?query=Pride+and+Prejudice`, the same as the current form. Passed.
- Search results and the no-results state live on the site's own search page, which this concept does not change. The no-results line is specified in `intent.md` only. Not walked.
- 320 and 390: no horizontal scroll (scrollWidth equals viewport). Passed.
- Images blocked: logo alt "Project Gutenberg" shows as text; sheet and shelf keep numbers and titles. Passed (`noimg-390.png`).
- Text enlarged: a 640px-wide viewport (200% zoom of 1280) lays out cleanly with no overflow; the search falls below the first screen at that zoom. An artificial 4× body text injection at 1280 made "Categories" overlap the PayPal button in the bar. Recorded, not fixed (not a real zoom case).
- Longest title (Corografia with its full subtitle) wraps cleanly in the sheet at 390. Passed.
- Reduced motion: no animations exist. Passed.
- Console: no errors, no failed requests from file://. All 62 gutenberg.org links answered 200 on 10 Dec 2026. External links (pgdp.net, librivox.org, lists.pglaf.org, blob.core.windows.net, facebook, mastodon.social, bsky.app, ibiblio.org) could not be checked here (proxy); their hrefs are copied from the live page.
- Small targets: inline links in sentences are 16 to 18px tall (WCAG 2.5.8 inline exception applies). Nav and buttons are 44px or more.

## Builder (Hallmark 2.0.0, custom route)
- Floor and gates: `sloplint --render`, final run: **0 FAIL, 0 REFLEX, 0 WARN, 1 WAIVED (49b, the verbatim legal link label wrapping at 375), 1 DISMISSED (42, footer shape named in the stamp), 3 NOTE** (19: the em dash inside the book title "Till death—"; 58: 594 visible words on the page and 232 words in the footer screen). The NOTEs are reported as notes because the stamp carries `copy: verbatim`: the words are the owner's.
- Fixed during the sweep: dash and straight-quote findings in the owner's notice (curly apostrophes), contrast 4.22:1 on the footer number (accent darkened to oklch 46%), pure white tinted, the accented number in the h1 (the whole h1 is now gold, as on the live site), disabled state added, controls 56px down to 52px, section gaps raised to 120px or more.
- Hero review and finish review in fresh context: **not run** (no subagent). The finish word was not obtained. The lead's own detail pass is below and is not a substitute.
- Picks block, as decided: Idea: the open end of the numbered register. Look: paper `#ddeaf0` from the logo ground, ink `#132028`, gold `#9a772b` from the logo initials and the live h1, header blue `#7ebed0` from the live bar, Alegreya Sans only. Hero: count, search, two ends. Signature: the eBook number. Sections: bar, notice, hero, release sheet, popular shelf, categories, project and help, footer. Material: real covers and logo captured; absent: quotes, reader counts, photographs.

## Detail pass (lead)
- Headings in order: A library of 79,824 free eBooks / New releases / Most popular / Main categories / Other ways in / Project Gutenberg / Get help / How to help / Useful links / Monthly newsletter / Audio books / Our social media. They tell the page's story; "Other ways in" is new wording (navigation only, no claim).
- Curly quotes in the owner's notice and newsletter line. Tabular lining figures on every number.
- Favicon, title and description kept from the live page.
- At 1440 the first screen shows no covers (they start at the first sheet row). Accepted; recorded as what the old site did better.

## Sorted findings
1. Broken or invented fact: none found.
2. Blocked task: none.
3. Failed read-back: cannot be established; the blind read did not run. This is the run's largest miss.
4. Craft: bar overlap under artificial 4× text (not fixed); covers absent from the 1440 first screen (accepted).
5. Preference: none acted on.

## Changed copy (before → after)
- "Project Gutenberg is a library of 79,824 free eBooks" → "A library of 79,824 free eBooks" (Hallmark's seven-word limit; the name is in the logo and title).
- Hero sentence added from the check list: "No fees, no registration, completely free."
- New: "No. 1 / Dec 1, 1971 / The Declaration of Independence of the United States of America, by Thomas Jefferson" and "No. 80012 / Dec 3, 2026 / Corografia portugueza e descripçam topografica do famoso reyno de Portugal" (from the site's book pages).
- "New Releases" → "New releases", with "Released Dec 3, 2026." "find more" → "All new releases".
- Release items: "Rocambole 5 by Pierre Ponson du Terrail and Werner Anttila" style → number, title, author on its own line, language. #80012 gains its author, António Cândido.
- "Most Popular" → "Most popular"; "find more" → "All popular books"; captions gain "No. 1342" and so on.
- Category tiles → list under the new head "Main categories"; new block "Other ways in" repeats four existing links (Frequently Downloaded, Reading Lists, Search Options, Offline Catalogs).
- "✓ 100% Free - No fees, no registration, completely free" and the three others → term and definition, without the check marks or the dash. "Volunteer-based - hundreds of volunteers…" → "Hundreds of volunteers…" (capital H).
- PayPal image button → text button "Donate via PayPal" (its alt text), same form.
- "WE'RE BAAAACK!!!!", "We'll", "this month's" → curly apostrophes.
- Section heads to sentence case: Get help, Useful links, Monthly newsletter, Audio books, Our social media, Feeds of new books.
- New footer line: "Latest eBook: No. 80012, released Dec 3, 2026."

## Ledger
Logged to `design-soul/ledger.json` (inside this folder; the shared ledger was not touched) and Hallmark's `after/.hallmark/log.json`.
