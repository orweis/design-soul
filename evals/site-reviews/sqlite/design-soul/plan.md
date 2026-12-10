# Plan

## Storyboard
| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I, where can I go? | SQLite, and its eight nav items | feather logo as captured | white strip, logo left, nav right; on phone Home, Menu, Search | quiet | the band below |
| 1 | What is this, and can I get it? | "Small. Fast. Reliable. Choose any three." A C-language library that implements an SQL database engine. Download 3.55.0. | the real engine: a `sqlite>` prompt that runs SQLite 3.55.0 WebAssembly in the page | teal band, headline left at display size, shell beneath; one button (Download) and one text link (Prior Releases) | loud | "where is the page I came for?" |
| 2 | Where is the page I came for? | Common Links, all 26 | the links themselves | packed index in four columns (two on phone), group heads in the body face | medium, read slowly | "but what is it, really?" |
| 3 | What is it, really? | "SQLite competes with fopen()." with the home paragraph | the home paragraph with its six linked words, cited quote from whentouse.html | one large statement left, paragraph right, wide | loud (second loud moment, ink not band) | "can I use it?" |
| 4 | Can I use it, and what exactly do I get? | Public domain, free to everyone for any purpose. The 3.55.0 files. | source code link, public-domain link; four files from download.html with sizes | a table (file, size, what it is), the licence sentence as its head | medium | "who pays for this?" |
| 5 | Who keeps it going? | Sponsors and SQLite Consortium members | four logos as served | a row of logos under the sentence, no frame | quiet | the end |
| 6 | Footer: anything else? | the band again with the three words, nav repeated, search | the tagline | teal band, one line, nav links, search form | quiet-loud (returns to the idea) | none |

Headings alone, in order: "Small. Fast. Reliable. Choose any three." / "Common Links" / "SQLite competes with fopen()." / "SQLite source code is in the public domain." / "Sponsors". They tell SQLite's story and nobody else's.

## Copy (every line, with source)
- Nav: Home, About, Documentation, Download, License, Support, Purchase, Search (home, verbatim).
- H1: "Small. Fast. Reliable. Choose any three." (home tagline, verbatim; line break after "Reliable.").
- Hero sentence: "SQLite is a C-language library that implements an SQL database engine." (home first sentence, the five adjectives removed; they reappear, linked, in section 3). **Changed copy.**
- Shell label: "Try it live" (home link text "Try it live!", exclamation dropped in a label). Prefilled query: `select sqlite_version();`. Run button: "Run". Wait line: "Loading SQLite 3.55.0 for WebAssembly…" (size dropped at build: the page carries the unzipped .wasm as base64, about 1.6 MB, not the 732 KiB zip). The help line under the shell: "The SQLite 3.55.0 WebAssembly build, running in this page. Full shell: SQLite Fiddle." (fiddle link).
- Action: button "Download 3.55.0"; text "Version 3.55.0 (2026-12-07)." links to releaselog/3_55_0.html; "Prior Releases" link to chronology.html.
- Section 2 head: "Common Links" (verbatim) and the 26 links verbatim, "Other bindings:" kept as a group head.
- Section 3 head: "SQLite competes with fopen()." (whentouse.html, verbatim). Cite: "From When to use SQLite" linking whentouse.html. Body: home paragraph verbatim with its links, ending "More Information..." (about.html).
- Section 4 head: "SQLite source code is in the public domain." from "SQLite source code is in the public-domain and is free to everyone to use for any purpose." Body keeps the remainder: "Free to everyone to use for any purpose." **Changed copy** (split in two). Table: four files from download.html (amalgamation 2.93 MiB, src 14.55 MiB, wasm 732.29 KiB, doc 11.45 MiB) with their own descriptions shortened from download.html; link "All files and SHA3-256 hashes on the Download page". Table heads: File, Size, What it is.
- Section 5 head: "Sponsors" (verbatim). Sentence verbatim with Consortium link.
- Footer: tagline once more in the band; nav; search form (Search Documentation / Search Changelog, Go). 

Welcome, wait, recovery read in sequence: "SQLite is a C-language library…" / "Loading SQLite 3.55.0 for WebAssembly…" / engine error verbatim, prefixed "Error:" and the prompt kept so the visitor can edit and rerun. If the engine cannot load (offline, scripts blocked): "The engine could not load here. Try it in SQLite Fiddle." with link. With scripts off the shell shows the query and a link to Fiddle instead of a Run button.

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `assets/sqlite370_banner.svg` | captured from sqlite.org/images | header and footer, as served |
| `assets/bloomberg.png`, `bentley.gif`, `nds.png`, `expensify.png` | captured from sqlite.org/images/foreignlogos | sponsors, as served |
| `assets/sqlite3.js`, `assets/sqlite3-wasm.js` | sqlite-wasm-3550000.zip from sqlite.org/2026 (SHA3-256 verified against download.html: 68eef3b3…a013b6a); the .wasm embedded as base64 so it loads from disk | the shell, loaded on first Run only |
| Generated images | none | none |
Favicon: the captured SVG logo is a banner, not a square; favicon left to the owner's existing `favicon.ico` path (absent in this concept, listed).

## States and ordinary places
- Shell: idle (query prefilled), loading (wait line), result (table of rows), empty result ("No rows."), error (engine text), engine failed to load (link to Fiddle), scripts off (no Run, link to Fiddle).
- 404 / no results: line in plan voice for the owner; not built (single-page concept).
- Footer: the band and the three words (the ordinary place named in `soul.md`).
- Search: real form posting to https://sqlite.org/search.

## Motion
None authored.
