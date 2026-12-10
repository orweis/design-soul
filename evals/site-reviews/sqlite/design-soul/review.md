# Review: SQLite home page concept

Unofficial concept. Every role below was done by the lead in sequence (no Agent/Task tool in this session). Nothing here is a blind result; each is labelled self-review.

## Delivery block (soul statement, four lines, with tiers)
- **Who:** a programmer returning for the release or one reference page; second, a newcomer deciding whether a database belongs in their program. *(2/5, inferred-high / inferred-low)*
- **Belief, their words:** "SQLite competes with fopen()." *(2, observed, whentouse.html)*
- **One detail:** "Small. Fast. Reliable. Choose any three." *(2, observed, every page)*
- **Refusal:** no marketing hero, stat row, star count or customer logo wall. *(2, inferred-high)*

Hypotheses awaiting the owner: returning engineers are the main audience; the tagline is liked and recognised; a larger scale is acceptable on a deliberately plain site; "SQLite competes with fopen()" may be lifted from whentouse.html onto the home page.

## Builder: Hallmark 2.0.0, custom route
- Brand truth: `#044a64`, Verdana, logo SVG fetched from sqlite.org (field.md). Faces: Archivo (checked clear with `theme.mjs check --face`), JetBrains Mono for code only.
- sloplint `--render`, final: **0 FAIL, 0 REFLEX, 0 WARN, 1 WAIVED (77: the public-domain section's mass is a four-row file table), 1 DISMISSED (58 at y=1200: the 26-link index counted as words)**.
- Earlier runs fixed: 30 placeholder-token FAILs (tokens filled), horizontal scroll from hidden labels and sponsor logos (34), hero past 1080 at 1920 (44d), index links wrapping at 1280 and 320 (49a), 136 and 117 words on one screen (58: sections reordered, table copy shortened), file links wrapping (49b), two filled buttons side by side (F4: Run and Go demoted to outline).
- Hero review: **in-thread** (no subagent), read `review-hero.md` and ran it on the four hero shots. Word: `ship`. Findings: (1) the logo's white plate sits on a white strip, so no defect; (2) the shell's empty output area leaves air under Run before first use, accepted, it fills on Run; (3) the screen is not one a model would make for "SQLite home page": no dark product page, no stat row, the headline is the owner's line. Settled: 3 of 3 accepted as is.
- Finish review: **in-thread**. Word: `fix`. About: SQLite's own tagline in its own band over a running engine and its documentation index. Remembered: "Choose any three" in giant condensed type, and `3.55.0` answering a query. Findings: (1) index links clipped at 320 with 200% text: fixed (nowrap kept for gate 49a, index scrolls inside itself on phones); (2) "Source code, dedication." is terse after tightening: unresolved, a copy choice for the owner; (3) Seen before: none found; (4) Clean: the footer repeats the tagline by design (the device at the foot); (5) Carried: the idea reaches the footer band, not the index or table, by design ("goes quiet"). Idea line describes the page: yes. What the old page did better: the 26 links sat beside the intro on desktop without scrolling; now they are one screen down.
- Pre-emit critique stamped P4 H4 E4 S5 R4 V4.

## Blind reader (NOT blind)
Masking was impractical (the name is in the logo, the headline's world and the copy) and the reader was the lead. Recorded so the gap is visible, not as a result:
1. What/who: an SQL database library's home for programmers; next I would download or run the query. 2. Whose: SQLite; the feather logo and the tagline told me (trivially). 3. Believes: that being small, fast and reliable is not a tradeoff; left out: hero illustration, testimonials, stats, pricing. 4. Eye: tagline, Download, the prompt. 5. Remember: "Choose any three" huge on teal. 6. Habit: the full colour band is a common hero device; I doubt no fact on the page (all traced, below).
Second pass: idea found in the first screen and the footer (the ordinary place named in advance); the 404 was not built. Never-list: one hero button (yes), sponsors under their own sentence (yes), white below the band (yes), mono only in shell and file table (yes), feather as captured (yes).
**Verdict: no valid blind read-back exists for this run.** This is the run's largest miss.

## Task walk (self, real browser via Playwright, not a person)
Task in the visitor's words: "get the latest SQLite" and "find the window functions page".
- 320 px: no horizontal scroll (scrollWidth 320). At 200% text: no page scroll; the index scrolls inside itself.
- Phone: Menu disclosure opens (details/summary, no script); Search disclosure posts to https://sqlite.org/search with s and q as today.
- Keyboard at 1440: tab order logo, Home…Purchase, Search, Download 3.55.0, Version 3.55.0, Prior Releases, query, Run; every stop showed a solid focus ring (dark blue on white, pale cyan on teal). Ctrl/Cmd+Enter runs the query.
- Shell: `select sqlite_version();` returns `3.55.0` from the real 3.55.0 WebAssembly build loaded from disk; a create/insert/select returns rows with NULL shown; `select * from nope;` returns "Error: no such table: nope". Engine loads only on first Run (about 1.6 MB, base64 .wasm plus sqlite3.js).
- Scripts off: Run hidden, "Scripts are off here. Run it in SQLite Fiddle." shown; all content readable.
- Logo blocked: alt "SQLite" shown.
- Console: no errors, no failed requests from disk (Google Fonts reachable).
- Links: 44 sqlite.org links all return 200 or 206; 5 external links (system.data.sqlite.org and the four sponsor sites) could not be checked here (allowlist) and are copied unchanged from the current page.
- Not walked: reduced motion (nothing animates), long-label stress beyond the existing link names, a real screen reader.

## Facts check (true, checked first)
Every fact traced: tagline, home paragraph, release 3.55.0 (2026-12-07), Common Links and hrefs, public-domain line, sponsors and hrefs (home page); "SQLite competes with fopen()" (whentouse.html); file names and sizes (download.html, wasm zip SHA3-256 verified as 68eef3b3…a013b6a). Logos as served by sqlite.org. No generated images. No invented figure. **Pass.**

## Changed copy (before → after)
- "SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine." (as hero sentence) → "SQLite is a C-language library that implements an SQL database engine." (the full sentence kept verbatim in section 3)
- Tagline (top-right italic aside) → H1 "Small. Fast. Reliable. Choose any three." (words unchanged)
- New on the home page, quoted from whentouse.html: "SQLite competes with fopen()." with "From Appropriate Uses For SQLite"
- "SQLite source code is in the public-domain and is free to everyone to use for any purpose." → H2 "SQLite source code is in the public domain." + "Free to everyone to use for any purpose. Source code, dedication."
- "Latest Release / Version 3.55.0 (2026-12-07). Download Prior Releases" → button "Download 3.55.0" + "Version 3.55.0 (2026-12-07). Prior Releases"
- New labels: "Try it live" (from the link "Try it live!"), "Run", "SQLite 3.55.0 for WebAssembly, running in this page. The full shell is SQLite Fiddle.", "Version 3.55.0 files", table heads "File, Size, What it is", file descriptions shortened from download.html ("Amalgamated C source.", "Full source tree, with tests.", "WASM build and JavaScript APIs.", "Static HTML documentation."), "Binaries and SHA3-256 hashes: Download page.", footer "Unofficial concept…" line.
- Search: inline toggle → disclosure; same form, same endpoint.

## Ledger
Logged with `deal.py log` to `design-soul/ledger.json` inside this folder (the shared ledger lives outside the folder and was not written).

## What would most improve it
The owner's word on the fopen() line and on audience (analytics: share of first visits), and a real blind read by someone outside this run.
