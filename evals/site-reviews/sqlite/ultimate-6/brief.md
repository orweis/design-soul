# Brief: SQLite (sqlite.org home page)

Kind of page: mixture. Story on top (what SQLite is, why trust it, get it); list below (the 26 "Common Links" the regulars come for, plus nav and search).

## Material (ten facts)
1. Project started 2000-05-09; version 1.0 released 2000-08-17 (about.html, chronology.html).
2. 379 releases listed in the chronology, 1.0 (2000-08-17) to 3.55.0 (2026-12-07); 273 of them are 3.x, starting with 3.0.0 on 2004-06-18 (chronology.html, read 2026-12-11).
3. Every SQLite 3 release can read and write files made by 3.0.0 (2004-06-18); the developers promise to keep it so (onefile.html).
4. "The intent of the developers is to support SQLite through the year 2050." (lts.html, about.html)
5. "Our goal is to make the content you store in SQLite today as easily accessible to your grandchildren as it is to you." (lts.html)
6. Library about 155.8 KSLOC; test code 590 times as much, 92053.1 KSLOC, as of 3.42.0 (2023-05-16); 100% branch coverage (testing.html).
7. Public domain; contributors' signed affidavits are kept in a firesafe at Hwaci (copyright.html).
8. In every Android device, iPhone, Mac, Windows 10/11 install, and Firefox, Chrome and Safari; likely over one trillion databases in use (mostdeployed.html).
9. Library generally under 1 MB; 590 KB on a Raspberry Pi 4 with -Os (footprint.html). A database is a single ordinary disk file (onefile.html).
10. US Library of Congress lists SQLite as a recommended storage format for preservation (lts.html, onefile.html).

Native object: the database file, a single file that keeps opening across releases and decades.
Its states: written today (pending, one release old) / read by every later release (the unbroken run 2004 to now) / still readable in 2050 (promised, not yet happened).
The sentence only they say: "Small. Fast. Reliable. Choose any three." Runner-up, and the one the idea uses: "SQLite does not compete with client/server databases. SQLite competes with fopen()." and the grandchildren line (5).

## Keep (amplify or carry; first-screen controls ticked off when built)
- Logo SVG (feather + wordmark): carry, top left, same size or larger.
- Motto "Small. Fast. Reliable. Choose any three." (italic, right of header): amplify (first-screen line).
- Nav bar in #044a64 with Home, About, Documentation, Download, License, Support, Purchase, Search: carry, same order, one row.
- Search control: carry (top right, links to site search).
- Verdana, #044a64 / #0f80cc / visited #734559: carry as the page's face and colours.
- The owner's plain first paragraph ("SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine...") with its five adjective links: carry verbatim.
- "source code is in the public-domain and is free to everyone to use for any purpose": carry verbatim.
- Latest Release: Version 3.55.0 (2026-12-07), Download, Prior Releases: amplify (it is the one action).
- Common Links, 26 links in the old grouping: carry as one compressed block in a right column (its old place), every link kept.
- Sponsors: Bloomberg, Bentley, NDS, Expensify, real files; SQLite Consortium link: carry.
- Density and plainness (a page of text and links, no hero art): carry the plainness; it is the voice.

## True (fact — source)
- 2000-05-09 project start — about.html
- 1.0 on 2000-08-17; 3.0.0 on 2004-06-18; 3.55.0 on 2026-12-07; 379 releases, 273 of them 3.x — chronology.html (read 2026-12-11; changing)
- support through 2050; grandchildren line; "Every machine-code branch instruction is tested in both directions." — lts.html
- 590x test code, 155.8 / 92053.1 KSLOC, as of 3.42.0, 2023-05-16; 100% branch coverage; four independent harnesses — testing.html
- public domain, affidavits in a firesafe; Warranty of Title for sale — copyright.html
- deployed in every Android, iPhone, Mac, Windows 10/11, major browser — mostdeployed.html
- max DB 281 TB; library < 900 KiB all features — about.html; 590 KB on Pi 4 -Os — footprint.html
- "competes with fopen()" — whentouse.html; "Think of SQLite not as a replacement for Oracle but as a replacement for fopen()" — about.html
- Library of Congress recommended format — lts.html
- File header "SQLite format 3\000" — fileformat.html (used only as a small detail, not as the idea; see Idea)

## Art (the brand's own pictures, and where each appears)
The brand has no illustration world: a logo (blue page with a quill) and a plain, dense text page. Its "art" is the feather mark and the blue page shape.
Opening: logo in the header; the ruler drawn in brand blue.   Peak: the ruler at full width, every one of 379 releases as a tick, drawn in code from the chronology.   Ending: the ruler again with the visitor's file on it; logo in footer.
No generated pictures (the brand has no illustrated world to extend).

## Three lines
The one action (and how many exits the old first screen had): Download 3.55.0. The old first screen had about 52 exits (8 nav incl. search, logo, 7 inline links, 2 licence links, 3 release links, 26 common links, 5 sponsor/consortium links). Secondary, as text links: Documentation, search.
The alternative / villain: a file format of your own written with fopen() (their own framing: "SQLite competes with fopen()"), or a database server to install and look after. Villain: the home-made file format that nothing can open in ten years.
The problem — external: the app needs to keep data on disk.      internal (as copy): "The file you save today should still open when your grandchildren look for it." (built from their own line 5)      philosophical: data should not die with the program that wrote it.

## Idea
Three candidates (truth → what the page does):
A. (layout / one drawing) Developers plan to support SQLite until 2050 → the page is one 50-year ruler, 2000 to 2050, with every release drawn on it and your file placed at today.
B. (behaviour) Their motto says choose any three → the page ticks all three boxes, one per screen, each tick earning its proof.
C. (behaviour) SQLite competes with fopen() → each section replaces a hand-rolled file chore with one sqlite3 call.
(Rejected outright: "the page reads as the 16-byte file header" and "one square beside 590" are this skill's own worked examples for this very subject; the skill says not to take them. The 590x figure is used inside A as one objection, drawn to scale, not as the idea.)
Tests: A passes phone ("a ruler of fifty years with every release on it and your file on today's date"), swap (PostgreSQL has no 2050 promise or file-on-disk story), ten questions 9/10 (table=rows hang at dates; button=today's tick; quotation=a dated mark; number=a span on the ruler; empty state=the dashed future; picture=the ruler; section break=a year mark; footer=2050; phone=vertical ruler; last screen=your file at today). B passes phone and swap; ten questions 6/10 (fails on table, link list, picture, section break); risk of gimmick. C passes swap; ten questions 6/10; middle becomes code-before/after (worn).
Chosen, and why by the middle frame: A. Its dullest middle (the 26 Common Links) keeps its old right-column place beside a ruler segment; B's middle frame forced the doc links under "Small/Fast/Reliable" headings that do not fit them. See sketches.
Rules — shape: a horizontal time ruler, 2000 to 2050, drawn to scale; every section hangs from a dated tick.
  behaviour: things sit at their date; what has happened is solid, what is promised is dashed.
  limit: Verdana only plus monospace for version numbers and commands; no cards, no icons, no dark cut, no generated pictures, no shadows.
  signal: bright logo blue #0f80cc means "today" (3.55.0 and your file) and nothing else; the brand navy #044a64 is the ruler and the nav.
  voice: the owners' own plain, slightly old-fashioned sentences, set as they wrote them. "We plan as if we will be supporting SQLite until 2050."

## Signature object
What it is: the fifty-year ruler: 2000-05-09 at the left edge, 2050 at the right, 379 release ticks to scale, a solid line where the 3.x file format has been readable (2004-06-18 to today), dashed onwards.
Opening state (first screen): the ruler with today's tick lit (3.55.0, 2026-12-07) and the 24 years to 2050 dashed and empty; Download beside the lit tick.
Decisive state (peak): full-bleed, tall: all 379 ticks drawn, the 273 3.x releases bracketed under one unbroken line labelled "every one of these reads a file made by 3.0.0"; the only place the ruler fills the width and runs off the grid.
Answered state (ending), and where the action sits: the first screen's ruler again at the same size, now with a file marker at today whose line runs, dashed, to 2050 with the grandchildren line; Download 3.55.0 sits on today's tick.
Sameness check: not text-left/dark-panel; not painted sky; not a serif italic headline; not centred-headline-two-buttons. Whole-page: not set in monospace (Verdana throughout); no left-edge dot line (the line is horizontal and is data, to scale); no dark cut (one ground, white, as the old page); no 01/02/03, no stat band, no logo slider. Kept habit: "one number at size" is avoided; the peak is a drawing of 379 real ticks. The horizontal timeline is the subject's: SQLite is the only database that publishes a 2050 horizon and a 26-year unbroken file format.

## Plan
Six sentences:
1. Once: your program needs to keep its data on disk.
2. Every day: you either invent a file format and write it with fopen(), or install a database server and look after it; and every format you invent is one you must read forever. ("A file format of your own is a promise you have to keep forever.")
3. Until: SQLite, a library that reads and writes one ordinary disk file as a full SQL database (first screen, owner's paragraph).
4. Because of that: it already sits in every phone and browser (fit); it is tested harder than almost anything (trust); it costs nothing and carries no licence (price).
5. Until finally: 273 releases since 2004-06-18, every one reading a file made by the first; the line runs on to 2050 (peak).
6. Ever since: your file sits on today's tick, its line dashed to 2050, with Download beside it (ending).
Old sections: header/motto/nav -> carry; intro paragraph -> sentence 3; source/public domain line -> sentence 4 (price); Latest Release -> first screen and ending; Sponsors -> sentence 4 (who keeps it going), compressed with real logos; Common Links -> right column of first screen (its old place), compressed.

Objections and published counters:
| Objection | Counter (published) | Rung |
| Fit: "a library, not a real database?" | "SQLite does not compete with client/server databases. SQLite competes with fopen()." + in every Android, iPhone, Mac, Windows 10/11, major browser (whentouse, mostdeployed) | 6, 3 |
| Effort: "how much setup?" | single ordinary disk file; the real CLI line `sqlite3 notes.db` (onefile, cli) | 5 |
| Trust: "is something free reliable?" | 590x as much test code as library (3.42.0, 2023-05-16), 100% branch coverage, "every machine-code branch instruction is tested in both directions" (testing, lts) | 1 (own report, with context) |
| Price: "what's the catch?" | public domain, affidavits in a firesafe; Warranty of Title for those who need paper; sponsors and Consortium (copyright, consortium) | 6, 3 |
| Timing/longevity: "will my file still open?" | every 3.x release reads 3.0.0 files (2004-06-18); support planned to 2050; Library of Congress recommended format (onefile, lts) | 3, 6 |

Beat table (motif = the 2000-2050 ruler):
| # | Section | Sentence | Objection | Ruler state | Figure | Ground/density | Height | Hand-over |
| 0 | header: logo, motto, nav, search | - | - | - | logo | white / dense | 0.15 | nav bar rule |
| 1 | first screen: motto as H1, owner's paragraph, ruler with today lit, Download; right column Common Links | 3 | (what is it) | opening: 2000 to today solid, today lit #0f80cc, to 2050 dashed and empty | the ruler | white / open left, dense right | 1 | ruler line runs off right edge into s2 |
| 2 | "A file format of your own is a promise you have to keep forever." fopen() vs sqlite3_open() + where it already is | 2 + 4 | fit, effort | the present: a short segment at "today", with the devices hanging from today's tick | the internal line, large | white / open | 0.9 | today tick drops into s3 |
| 3 | tested: 590x drawn to scale as two bars along the ruler direction | 4 | trust | zoomed to 2023-05-16: one 3.42.0 tick, from which the library bar (2px) and test bar (full width) hang | test bar | white / dense | 0.8 | bar's end crosses into s4 |
| 4 | public domain + sponsors | 4 | price | the past bracketed: 2000 to today, "all of it: public domain" | bracket + the four real sponsor marks | white / open | 0.7 | bracket end becomes peak's left edge |
| 5 | PEAK (turn = time/scale): every release, 1.0 to 3.55.0, to scale, full-bleed; 3.x run bracketed by one unbroken line; LoC 2018-05-31 marked; dashed to 2050; "We plan as if..." | 5 | longevity | decisive: all 379 ticks, the unbroken 3.x file line | the full ruler, edge to edge | pale logo-blue tint (the one ground change) / full | 1.1 | the dashed line continues into s6 |
| 6 | ENDING: grandchildren line as H1, ruler with your.db at today dashed to 2050, Download 3.55.0; right column: get help (Support, Forum, Purchase, Documentation) | 6 | - | answered: the visitor's file on today's tick, line carried to 2050 | the ruler | white / open left, dense right | 1 | footer |
| 7 | footer: nav again, News, Bugs, unofficial line | - | - | 2050 as last tick label | - | white / dense | 0.3 | - |
Turn and peak are one screen (short page, ~6 screens): kind = time + scale, "fullest screen after open ones". No silent beat (optional).

First and last frames, as a pair:
FIRST: [Small. Fast. Reliable. / Choose any three.] [owner's paragraph] [ruler 2000 ---- 3.55.0 (lit) - - - 2050] [Download 3.55.0 | Prior releases]   | right: Common Links (26)
LAST:  [The content you store in SQLite today, as easily accessible to your grandchildren as it is to you.] [ruler 2000 ---- your.db at 3.55.0 (lit) ===dashed blue=== 2050] [Download 3.55.0 | Prior releases] | right: Get help (Support, Forum, Purchase, Docs)

Reference blocks — carried / compressed / moved:
Common Links: compressed, kept in the right column of the first screen (old place). Sponsors: carried in s4 as real files in the page's grid. Bindings list: inside Common Links. Feature list (about.html executive summary): not carried; linked via "Features". News/Bugs/Commit history: in Common Links and footer.

## Pre-build check (eight lines)
1. Idea: SQLite plans for fifty years, so the page is a fifty-year ruler with every release on it and your file placed at today.
2. Object: the 2000-2050 ruler; opening = today lit, future empty; decisive = all 379 releases with the unbroken 3.x file line; answered = your file at today, carried to 2050.
3. Action: Download 3.55.0, sitting on today's tick in the ending, at the same place as on the first screen.
4. Internal line: "A file format of your own is a promise you have to keep forever."
5. Middle: s2 fit/effort = the present tick with devices and the two calls; s3 trust = the 3.42.0 tick with library and test bars to scale; s4 price = the past bracketed as public domain, sponsors beneath.
6. First/last pair: written above; same grid, same size, H1 changes from motto to grandchildren line, the ruler gains your.db.
7. Brand art: logo top-left at the opening, logo's quill-page colours light the peak's tint and today's tick, logo again in the footer under the ending; no other art exists.
8. Unlike a rival's page from this skill: a PostgreSQL page would be about a server and its community; it has no 2050 horizon and no single-file format readable since 2004, so it would get no ruler.

## Revision (after the critic, word "composed")
Plan changes, made here first:
- Opening state is now the tall barcode (all 379 releases at full height, today lit, dashed to a large 2050). The ending stays the small ruler plus the visitor's line, so first and last now differ by more than a hairline: the project's promise, then yours.
- Peak cut down to the file line: short ticks (pre-3.0 greyed), the unbroken 3.0.0 line with its caption (protected), the Library of Congress mark, a huge 2050, the long-term-support quote. Still the only full-bleed, tinted screen.
- s2: the "today" strip kept, with the real count ("35 releases since January 2024") and month-named ends. The 3.42.0 strip and the 2000-to-today public-domain strip are cut.
- s3 and s4 merged into one proof screen: left, tests (headline "Every branch instruction tested in both directions. 100% branch coverage.", one square for the library beside 590 for the tests, the rest in one line); right, the public-domain sentence and grant, affidavits, Warranty of Title, sponsors.
- Duplicate Search in the nav removed (the header form replaces it). The Download button hangs left. Sub-link separators removed.

## Status
final
