# Intake: SQLite (https://sqlite.org)

Run date: 10 December 2026. Lead: one agent, headless. Depth: default.

## Entry and authority
- Entry: **from a current site**, live URL only, no source code, nobody to interview (headless). `references/inference.md` governs.
- Medium and surface: public web, the home page (`https://sqlite.org/`, served as `index.html`).
- Authorised: a bespoke concept (Hallmark `custom` route) for the public home page. Deliverable is an **unofficial concept** built from scratch in new files, with the current page as content inventory.
- Not authorised: any claim, number, logo or quote that is not on SQLite's own pages; editing anything outside `evals/site-reviews/sqlite/`.

## Builders and locks
- Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (chosen: a public page built from scratch). Route `custom`, entered on the owner's stated agreement to a bespoke page. No theme is dealt.
- Impeccable at `/home/user/design-soul/.upstream/impeccable` (not used for the build; its `craft-floor.md` read for the spent list).
- No `design.md` / `DESIGN.md` in the project. The real brand exists, so Hallmark's brand-truth step runs on the fetched home page and `sqlite.css` (see `field.md`, Brand spec).

## Access
- Fetch and render: yes, through Playwright (`scripts/capture.js`). `sqlite.org` reachable.
- Cohort: every database site tried (duckdb.org, postgresql.org, mysql.com, redis.io, turso.tech, mongodb.com) was **refused by the network allowlist**. Recorded as unreachable and not described. The cohort is a proxy drawn from allowlisted open-source infrastructure sites (see `field.md`).
- Image generation: available (`genimage.py`). Policy: illustrative only. Decision: not used, because the subject has real things to show (the logo, the shell, the release files) and a generated picture would add nothing a visitor could use.
- Subagents: **no Agent or Task tool in this session.** Every role (scout, three sketchers, blind judge, blind reader, task walker, Hallmark's hero and finish reviewers) is done by the lead in sequence and labelled as self-review. The blind read-back is the step most damaged by this.

## Material inventory
Real (tier 2, observed on sqlite.org, captured 9 to 10 December 2026):
- Wordmark and feather logo, `images/sqlite370_banner.svg` (downloaded as captured, `after/assets/sqlite370_banner.svg`).
- Tagline: "Small. Fast. Reliable. Choose any three." (every page, top right).
- Home copy: "SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine. SQLite is the most used database engine in the world. SQLite is built into all mobile phones and most computers and comes bundled inside countless other applications that people use every day." / "SQLite source code is in the public-domain and is free to everyone to use for any purpose."
- Latest release: Version 3.55.0 (2026-12-07), Download, Prior Releases.
- Navigation: Home, About, Documentation, Download, License, Support, Purchase, Search (search posts to `search` with `s=d|c`, `q`).
- Common Links (26 links, two nested groups), all hrefs recorded from the fetched HTML.
- Sponsors: Bloomberg, Bentley, NDS (Navigation Data Standard), Expensify, with their logo files and hrefs, and the SQLite Consortium link. Logos downloaded as served by sqlite.org to `after/assets/`.
- From other subject pages (carried only if used, as found): `whentouse.html` "SQLite does not compete with client/server databases. SQLite competes with fopen()."; `about.html` "Think of SQLite not as a replacement for Oracle but as a replacement for fopen()", support "through the year 2050"; `download.html` file names, sizes and SHA3-256 hashes for 3.55.0, including `sqlite-wasm-3550000.zip (732.29 KiB)`; `news.html` the 3.55.0 note and code-churn table; `testing.html` "100% branch test coverage", 590 times as much test code.

Can be captured from the product: the SQLite Fiddle shell (`/fiddle`), the CLI banner, the download table.

Absent (will not appear): user counts beyond the site's own wording, testimonials, customer logos other than the four sponsors, benchmarks, prices (Purchase page lists paid support but the home page carries no price), team photos, any GitHub star count.

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight budget: 250 KB transferred before interaction, excluding web fonts at most two families. Any live SQL engine loads only on request.
- Widths: 320, 390, 1280x800, 1440x900, 1920x1080.
- Life of the piece: years. The current home page has kept the same structure, logo and tagline across many releases; one returning developer may see it weekly.
