# Score: SQLite home page (sqlite.org)

Opens with: a working tool (the real navigation, search, the download line and the index of common links)
Body: list (a documentation index), with the owner's two-paragraph statement on top
Scope: restraint job
Copy: fixed as the owner wrote it. Reordered and set; no sentence rewritten. The only new words are the footer line the brief requires and a "Menu" label for the phone.

## 1. Look

`design-soul-4/before-*` captured from https://sqlite.org on 2026-12-10. One screen, Verdana (falls back to a Liberation/DejaVu sans here), a teal nav band, the intro running 87 characters a line across 1110px, a boxed "Common Links" sidebar on the right holding 29 links in a two-level bulleted list, a "Latest Release" line with two grey system buttons, and four sponsor marks centred in a 2x2 block that leaves the lower left of the screen empty. Sponsor order is shuffled by a script on every load.

### Material (ten facts, no adjectives)

1. SQLite is a C-language library; it has no separate server process and reads and writes ordinary disk files (about.html).
2. A complete database (tables, indices, triggers, views) is one file on disk; the file is bit-for-bit identical on 32/64-bit and big/little-endian machines (about.html, lts.html).
3. The file format has been read by every release since 3.0.0 (2004-06-18) (fileformat2.html).
4. The latest release is 3.55.0, dated 2026-12-07 (home page).
5. The developers plan to support SQLite through the year 2050 (lts.html).
6. The library is about 155.8 KSLOC of C; the project has 590 times as much test code, 92053.1 KSLOC (testing.html, as of 3.42.0).
7. 100% branch test coverage; four independent test harnesses (testing.html).
8. The code is in the public domain; contributors sign affidavits, kept in a firesafe at Hwaci (copyright.html).
9. It is found in every Android device, every iPhone, every Mac, every Windows 10/11 installation, every Firefox, Chrome and Safari (mostdeployed.html).
10. The home page is a hand-made index: 29 links in a two-level list, a version line, and four sponsors shuffled at random on each load (home page source).

Native object: for this page, the index of the documentation. For the subject, the single database file.
Its states: the link unvisited (teal), visited (plum #734559), hovered (wheat background); the release newest and prior.
The sentence only they say: "Small. Fast. Reliable. Choose any three."

### Keep

Old first screen, every link and control, to tick off in the build: logo (home), motto, Home, About, Documentation, Download, License, Support, Purchase, Search; intro links small, fast, self-contained, high-reliability, full-featured, most used, More Information..., source code, public-domain; Version 3.55.0, Download button, Prior Releases button; SQLite Consortium; four sponsor marks; 29 Common Links.

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The feather logo, top left, at about 200px wide | carry, real SVG from the site, same place, same size |
| "Small. Fast. Reliable. / Choose any three." in italic at top right | carry, same place, same italic, a little larger |
| The teal nav band (#044a64) with white links and Search at the right | carry; Search becomes a working field in the same corner, posting to the site's own search |
| One screen; the whole home page fits on a laptop without scrolling | carry: the desktop page stays one screen plus the sponsors |
| The Common Links index, 29 links, nested | amplify: the box is removed and the index gets the width it needs, grouped by space using the owner's own nesting (SQL Syntax heads its functions, C/C++ Interface Spec heads its two, Other bindings heads four) |
| Common Links sits on the right | carry the side (it stays the right-hand mass) |
| The intro statement, the owner's words, with its run of inline links | carry, set at a readable measure (about 70 characters) |
| "Latest Release: Version 3.55.0 (2026-12-07). Download / Prior Releases" | amplify: the one exception, set larger than anything else on the page |
| Sponsors and Consortium line, four real marks, shuffled each load | carry, real files, one even row, still shuffled on load |
| Verdana, underlined teal links, plum visited links, wheat hover (site CSS) | carry all four; wheat hover is theirs and odd, kept |
| Grey system buttons | retire, replaced by the same words as plain teal links with the band's colour as a fill on Download only |
| The box around Common Links | retire, replaced by distance and its own heading |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Motto "Small. Fast. Reliable. Choose any three." | home page | 2026-12-10 |
| Intro paragraph and public-domain sentence, verbatim | home page | 2026-12-10 |
| Version 3.55.0 (2026-12-07), links to releaselog/3_55_0.html | home page | 2026-12-10 |
| Sponsors: Bloomberg, Bentley, NDS, Expensify, with their hrefs and logo files | home page source | 2026-12-10 |
| "SQLite is made possible in part by sponsors and SQLite Consortium members, including:" | home page | 2026-12-10 |
| All 29 Common Links and their targets | home page source | 2026-12-10 |
| Nav links and their targets; search posts to /search | home page / site nav | 2026-12-10 |
| Colours #044a64, #734559, #0482c4, wheat hover; font Verdana | sqlite.css | 2026-12-10 |
| Facts 1-9 of the Material list | about, lts, testing, copyright, mostdeployed, fileformat2 | 2026-12-10 (used in the score only; none goes on the page) |

## 2. The idea

The one fact true here and of no rival: the home page itself is small, fast and plain, and its visitors come to it as a switchboard to the docs and the download. The library's motto describes the page as well as the code.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Small, fast, reliable → the page stays one plain screen; only the newest release is large. | layout | "It's still the one-screen index, easier to scan, and the new version is the big thing." | No: Postgres and MySQL homes are marketing pages; this one is only true of a page that already is one screen | 8 (table: n/a no table; button: the band's colour, plain words; quotation: none, carried as owner's sentence; number: version is the exception; empty state: n/a; picture: logo + marks only; break: space; footer: one line; phone: one-row header and index; last screen: sponsors row answering the logo) |
| B. A database is one file → the page is laid out as that file: numbered pages, page 1 the header. | material | "The home page is drawn as an SQLite file, page by page." | No, but it needs explaining | 5 (links become cells in boxes; the index read worse; button, footer, quotation forced) |
| C. Built to last to 2050 → every item on the page carries its date, and the newest is marked. | behaviour | "Everything has its date; the newest thing glows." | Half: any changelog page | 4 (the docs links have no dates on the home page; would need invented ones) |

This skill's habits the chosen idea uses: none of file/log, left line with dots, dark cut, struck list. "No pictures at all" is half-true: the page carries only the subject's own logo and its sponsors' real marks, because the old page did and a regular visitor would notice any made picture as the site having changed hands. "One giant word at the peak": the version number is the exception, set at about 56px, not enormous; the subject has such a word, because the newest release is the thing most visitors came for.

Two-frame sketches made for: A and B (`sketches/A-small-page.*`, `sketches/B-one-file.*`).
Chosen, and what it did with the middle frame: A. In B's middle frame the index became 24 equal boxed cells, which read worse than the old bulleted list and needed a sentence to explain why they were boxes. In A's middle frame the index is grouped by the owner's own nesting and reads faster than the old box. A is also the honest scope: the page is already right, the work is repair.

## 3. The rules

- Shape: the teal band (#044a64) and plain columns of text hung on three vertical lines; no boxes anywhere below the band.
- Behaviour: links are underlined teal, turn plum when visited and take a wheat ground on hover, as the site's own CSS does; groups gather by distance, headed by the owner's own parent link.
- Limit: one family (Verdana stack); no cards, icons, shadows, gradients, animation, made pictures or dark grounds; two sizes for text plus the one exception.
- Signal: teal #044a64 means "you can go here"; the only filled teal shape below the band is the Download control. Plum means "you have been here". Wheat means "under the pointer".
- Voice: the owner's, unchanged. "SQLite source code is in the public-domain and is free to everyone to use for any purpose."
- The one place the rules break: the latest release, set at about 56px with the only filled control below the band. Picked by rule: the newest entry of the release log.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the whole home page: logo, motto, band, statement, the newest release, the index; one screen as before |
| Navigation and its smallest control | the band kept; Search becomes a real field in the band's right end, white on teal, posting to the site's search |
| Where-you-are marker (long pages) | none: the page is one screen; Home carries a lighter band tab (aria-current) |
| Section headings | the owner's parent links (SQL Syntax, C/C++ Interface Spec, Other bindings) head their groups, in the band's teal, at body size and bold |
| Break between sections | distance only: 8px inside a group, 28px between groups, 72px between the index and the sponsors |
| List or table row | one link per line on a 1.6 pitch, no bullets, no rules |
| Buttons and links | underlined teal, plum visited, wheat hover, 2px teal focus ring; Download is the one filled control |
| Numbers and data | the version and its date only; set in the text face, tabular figures |
| Pictures | the feather logo and four sponsor marks; nothing made |
| Quotations and proof | sponsors in one even row, shuffled on each load as before, with the owner's sentence above them |
| Footer | one quiet line: the unofficial-concept notice, in the motto's italic |
| Phone layout | header one row (feather mark, Search, Menu); statement, release and index follow in one column with the same three tiers at smaller values |
| Last screen | sponsors row under the index; the page ends on real marks as it began on the real mark |

## 4. The score

### The story

Not used: this is a list page (score.md section 6).

Source sections cut or merged, and why: none cut. "Latest Release" moved from below the statement to stand opposite it, because it is the most used line on the page. "Common Links" loses its box and becomes the body of the screen. The two statement paragraphs are kept together as one block.

Reference blocks: the Common Links index is the page; it is carried in the idea's shape (grouped by distance by the owner's own nesting). The sponsor wall is compressed to one even row below the index.

### For a list page, in place of the story and the beats

The row: one link, 16px Verdana, teal, underlined, on a 26px pitch. Largest: the group's head link, bold. Smallest: nothing smaller in the index. The eye lands on the first word of the link; there are no bullets to land on first.
The groups: 6 groups. Gap between rows 0 (the line pitch); gap between groups 28px, about three times the leading gap; a group starts with its head link in bold, or with nothing for the two unheaded groups (the owner's own top-level items), which are separated by space only. One way of grouping: space, no rules.
The opening (real entries or real navigation): the band with all seven links and a working search; the statement; the release line; the index. No headline, no promise.
The one exception, and the rule that picks it: the newest release, "Version 3.55.0 (2026-12-07)", set at about 56px with the only filled control, Download. Rule: whatever is newest in the release log.
The ends: the page begins on the real feather mark and ends on four real sponsor marks in one row at the same left edge, then a one-line footer.

### Space

First-screen studies made (three arrangements), and the one chosen: see section 5 below.
Grid: 12 columns in 1328px (56px margins). Three vertical lines: x=56 (logo, band, statement, sponsors), the index's first column, and the release column.
Distance tiers (inside a unit / between units / between sections): 8 / 28 / 72px on desktop; 6 / 20 / 48px on the phone.
Type stance (one size / two far apart / calm headline) and the sizes: one size, 16px for everything (running text 17px), group heads bold; the motto 18px italic; the one exception at 56px.
First screen: figure, where the emptiness is, order of seeing: see section 5.

### What the visitor is shown

The one picture only this subject could have: the feather logo, the site's own artwork, kept at its size. I made no picture. A regular visitor comes to this page for a link, and a drawing would be the first thing on sqlite.org in twenty years that was not text, a logo or a diagram in the docs. Someone could disagree: a to-scale drawing of 155.8 KSLOC of library beside 92053.1 KSLOC of tests would be true and only SQLite's, but it belongs on the testing page, not on the switchboard.
Real views of the thing itself, and where each sits: the thing is the library and its documentation; the page shows the newest release and the real index to the documentation in the first screen. "Try it live!" (the fiddle) stays in the first group of the index.
Proof marks kept (logos, badges, faces), as real files: Bloomberg, Bentley, NDS, Expensify, the site's own files, in one row, shuffled on load.
Medium and line: no made pictures.
Palette: white ground, near-black text, teal #044a64, plum #734559, wheat hover.
Crop and frame: logos at true proportions, even visual height, no frame.
Never in them: anything made.
