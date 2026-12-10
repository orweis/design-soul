# Plan: Berkshire Hathaway home page (unofficial concept)

Builder: Hallmark 2.0.0, custom route (direction from Design Soul stage 4, not re-sketched). Words: the owner's, carried verbatim except where listed below; stamp `copy: verbatim`.

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Is this the real Berkshire page? | Yes: the name, the address, "Official Home Page" | the wordmark construction, the address | centred mast, as today | medium | what is new |
| 2 | What is new, or what must I know now? | The notice of Warren Buffett's passing and Greg Abel's tribute, dated | the owner's link text and its date from the news list | one navy block, full container width | loud (the only loud part) | where everything else is |
| 3 | Where is the document I came for? | The other fifteen links, in the owner's order, each with its "Updated" date where the owner gives one | the owner's links and dates | a ruled register: two columns on wide screens, one on phones | quiet, reading pace | nothing; the task ends here |
| 4 | (The owner's own advertisement) | GEICO: free rate quote, site and number | the captured GEICO gif and the owner's two lines | centred block between rules, as today | quiet | |
| 5 | Can I contact them? | Write to the address above; no direct response | the comment line, verbatim | a paragraph at reading measure | quiet | |
| 6 | Legal | Legal Disclaimer; Copyright © 1977-2026 | owner's text | footer, left-aligned as today | quiet | returns to the name: the copyright closes on "Berkshire Hathaway Inc." in bold, as today |

The ending is the owner's own: the comment line and the copyright span from 1977. It already returns to the idea (a small office, a long record). Nothing is added to it.

## Copy (all owner's words unless marked)

- `<title>`: BERKSHIRE HATHAWAY INC. (unchanged)
- h1 (the wordmark): Berkshire Hathaway Inc., typed in capitals as today
- Mast lines: 3555 Farnam Street / Omaha, NE 68131 / Official Home Page
- Notice block: "December 1, 2026" (added, from the subject's news-release list) over "Announcement of the Passing of Warren Buffett, and a Tribute from Greg Abel"
- Register (owner's order, row by row): Fraudulent Claims Regarding Warren Buffett's Endorsements of Investment Products and Political Candidates · Archived: A Message from Warren Buffett · News Releases from Berkshire Hathaway (including archived releases from Warren Buffett), Updated December 1, 2026 · Annual & Interim Reports, Updated November 7, 2026 · Annual Meeting Information, Updated December 4, 2026 · Link to SEC Filings · Links to Berkshire Operating Companies · Greg Abel's Letters to Berkshire Shareholders, Updated February 28, 2026 · Berkshire Hathaway Energy Investor Presentations · Warren Buffett's Letters to Berkshire Shareholders, Updated February 22, 2025 · Corporate Governance · Berkshire's 50th Anniversary Letters from Warren Buffett & Charlie Munger: Past, Present and Future · Common Stock Information · Charlie Munger's Letters to Wesco Shareholders · Sustainability
- GEICO: FOR A FREE CAR INSURANCE RATE QUOTE THAT COULD SAVE YOU SUBSTANTIAL MONEY / WWW.GEICO.COM OR CALL 1-888-395-6349, 24 HOURS A DAY (verbatim, typed capitals as the owner typed them; not tracked)
- Comment line verbatim. Legal Disclaimer. Copyright © 1977-2026 Berkshire Hathaway Inc.

Welcome, wait, recovery: welcome is "Official Home Page"; there is no wait (static page, no script needed); recovery is the 404 line in the intent card, specified for the owner and not built (home page only).

### Changed lines
1. "News Releases from Berkshire Hathaway.(including archived releases from Warren Buffett)" → "News Releases from Berkshire Hathaway (including archived releases from Warren Buffett)": the stray full stop and missing space.
2. Added "December 1, 2026" above the announcement, taken from the subject's own 2026 news-release list (`captures/subject/news_2026news-text.txt`), owner to confirm.
3. The "GEICO logo" alt text stays; the gif link gets no new words.
4. Detail pass: straight apostrophes in five possessives (Buffett's, Abel's, Berkshire's, Munger's) set as typographic apostrophes.
5. Not copy, but visible: visited links go #b00000 instead of #ff0000 (the live red is 4.0:1 on white and fails AA).

## Wiring

All sixteen link targets kept, made absolute to https://www.berkshirehathaway.com/ so the concept works from disk (the SEC link kept exactly as found, `http://www.sec.gov/cgi-bin/browse-edgar?...`). GEICO links `http://www.geico.com/` kept as found. Google Analytics tag kept as found (it will fail to load here; that is the network). Anchor names (LETTERS, OWNER, STOCKCLASS, LINKS, ANNUAL, INTERIM, WEBLETTER, ACTIVEWEAR, ANNMTG) kept as ids, in case old deep links use them.

## Assets

| Asset | Source | Use |
| --- | --- | --- |
| GEICO logo | captured from https://www.berkshirehathaway.com/geicoimg.gif, unchanged | as today, 75 x 15 |
| Tinos | Google Fonts | the one face, metric-compatible with Times New Roman |
| Generated images | none | none |
| Favicon | absent on the live site | owner ask |

## States and ordinary places

- Links: default purple, visited red (darkened to AA), hover underline thickens, focus a visible navy ring, active the same.
- Notice block: when no notice is current, the block is removed and its link returns as the first row (documented in the stylesheet).
- Long text: the 50th-anniversary and fraud-notice titles are the longest; both must wrap cleanly at 320.
- Missing image: the GEICO gif has alt text; the block keeps its lines.
- Reduced motion: no motion exists.
- Print: the register prints as a list with the rules; the navy block prints as navy text on white with a rule.
- The ordinary place named in advance: the footer (comment line and copyright).

## Motion

None.
