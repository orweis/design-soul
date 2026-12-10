# Score: SQLite (sqlite.org home page)

Kind of page: narrative, built on a link board. The first screen keeps the board's job (links, latest release, download) and the page below it tells the story. Not a restraint job, but restrained in surface: one body face (Verdana, as now), one mono, no web fonts, no pictures that are not type or the owner's own files.
Copy: may be rewritten, but the owner's own sentences are used verbatim wherever one exists.

## 1. Look

`design-soul-3/before-*`. Readings: one mass, centre of mass 0.51, three type sizes 14/16/19 (one-size stance, by accident), one ground, density range 0, one box (Common Links), Verdana only, 87 characters a line. A plain document page with a link board on the right. Squint: a grey paragraph block on the left, a tall link column on the right, the sponsor logos as the only dark mass.

### Material (ten facts, no adjectives)

1. A complete SQLite database (tables, indices, triggers, views) is one ordinary disk file. (about.html)
2. Every database file begins with the 16-byte header string `SQLite format 3\000` at offset 0. (fileformat2.html)
3. Offset 96 of the header holds SQLITE_VERSION_NUMBER, the version of the library that last wrote the file; for 3.55.0 that is 3055000. (fileformat2.html; release page)
4. There is no server process; SQLite reads and writes ordinary files. "Think of SQLite not as a replacement for Oracle but as a replacement for fopen()". (about.html)
5. Every SQLite 3 release reads and writes files made by 3.0.0, 2004-06-18; the developers promise this for all future 3.x releases. (onefile.html)
6. The library is about 155.8 KSLOC of C; the project has 590 times as much test code, 92053.1 KSLOC, as of 3.42.0 (2023-05-16). 100% branch coverage. (testing.html)
7. Found in every Android device, iPhone, Mac, Windows 10/11 installation, Firefox, Chrome and Safari, and more; the project estimates over one trillion SQLite databases in active use. (mostdeployed.html, updated 2026-04-21)
8. The code is in the public domain; instead of a license the source offers a blessing. (copyright.html, different.html)
9. The developers intend to support SQLite through the year 2050. Project started 2000-05-09. (about.html, lts.html)
10. 379 releases over 26.3 years (chronology.html, updated 2026-03-20); latest 3.55.0 on 2026-12-07 (home page).

Native object: the database file, and specifically its header: a fixed table of offset, size and description, starting with sixteen bytes that are the same in every file in the world.
Its states: a file at offset 0 (just its name), a file being written (journal, WAL, hot journal), a file last written by version N (offset 96), a file read by a release twenty years newer.
The sentence only they say: "May you do good and not evil. May you find forgiveness for yourself and forgive others. May you share freely, never taking more than you give." And, on every page header: "Small. Fast. Reliable. Choose any three."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The feather logo, top left, at banner size (real SVG from sqlite.org) | carry, same place, same size |
| "Small. Fast. Reliable. Choose any three." top right, italic | carry, same place; amplified once more at the end of the page |
| The SQLite blue navigation bar with Home, About, Documentation, Download, License, Support, Purchase, Search | carry, same place, same blue |
| Common Links, the full list with its nesting, in the first screen on the right | carry, same place, every link; its box is retired, replaced by the page's hairline and gutter (distance groups it) |
| Latest release line with date, Download and Prior Releases buttons, in the first screen | amplify: it becomes the offset 96 row of the header |
| The owner's opening paragraph | carry, verbatim |
| "source code is in the public-domain and is free to everyone to use for any purpose" | amplify: it becomes the silent beat |
| Sponsors and Consortium logos (Bloomberg, Bentley, NDS, Expensify) | carry, real files, but moved to the ending; prominence lowered from first-screen-ish to the last screen. Recorded as a loss. |
| Verdana, one size of type, density, no pictures | carry: Verdana stack stays; type sizes stay few |
| Blue underlined links | carry |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Version 3.55.0 (2026-12-07) | sqlite.org home | 2026-12-10 |
| Header string "SQLite format 3\000", offset 0, size 16 | sqlite.org/fileformat2.html | 2026-12-10 |
| Offset 96, size 4: SQLITE_VERSION_NUMBER; 3.55.0 → 3055000 (encoding X*1000000+Y*1000+Z, from the same spec) | fileformat2.html | 2026-12-10 |
| Default page size 4096 bytes since 3.12.0 (used only for the section offsets 4096, 8192 …; the page does not state it as a claim) | sqlite.org/pragma.html | 2026-12-10 |
| "Every valid SQLite database file begins with the following 16 bytes (in hex): 53 51 4c 69 74 65 20 66 6f 72 6d 61 74 20 33 00" | fileformat2.html §1.3.1 | 2026-12-10 |
| `sqlite3 ex1.db` creates a new database named ex1.db; the shell is ended with the End-Of-File character, usually Control-D | sqlite.org/cli.html | 2026-12-10 |
| Header is 100 bytes; page 1 holds the schema table root after it | fileformat2.html | 2026-12-10 |
| "SQLite does not need to be installed before it is used" (paraphrased as "Nothing to install, configure or administer") | zeroconf.html | 2026-12-10 |
| Opening paragraph, verbatim | sqlite.org home | 2026-12-10 |
| "Think of SQLite not as a replacement for Oracle but as a replacement for fopen()" | about.html | 2026-12-10 |
| No separate server process; reads and writes ordinary disk files; one file holds tables, indices, triggers, views | about.html | 2026-12-10 |
| Cross-platform file: 32/64-bit, big/little-endian | about.html, onefile.html | 2026-12-10 |
| Library less than 900 KiB with all features enabled | about.html | 2026-12-10 |
| Max database 281 TB (2^48 bytes); max row 1 GB | about.html | 2026-12-10 |
| ACID transactions, even after power loss | about.html | 2026-12-10 |
| 155.8 KSLOC library, 92053.1 KSLOC test, 590 times, as of 3.42.0 (2023-05-16) | testing.html | 2026-12-10 |
| 100% branch test coverage; four independent test harnesses | testing.html | 2026-12-10 |
| All SQLite 3 releases read files from 3.0.0, 2004-06-18 | onefile.html | 2026-12-10 |
| Recommended storage format, US Library of Congress | about.html, onefile.html | 2026-12-10 |
| Support intended through 2050; started 2000-05-09 | about.html, lts.html | 2026-12-10 |
| "Every Android device … Most automotive multimedia systems" list | mostdeployed.html (updated 2026-04-21) | 2026-12-10 |
| "it seems likely that there are over one trillion (1e12) SQLite databases in active use" | mostdeployed.html | 2026-12-10 |
| Public domain; affidavits kept in a firesafe at Hwaci; open-source, not open-contribution | copyright.html | 2026-12-10 |
| The blessing, verbatim | different.html | 2026-12-10 |
| Sponsors: Bloomberg, Bentley, NDS, Expensify; "made possible in part by sponsors and SQLite Consortium members" | sqlite.org home (sponsor script) | 2026-12-10 |
| 379 releases over 26.3 years | chronology.html (updated 2026-03-20) | 2026-12-10, not used |

## 2. The idea

The one fact true here and of no rival: every SQLite database in the world is one ordinary file that opens with the same sixteen bytes, and the file is the product.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. A database is one file with a fixed header → the page is that file, read from offset 0, a page at a time | material + layout | "The home page reads like the database file itself: it opens on the header bytes, and every section is the next page of the file, labelled with its offset." | No. Postgres has no file; DuckDB's header says something else. | 9: table (the header's own offset/size/description anatomy), button (a row's action), quotation (the blessing set as the source's header), number (every value in the header mono, with its offset), empty state (header bytes reserved for expansion, must be zero), picture (hex dump drawn in type), section break (a page boundary at the next multiple of 4096), footer (end of file), phone (gutter rides above each row), last screen (the source's header answers the file's). Weak only on "price". |
| B. Supported 2000 to 2050 → the page is a fifty-year ruler, you stand at 2026 | layout | "The page is a ruler from 2000 to 2050 and every fact is pinned to its date." | Barely: no rival promises 2050. | 6: the link board, the logos and the features have no date to sit on. |
| C. Choose any three → every section offers all three, nothing traded | behaviour | "Every section shows small, fast and reliable at once." | Fits any database with a slogan. | 3. |

Two-frame sketches made for: A and B (`sketches/a-file*`, `sketches/b-ruler*`). Middle frame chosen as the least promising content: the documentation link board.
Chosen, and what it did with the middle frame: A. The link board became "page 2, offset 4096", a ruled run of rows hanging from the same gutter as the header, and read as part of the file. B's middle frame had nothing to say: links carry no dates, they fell off the ruler.

## 3. The rules

- Shape: the header row: a narrow mono gutter (offset and size) on the left, a hairline across, the description to the right. Everything hangs from that gutter line.
- Behaviour: everything is addressed. Each section opens at its page offset (0, 4096, 8192 …), each value carries where it lives; sources are named under numbers.
- Limit: Verdana (as now) and one mono, no web fonts (zero-configuration); no cards, no icons, no gradients, no shadows, no rounded panels, no generated pictures; ink, paper and one blue.
- Signal: SQLite blue (#044a64, from their nav bar) means "you can go here": links, buttons, and the nav. Nothing decorative is blue. On the dark ground the same meaning is carried by a pale blue.
- Voice: plain, exact, first person plural only when quoting the developers; facts with their source. "Offset 96 holds the version of the library that last wrote the file. Today that is 3055000."
- The one place the rules break: the peak (page 5). The gutter disappears and the sixteen bytes run full-bleed, edge to edge, row after row, unaddressed: the one place a thing is not labelled with where it lives, because it is everywhere.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the header: offset 0 holds `SQLite format 3\000` set large; offset 96 holds 3055000 and the release with Download |
| Section headings | each heading sits on a row whose gutter reads "page n" and its byte offset |
| Break between sections | a page boundary: hairline plus the next offset; nothing else |
| List or table row | the header's anatomy: gutter (mono key) / description |
| Buttons and links | blue, underlined; buttons are plain bordered rectangles like the old grey ones, in blue; visible focus ring |
| Numbers and data | mono, with the source document named beneath in small type |
| Pictures | type only: the hex of the header string; the 1-to-590 line drawing of code against tests; sponsor logos as real files in one ruled row |
| Quotations and proof | the blessing set as the source's own header, in mono, in the ending |
| Footer | end of file: the final offset, the last links, the concept line |
| Phone layout | the gutter moves above each row as a small mono line; Common Links follow the release row; the hex field wraps to fewer columns |
| Last screen | the blessing (what opens the source) answers the header string (what opens the file) |

## 4. The score

### The story

1. Once: you need to keep data inside a program, and SQLite is a C library whose whole database is one ordinary file that opens with sixteen known bytes.
2. Every day: you open it like a file, not a server: no process, no configuration, one file you can copy to any machine.
3. Because of that: it has to be trusted like a file, so it is tested past reason (590 times more test code than code) and every file since 2004 still opens.
4. Until: you look up and find it is already in every phone, browser and car around you.
5. Until finally: by the project's own estimate over a trillion of these files are in use, every one beginning with the same sixteen bytes.
6. Ever since: it has been free to everyone, given away with a blessing instead of a license, kept up by its sponsors, and the latest release sits where it did at the top.

Source sections cut or merged, and why:
- Opening paragraph → beat 1, verbatim.
- Latest Release → merged into beat 1 as the offset 96 row; repeated at the ending beside Download.
- Common Links → beat 1, right column (carried). Its documentation part is also echoed nowhere else; no duplication.
- Public-domain sentence → beat 6 silent beat.
- Sponsors → beat 7, the ending.
- New, from linked pages: fopen (about), testing (testing.html), most deployed (mostdeployed.html), blessing (different.html). All are pages the home already links to.

### Beats (revised after fresh eyes, round 1)

The draft's beats 6 and 7 are merged into one page and its silent band is cut. The trailing 3055000 repeat is cut. The page now has six pages and an end of file, at offsets 0 to 20480, with EOF at 24576. Every gutter now carries a third line naming what the page holds, so the address explains the frame as well as captioning it.

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 Once | orient | offset 0 (the bytes), offset 96 (the release), offset 100 (the schema, i.e. the owner's paragraph) | `SQLite format 3\000` | right of the release and paragraph, inside the left column | white | dense (link board right) | close | 1 | shared gutter |
| 2 | 2 Every day | show | page 2, "how you use it": a spec table with column heads, like the file format's own header table | the fopen sentence | right third | white | open | medium | 1 | shared gutter |
| 3 | 3 Because of that | prove | page 3, "how it is tested": 1 square against 590, drawn to scale inside the column | the 590-square grid | below the grid, facts set by distance with no rules | white | dense | close | 1 | hard cut |
| 4 | 4 Until (TURN) | turn | page 4, "where it is": three groups by kind (devices, software, "most") at three sizes, no rules | the four device lines at 40px | the gutter column | dark | dense, stepped | wide | 1.2 | bytes start under the list |
| 5 | 5 Until finally (PEAK) | peak | page 5, offset 16384, "how many": the bytes run full-bleed, and only the band carries an address | the byte wall and the trillion sentence | the calm band | dark | densest | wide | 1.3 | hard cut back to white |
| 6 | 6 Ever since | return | page 6, "who may use it": public domain sentence, the blessing in mono rows, sponsors at even optical size | the public-domain sentence, then the blessing | right third | white | open | medium | 1.1 | shared gutter |
| 7 | 6 Ever since (ENDING) | return | end of file, offset 24576: `sqlite3 ex1.db` at the headline's size, the command that makes a new file beginning with the same 16 bytes; Ctrl-D, the end-of-file key that closes the shell; Download | `sqlite3 ex1.db` | around it, most of the screen | white | silent | close | 0.8 | footer |

Turn is beat: 4.
Peak is beat: 5.
Silent beat: 7. The ending is now the quiet screen: one command and one button. The draft's separate silent band read as a hole and is cut.
First frame and last frame, as a pair: first, `SQLite format 3\000` at offset 0, what every database file begins with. Last, `sqlite3 ex1.db` at end of file, the command that creates your own file with those bytes, closed by Ctrl-D. The page ends where the visitor's file begins.

### Space

Grid: 1440 wide, 64px outer margin. Line A: x=64, the gutter (offset/size), 160px wide. Line B: x=248, the content start. Line C: x=1040, the right column (Common Links in beat 1, notes in later beats).
Distance tiers: inside a unit 6–8px; between units (rows) 24–32px; between sections (pages) 160–200px. Ratio ~25×.
Type stance: two sizes far apart, plus a small. Body 16px Verdana; gutter and notes 13px mono; display 80–112px mono (the bytes, the fopen sentence in Verdana at 44px is the one mid size; accepted). 
First screen: figure is the header string; emptiness is the lower left below the release row; order of seeing: 1 the bytes, 2 the release row 3055000 with Download, 3 the Common Links column.

### Pictures

Medium and line: type only, the page's mono; one 2px line weight for the test/code bar. Sponsor logos are the sponsors' own files, shown as found.
Palette: paper, ink, SQLite blue, and on the dark band a deep blue-ink ground with pale text.
Crop and frame: none; the hex field and the bar run to the screen edge.
Never in them: generated imagery, icons, people, redrawn logos. (Declined generation: the material is type.)

## 5. Compose (notes)

Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold --custom`), tokens filled from the rules. Read only SKILL.md steps 4 to 7, direction.md, gates.md §1 to §4. Did not read layout, genre, theme, patterns, craft, fonts (custom run; no web fonts by choice).
Build order: header rows of page 1 first (it is both the first frame and the shape every other row copies), then page 7 as its pair, then the turn and peak, then pages 2, 3, 6.
Overrides recorded in the CSS stamp: waive 64 (mono gutter is the file's byte addresses), waive 77 (page 2 at a reading measure beside an empty right third), dismissed 23 (accent area is SQLite's own nav bar, a Keep item), dismissed 25 (silent beat at 28ch), answered F2 ("More Information..." is the owner's link text), 58 notes left as notes (copy carried verbatim; the page is 733 words against a 450 budget, the Common Links list alone is a fifth of it).

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | the bytes read as the figure but the Common Links column ran off the right edge (the nowrap headline pushed the grid) | turn (4) and peak (5) visible as the only dark frames; the 590 bar began at the outer margin instead of the content line; the peak sentence was smaller than the silent beat's | headline capped at 74px, right column 270px, grid minmax(0,1fr); bar moved to line B; peak sentence raised to 84px; silent sentence lowered to 48px; hex rows set larger |
| 2 (after lint) | one figure (the bytes), paragraph block second, release row third: matches the score's order; emptiness is the lower-left below the release row, one shape but modest (largest quiet rect 0.21, consolidation 0.32) | value line has one dip (frames 4 to 5) and comes back; density range 0.35; height variation 0.54; the peak is the tallest section | lint fixes: spacing to tokens, byte colour raised to 3:1, container capped at 1520, buttons 44px, :active states, meta description; phone nav and sponsor logos reduced |

Self-check (not fresh eyes; read cold from the strip and squint, as critique.md allows):
- Q2 reach: the gutter address is visible in frames 1, 2, 3, 4, 6, 7, 8; frame 5 drops it on purpose. Lift-able frames: the sponsor row in 7 is generic.
- Q3 figure: 1 the bytes; 2 the fopen sentence; 3 the 590 bar; 4 the wall of names; 5 the trillion sentence over bytes; 6 the public-domain sentence; 7 the blessing. Frame 1's paragraph block is close to the bytes in weight.
- Q6 tempo: moves; turn at 4, peak at 5. Frames 2 and 3 are the most alike (both light, sentence then ruled rows); the bar is what separates them.
- Q7 ending: first frame's mono header line and last content frame's mono blessing read as a pair in type; the repeated 3055000 row at the end makes the pair literal.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | poster | (1) make each page look like the bytes it claims to be: 590-cell grid in the column, fopen table as a schema dump, "Every…" items as byte rows scaled by copies, gutter labels that explain; (2) make the end answer the opening: delete the repeated 3055000, close on an end-of-file row at headline size with Download; (3) close the hole and fix the sequence: cut the empty band, fold public domain into the blessing page, label page 5, put the stats back on the content column, stop pages 2 and 3 being twins | the fold headline `SQLite format 3\000` with grey `\000`, hex line and "offset 0 / 16 bytes" gutter | (1) done in part: the 590 squares are drawn to scale inside the column, with the library as one blue square; page 2 is now a spec table with field, value and description heads, like the file format's own header table; every gutter has a third line (the name, the version, what it is, how you use it, how it is tested, where it is, how many, who may use it, your file); the "Every…" list is set in three groups by kind at three sizes, with no rules. Declined: byte rows scaled by copies (the project publishes no per-item counts, so it would need invented numbers), and the `CREATE TABLE` dump (`server NONE` is not valid SQL, so it would be a drawing posing as code). (2) Done: the repeat is cut, and the end of file at offset 24576 is `$ sqlite3 ex1.db` at the headline's size. From cli.html, that command creates a new file, which begins with the same 16 bytes. Then Download, then `^D`, the End-Of-File key that closes the shell. (3) Done: the empty band is cut; public domain, blessing and sponsors are one page (6); the band is labelled page 5, offset 16384; the stats sit on the content column in two columns without rules; pages 2 and 3 now differ (table against square grid). Also fixed the listed faults: paper set to white so the logo's own white ground no longer shows as a box; the hex line breaks between its two 8-byte groups on the phone; the blessing no longer widows; sponsor logos set to even optical heights; the phone fold now reaches Download, with a "Common Links below" link. Declined: collapsing the phone nav into a Menu, because that would hide links behind a script and the two-row bar keeps every link visible. Protected: the fold headline is unchanged. |

| 3 (after round-1 revision) | two masses: the bytes and the Common Links column, as before; the release and paragraph now fill the old dead rectangle (largest quiet rect 0.23, consolidation 0.36) | frame 3 now reads as a grid, not a bar; frame 6 is no longer a hole; frame 8 ends on `$ sqlite3 ex1.db` at the headline's size, a visible pair with frame 1; turn at 4 and peak at 5 unchanged | see Fresh eyes, round 1 |

## 8. Finish

- True: every number and quotation on the page is in the True table with its source; changing numbers carry dates (3.55.0 2026-12-07; mostdeployed updated 2026-04-21; test counts as of 3.42.0, 2023-05-16). No placeholders needed. No made pictures. Logos are the real files from sqlite.org (feather SVG, four sponsor files), not redrawn.
- Kept: logo, motto, blue bar, every Common Link, release line with both buttons, the opening paragraph and its links, the public-domain sentence, sponsors. Sponsors moved from the first screen to the last: a loss of prominence, recorded. The Common Links box is replaced by a hairline.
- Readable: lint render tier reports no contrast failures (the decorative byte field raised to 3:1); focus ring from base.css on every link and button, inverted inside the nav bar; headings h1 then h2 in order; phone at 375 and 390: no sideways scroll, buttons 44px; no motion used.
- Whole: renders from its own folder; no web fonts (Verdana / DejaVu Sans and Menlo / DejaVu Sans Mono stacks, on purpose: zero-configuration). Hallmark lint after revision: 0 FAIL, 0 WARN, 5 WAIVED (7b white paper, 77, 82 the 590 squares, 64, plus one more as printed), 1 ANSWERED, 1 DISMISSED, 5 NOTE (including the note that 4 reflex waivers make a house style).
