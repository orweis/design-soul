# Plan (round 2)

Builder: Hallmark 2.0.0, custom route (the commission is a bespoke concept page; round 1's intake recorded the agreement; rule 9 overrides recorded in the stamp and below). Built from scratch in `after2/` with the live page as content inventory. Facts as found on sqlite.org, 9 and 10 December 2026.

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I? | SQLite's site | logo as captured, the rounded teal nav band with the eight items | chrome | quiet | the band grows |
| 1 | What is this, and is it the plain one? | "Small. Fast. Reliable. Choose any three." and the engine answering `3.55.0`; the owner's paragraph; the release; the index beside it | tagline, live 3.55.0 WebAssembly build, home paragraph verbatim, release sentence, 26 Common Links | hub: teal field in the main column, index box at the right (desktop); stacked in today's order on the phone | loud | "SQL Syntax" in the index |
| 2 | What does the language look like? | The SELECT statement, as SQLite draws it | lang_select.html diagram, Pikchr SVG, recoloured | one object, full bleed on pale teal, cropped, with a caption and a link to the page | loud | "what is it for?" |
| 3 | What is it for? | "SQLite does not compete with client/server databases. SQLite competes with fopen()." | whentouse.html sentence; the 16-byte header from fileformat2.html, as hex and as text | statement at display size over a line of bytes | medium | who pays for it |
| 4 | Who keeps it going? | Sponsors and the Consortium | home-page sentence, four logos as served, random order | row of logos under the owner's sentence | quiet | can I use it freely? |
| 5 | Can I use it, and what do I get? | "SQLite source code is in the public-domain and is free to everyone to use for any purpose." and the 3.55.0 files | home sentence verbatim; download.html names and sizes | sentence beside a file table | quiet | the ending |
| 6 | Ending | The band again, with the owner's entreaty | about.html: "And just as you have received SQLite for free, so also freely give, paying the debt forward." The nav, the search form | band | medium | none |

Adjacent forms differ: hub, picture, statement-over-bytes, logo row, sentence-and-table, band.

## Copy (every line, with source)

- H1: "Small. Fast. Reliable. Choose any three." (every page, verbatim)
- Prompt: `sqlite>` + editable `select sqlite_version();` + button "Run". Note under it: "SQLite 3.55.0 for WebAssembly, running in this page. The full shell is SQLite Fiddle." (lead's label, round 1, facts from download.html and /fiddle)
- Intro: the home paragraph, verbatim, with its six links and "More Information...".
- Release: "Latest Release" heading kept as an h2 (visually small); "Version 3.55.0 (2026-12-07)." + buttons "Download" and "Prior Releases". Verbatim.
- Index: "Common Links" and the 26 entries verbatim, in order and nesting.
- Section 2 heading: "SQL Syntax" (the owner's index label). Caption: "The SELECT statement, as drawn on its syntax page." Link: "The SELECT statement" to lang_select.html, "SQL Syntax" to lang.html. (lead's caption; title "SELECT" is the page's own)
- Section 3: "SQLite competes with fopen()." large; under it the full two sentences with cite "From Appropriate Uses For SQLite" linked. Bytes: `53 51 4c 69 74 65 20 66 6f 72 6d 61 74 20 33 00` with the text beneath; caption verbatim: "Every valid SQLite database file begins with the following 16 bytes" + "Database File Format" link.
- Sponsors: "Sponsors" + home sentence verbatim + four logos.
- Section 5: home sentence verbatim "SQLite source code is in the public-domain and is free to everyone to use for any purpose." with its two links; table caption "Version 3.55.0 files"; rows from download.html.
- Ending: the about.html sentence quoted with cite "About SQLite"; nav; search; "Unofficial concept…" line.
- 404 (`404.html`): the prompt with `select * from pages where name = 'this one';` and the answer line "No page by that name." then "Start from the Common Links below." Lead's copy, flagged, not the owner's.

## Assets

| Asset | Source |
| --- | --- |
| sqlite370_banner.svg | sqlite.org/images, as captured (round 1 download) |
| bloomberg.png, bentley.gif, nds.png, expensify.png | sqlite.org/images/foreignlogos, as captured (round 1) |
| select-stmt diagram (inline SVG) | lang_select.html fetched 10 Dec 2026, first syntax diagram, black recoloured to #044a64, grey frame to pale teal |
| sqlite3.js, sqlite3-wasm.js, shell.js | round 1's verified 3.55.0 WASM build (SHA3-256 checked against download.html in round 1), reused unchanged except shell.js output styling hooks |
| Generated images | none (character.md, "Making pictures": declined with reason) |

## States and ordinary places

Shell: idle (shows the prompt and the expected `3.55.0` hint is not faked: output area empty until Run), loading ("Loading SQLite 3.55.0 for WebAssembly…"), result table, error (engine text), scripts off (link to Fiddle). 404 built. Footer carries the band. Favicon: the feather is the logo; no square mark file exists on the site (absent), so the concept uses none rather than redraw it.

Motion: none authored.
