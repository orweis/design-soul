# Score: Hacker News front page

Kind of page: list (with restraint: a board of plain links whose visitors chose it for what it is)
Copy: fixed as the owner and submitters wrote it. Titles, domains, users, counts and footer links are carried verbatim from the capture. The only new sentences are the dated line at the end and the heading of the one exception.

## 1. Look

Captures: `design-soul-3/before-*` (look.js on https://news.ycombinator.com, 10 Dec 2026, about 10:40 UTC). Row data re-read from the live HTML at 10:44 UTC; it matched the capture row for row.

Readings of the current page: one mass, centre of mass x 0.27, one type family, three sizes (9, 11, 13), largest quiet rectangle 0.44 (the right half of the beige sheet), one box (the sheet), no ground changes, 1.3 screens. Squint: an orange bar and a grey comb of thirty rows hanging on the left. Phone: same rows, larger, no sideways scroll.

### Material (ten facts, no adjectives)

1. The front page is thirty numbered rows. "More" opens rows 31 to 60.
2. Each row is: rank, an up-arrow, title, (domain); then points, "by" user, age, and a comment count, or "discuss" when there are none.
3. "The basic algorithm divides points by a power of the time since a story was submitted." Other factors: flags, anti-abuse software, demotion of overheated discussions, account or site weighting, moderator action. (FAQ)
4. "You can't derive rank from votes and time alone." (FAQ) On the captured page, row 28 has 988 points and row 1 has 46.
5. There are no down arrows on stories. (FAQ)
6. A visited link turns grey. A green username is a new account. (FAQ)
7. Titles may not be made to stand out: no uppercase, no exclamation points. Site names are removed from titles because the domain is shown after the link. (Guidelines)
8. Ask HN and Show HN rows are text posts or launches; Ask HN rows have no domain. (FAQ, capture rows 22, 24, 27)
9. YC job ads appear on the front page without arrow, points or comments; "they begin partway down and fall steadily", one at a time. (FAQ; none on the captured page)
10. Threads close to new comments after two weeks. Y Combinator owns and funds HN. (FAQ)

Native object: the row.
Its states: minutes old with a handful of points; hours old with hundreds; a day old and sinking; "discuss" (no comments yet); visited (grey); [flagged], [dead]; the job row with no score.
The sentence only they say: "The basic algorithm divides points by a power of the time since a story was submitted."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The orange #ff6600 bar with the white-bordered Y, "Hacker News" in bold, lower-case nav with pipes, login at right | carry, same place, same order, slightly more height for touch |
| The beige #f6f6ef sheet, 85% wide, centred in white | carry (capped at 1224 px so it stops growing on wide screens) |
| Thirty rows on the first screen and a half; no pictures, no thumbnails, no cards | carry; density kept within about 25% of the original row pitch |
| Verdana, one family | carry (stack falls back to DejaVu Sans, Verdana's near relative, where Verdana is missing) |
| The rank numbers hanging in a left gutter, the small grey up-arrow | carry |
| The grey second line with the numbers | amplify: the two forces of rank (points and age) are set in aligned columns |
| Visited titles turn grey | carry |
| "discuss" in place of a count | carry |
| "More" at the bottom, the thin orange rule above the footer, centred footer links, the search box | carry; "More" amplified into row 31 |
| Plain, unbothered tone | carry; the one new note quotes the FAQ rather than explaining in my words |
| The pipe separators in the second line | retire, replaced by fixed column positions (the alignment does the separating and lets the eye run down the numbers) |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| All 30 rows: rank, title, URL, domain, points, user, age, comment count, item id | live front page HTML, same as look.js capture | 10 Dec 2026 10:44 UTC |
| "You can't derive rank from votes and time alone." | https://news.ycombinator.com/newsfaq.html | 10 Dec 2026 |
| "The basic algorithm divides points by a power of the time since a story was submitted." | FAQ, same page | 10 Dec 2026 |
| "Other factors affecting rank include user flags, anti-abuse software, software which demotes overheated discussions, account or site weighting, and moderator action." | FAQ | 10 Dec 2026 |
| Footer links: Guidelines, FAQ, Lists, API, Security, Legal, Apply to YC, Contact; Search | capture | 10 Dec 2026 |
| Nav: new, past, comments, ask, show, jobs, submit, login | capture | 10 Dec 2026 |
| Y logo | https://news.ycombinator.com/y18.svg, used as the file | 10 Dec 2026 |

Not on the page and not claimed: why row 28 in particular sits at 28. The FAQ lists factors; the page does not say which applied.

## 2. The idea

The one fact true here and of no rival: rank is points weighed against age, and the page shows both numbers on every row and nothing else (no thumbnails, no styling of titles). Rivals either hide the numbers, decorate titles, or add pictures.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The front page is a ranked ledger → rank, points, age, comments as ruled columns; titles last | layout | "It's a spreadsheet of stories: four number columns, then the title." | yes, any link aggregator could be a table; and it demotes the title, which HN's readers come for | 6 (table, number, empty state, button, footer, phone weak, last screen weak) |
| B. Rank is points against age → every row sets its points and its age in the same columns, so the order explains itself | material + behaviour | "Same list, but under each title the points and the hours line up straight down the page, so you can see why things are where they are." | Reddit shows points but not as a ledger and buries age; Lobsters similar but no exception from the FAQ. Fits only weakly | 9 (table: the row; button: the arrow and More stay text; quotation: the FAQ sentence at the one exception; number: aligned tabular figures; empty state: "discuss" sits in the comments column; picture: none, the numbers are the picture; section break: a wider gap every ten ranks; footer: orange rule answered; phone: columns hold, user wraps; last screen: row 31) |
| C. Titles may not stand out → every title set alike; only the reader's own visits mark them | behaviour | "Nothing is bold, the only thing that changes is what you've read." | fits Lobsters and many minimal boards | 4 |

Two-frame sketches made for: A and B (`sketches/a-open.png`, `a-middle.png`, `b-open.png`, `b-middle.png`; middle frame is rows 14 to 27, including "discuss", an Ask HN without a domain, and a day-old row).
Chosen: B. In the middle frame A turns the titles into the last column of a spreadsheet and pushes their left edge 300 px from the rank, so the page stops being read as titles. B keeps the title where the regular visitor's eye already goes, and its middle frame still works: the black points figures form one straight column, so 555, 343, 609 and 374 can be found without reading, and the ages sit in a second column beside them. "discuss" sits in the comment column like any count.

## 3. The rules

- Shape: the row. Rank gutter, arrow, title on one line; under it a ledger line on fixed tab stops. No boxes, no rules between rows.
- Behaviour: every row states its two forces, points and age, in the same columns, so they run straight down the page.
- Limit: one family (Verdana stack), three sizes (15 title, 12 ledger line, 14 bar); ink, one grey, beige, white and orange. No pictures, icons other than the up-arrow, cards, shadows, bold titles, or motion.
- Signal: orange #ff6600 means "the house speaking": the top bar, the rule above the footer, and the rule beside the FAQ note. Nothing a submitter wrote is ever orange.
- Voice: the FAQ's plain voice, quoted rather than paraphrased. In it: "You can't derive rank from votes and time alone."
- The one place the rules break: beside row 28, the only large type on the page ("988 points, ranked 28.") and the only orange inside the list, with the FAQ sentence under it.

CSS: `--tab-points`, `--tab-age`, `--tab-comments` set the ledger stops; `--gap-unit` 2px / `--gap-row` 8px / `--gap-ten` 22px / `--gap-end` 64px (96px on desktop, to give the note room) are the tiers; `--color-house` is the signal. Classes: `.row`, `.ledger`, `.force`, `.house`.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | rows 1 to about 18, the bar above, the right half of the sheet empty; the points column already visible as a line of figures |
| Section headings | none; the rank numbers are the only headings, and every tenth rank is followed by a wider gap |
| Break between sections | a 22 px gap after ranks 10 and 20 (2.75 times a row gap); no label, no rule |
| List or table row | rank, arrow, title, domain; ledger line on tab stops: points, age, comments, by user |
| Buttons and links | text links as on HN; the arrow is a link with a 24 px target; focus is a black outline; hover underlines; visited titles grey |
| Numbers and data | tabular figures, right-aligned points so the units line up; age in its own column; comment counts in a third |
| Pictures | none: the column of numbers is the only picture. The Y logo is the real file |
| Quotations and proof | one quotation, from the FAQ, at the exception |
| Footer | the orange rule (the house again), centred links and search as found, then the unofficial line |
| Phone layout | ledger columns narrow but hold for points, age and comments; "by user" drops to its own line; the note sits in the list after row 28 |
| Last screen | row 31: the rank gutter reads "31." and its title is "More"; then the date line; then the orange rule |

## 4. The score

(A list page: the row, the groups, the opening, the one exception, the ends.)

### The story

Not used: a list has no story. Kept for the record in one line each, as the visitor's day: Once you open the page to see what moved. Every day thirty rows. Until now you could not see at a glance why a row sits where it does. Because of that the two forces line up. Until finally one row's numbers do not explain it, and the house says why in its own words. Ever since, row 31.

Source sections cut or merged, and why: none cut. Pipes in the second line retired (see Keep). The "More" link merged into the list as row 31 so the end of the page is a row.

### The row

```
 3.  ▲  The internet needs new locks. Don't let NSA pick them  soghoian.net
         1099 points   16 hours ago    425 comments    by charlieok
```

- Largest: the title, 15 px ink. Smallest: the domain and the ledger line, 12 px grey #6b6b6b.
- Eye lands on the title, then drops to the points figure, which is ink (the only ink on the second line), then runs down the points column.
- Inside the row: 2 px between title and ledger. Between rows: 8 px (4 times). After every tenth rank: 22 px (2.75 times the row gap). List to footer: 96 px on desktop, 64 on the phone. Row pitch about 42 px against Hacker News' 34 (25% looser).
- Tab stops (desktop): points right-aligned in 11ch, age from 13ch to 28ch, comments from 28ch to 42ch, user after.

### The groups

Three groups of ten by rank, gathered by space only (22 px after 10 and 20). Nothing else groups: no rules, no tint. One way of grouping across the page.

### The opening

The bar, then row 1 at 14 px below it. No headline, no promise. The first screen shows rows 1 to about 18.

### The one exception (the peak)

Beside row 28, in the empty right half of the sheet: "988 points, ranked 28." set at 40 px (the only large type), an orange 2 px rule at its left (the only orange inside the list), then two FAQ sentences quoted verbatim at 13 px, and a source line linking the FAQ ("which lists the other factors") with "Numbers as read at 10:44 UTC". Row 28 is the row whose numbers most plainly disagree with its rank: it has the second-highest points on the page and sits near the bottom. It is placed where the data put it, 90% down the list. On the phone it sits after row 28 as a block in the column.

### The ends

Top: the orange bar, then "1." Bottom: "31. More" in the row shape, the date line, then the thin orange rule, the footer links and search. The page opens on the house's bar and closes on the house's rule; it opens on rank 1 and closes on rank 31.

### Space

Grid: three vertical lines: the rank gutter's right edge (40 px), the title's left edge (62 px), and the exception's left edge (846 px into the sheet at 1440: gutter + 760 px title measure + 24).
Distance tiers: 2 / 8 / 22 / 96 px.
Type stance: one size, with weight replaced by ink against grey; the single break is the 40 px figure at the peak.
First screen: figure is the comb of titles hung on the left; emptiness is the right 40% of the sheet, full height; order of seeing: orange bar, the title column, the points column.

### Pictures

None. Medium and line: not applicable. Never in them: n/a.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | one comb of rows hung left; the bar a dark band on top; right 40% empty | row 28's note invisible: it had collapsed to one word per line and ran through the footer; page 3.1 screens (rows 50 px apart); usernames missing (parse bug) | fixed the parser; tightened tiers 3/11/26 to 2/8/22 and line height 1.35 to 1.2; gave the note a fixed 340 px width; cut the quote to two sentences; measure 800 to 760 |
| 2 | same: one comb, emptiness right, bar first | 2 frames. Frame 1 is the comb; frame 2 carries the 40 px "988 points, ranked 28." beside the last rows, then "31. More", the orange rule and the footer. The peak is findable without reading. First frame opens on the orange bar, last on the orange rule. Density range 0.05: one texture, as a list should be, with the note as the one event | lint fixes (spacing tokens, z-index on the note, 12 px footer line, 32 px input, :active), 44 px-ish hit areas on the phone for arrows and ledger links |
| 3 (final) | unchanged | unchanged; 1.9 screens against 1.3 before; phone 0 px overflow; the note sits in the column after row 28 on the phone | none |
| 4 (revision 1) | the first screen now has two masses: the comb of rows and the large note at top right; quiet area smaller (largest quiet rectangle 0.36 to 0.11) because the right column now holds the house's notes | frame 1 now carries the peak; small orange ticks run down the right column in both frames (rows 11, 19, 21, 28); page 1.9 to 1.5 screens; about 24 rows above the fold (was 19); the difference from the draft is visible in the strip | the three changes above |

Self-check (not fresh eyes; questions 2, 3, 6, 7 of critique.md, read cold from the strip and squint):
- Reach: the aligned points column is visible in every row of both frames; nothing in either frame could be lifted onto another site except the footer links, which are Hacker News' own.
- Figure: frame 1, the comb of titles; frame 2, the 40 px note. Frame 1 has no single dominant beyond the list itself, which is right for a list.
- Tempo: two frames; the only event is the note in frame 2. The groups of ten are hard to see at strip size; the gap may be too timid.
- Ending: orange bar and "1." at the top, "31. More" and the orange rule at the bottom. It answers, quietly.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | restrained | 1. Move the ranking note to the first screen (rows 1 and 3) and carry marks down the right column; 2. bring back density (about 25 rows above the fold, no title cap); 3. fix the phone and the tail (one-line nav, author on the ledger line, unnumbered More, note on the phone) | the note's voice: plain claim in large type, sourced quote, dated numbers | all three made (see Revision 1); "rows that disagree most" replaced by "the five highest scores", since the former needs an invented measure |

## Revision 1 (after fresh eyes, round 1: "restrained")

Score changes, made here before the page:
- The one exception moves to the first screen. Beside rows 1 to 3, in the right column that was empty: "46 points, ranked 1. 1099 points, ranked 3." (large type, the only large type), the two FAQ sentences, the source and the time. This is the peak; for a list the exception is the peak, and it now sits where every visitor sees it.
- The right column becomes the idea's column for the whole list: beside the page's five highest scores (rows 3, 28, 21, 19, 11) the page sets their points and rank. Row 3 is in the lead note. The other four get a small mark: an orange 2 px tick (the house speaking) and "988 points, ranked 28." at ledger size. The rule is stated once in the lead note. It is derived from the row data, all on the True list; it claims no reason.
- Density: the title cap is removed (titles run to the right column); title 14 px, ledger 11 px, line height 1.15; tiers 1 / 4 / 14 px. Target about 24 rows above the fold (was 19; Hacker News shows 25).
- The ends: "More" loses its number and sits in the title column; the first and last frames still pair on the orange bar and orange rule.
- Phone: the nav stays on one line and scrolls sideways inside the bar; "by user" joins the ledger line (flowing, not on tab stops, since the columns cannot hold at 390); the lead note becomes one short line under the bar; the small marks are not shown on the phone (each row's points are already on its own line).

Declined: nothing. Partly declined: the critic's "small mark beside each row whose rank and points disagree most". "Disagree most" would need a measure I would have to invent; I used "the five highest scores on the page", which is a plain fact anyone can check.

## 8. Finish

- True: every row value is from the 10:44 UTC read and the page says so twice (under row 31 and in the note). The two quoted sentences are verbatim from the FAQ. The note does not say why row 28 sits at 28. Logo is the site's own y18.svg file. No pictures.
- Kept: bar, Y, nav order, login, beige sheet in white, Verdana, rank gutter, arrow, grey second line, visited grey, "discuss", "More", orange footer rule, footer links in order, search. Pipes in the second line retired, replaced by tab stops.
- Readable: grey #6b6b6b on #f6f6ef is 4.91:1 (Hacker News' #828282 is 3.54:1). Orange is never text on beige. Focus: 2 px black outline, checked by tabbing. One h1 (visually hidden). Phone: no overflow; nav on one line (scrolls sideways if needed); arrows and ledger links have enlarged hit areas, ledger links still below 44 px tall; "by user" stays on the ledger line on short rows and wraps on long ones. No motion.
- Whole: renders from `after3/` (style.css, tokens.css, base.css, assets/y18.svg). No web font: Verdana where installed, DejaVu Sans here. Hallmark sloplint after revision: 0 FAIL, 0 WARN, 44 WAIVED, 3 DISMISSED, 5 NOTE.
