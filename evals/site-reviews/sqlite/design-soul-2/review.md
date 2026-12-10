# Review: SQLite home page concept, round 2

Unofficial concept. One agent, no subagents. Every check the lead could not run blind is marked `not run, packet ready`; the packet is in `readback/` (`questions.txt` says what to give whom).

## Delivery block

- **Who:** a programmer back for the release or one reference page; second, a newcomer deciding whether a database belongs in their program. *(2/5, inferred-high / inferred-low)*
- **Belief, their words:** "SQLite competes with fopen()." *(2, observed, whentouse.html)*
- **One detail:** "Small. Fast. Reliable. Choose any three." *(2, observed, every page)*
- **Refusal:** no marketing hero, no illustration, no stat row, no logo wall, no dark product panel. *(2, inferred-high)*

## Lead's five-second read (self-review, written from `after2/after2-desktop-fold.png` before reopening intent.md)

"A plain, serious database library's home page. Its joke tagline is enormous on a teal slab, a working `sqlite>` prompt sits under it, the docs index is in its usual box on the right, and the download buttons are the old grey ones. Next: Download, or a link in the box." Matches the intent. Labelled self-review; it proves nothing about a stranger.

## Checks

| Check | Result |
| --- | --- |
| True (facts) | **Pass.** Every sentence, label and number traced: home page (paragraphs, release, index, sponsors, nav, search); whentouse.html (fopen sentences); fileformat2.html (16-byte sentence and bytes); about.html (entreaty); download.html (file names, sizes, descriptions verbatim, including the owner's "include test cases"); lang_select.html (diagram SVG as served, recoloured only); lang.html (h1 "SQL As Understood By SQLite"). Lead-written lines: the shell note, the diagram caption, the table head "From the download page", the 404 copy, the concept footer line. No generated images. |
| Particular (blind reader) | **not run, packet ready** (`readback/masked-*.png`, `cohort.txt`, `masking-notes.txt`). The tagline and the index cannot be masked; see notes. |
| Decided | Self-review only: largest choice is the tagline at ~140px on the band beside the unchanged index box; omitted against a typical database home: stat row, feature cards, "Get started" funnel, logo wall, dark code panel. |
| Deep | Self-review only: ordinary places named in advance were the 404 and the footer. 404 built (`after2/404.html`): the band, "No such page.", the prompt with the engine's error idiom, the Common Links. Footer: the band with the owner's entreaty. |
| Character check | **not run, packet ready** (`readback/pair-1-*.png`, `pair-2-*.png`, unlabelled; key in `pair-key.txt` for the parent only). |
| Task walk (self, Playwright, not a person) | **Pass with notes.** 1280x800: tagline, sentence, Download and the whole index visible (Download bottom at 770px). 390: tagline, prompt, release and Download in the first screen (Download bottom 600px; on phones the release block moves above the paragraph, recorded below). 320: no horizontal scroll. The shell runs the real 3.55.0 build from disk: `select sqlite_version();` → 3.55.0; `select * from nope;` → "Error: no such table: nope". Keyboard: skip link, logo, eight nav items, search, input, Run, Fiddle, then body links, all with visible focus. No console errors. Links: 44 sqlite.org links 200 or redirect as on the live site; five external links (system.data.sqlite.org, four sponsors) not reachable on this network, copied unchanged. Not walked: screen reader, 200% text zoom (index scrolls inside its box at 320 by design), scripts-off render (the nojs line is in place but was not captured). |
| Builder | Hallmark 2.0.0, custom route. `sloplint --render` final: **0 FAIL, 0 REFLEX, 1 WARN (23, accent display type: answered in the record below), 7 WAIVED, 1 ANSWERED, 3 NOTE (58: words on one screen and hero sentence length, from the owner's paragraph and index)**. Hero review and finish review in fresh context: **not run** (no subagent; Hallmark forbids the lead opening `review-*.md`). |

## Lint history (what the builder caught and what was done)

- First run: 8 FAIL, 20 REFLEX. Fixed: off-scale paddings (24a), disabled state by opacity alone (39a), dark dropdown with no text colour (41), control heights under 44px (39b: the owner's grey buttons now stand 44px; same look, bigger target), hero ending at the band rather than the release (79: the hub became one section), straight quotes (F1), crowded top of the band (72).
- Floor 49a at 320px ("The CLI (Command-Line Interface)" wrapping in the index): the owner's label stays; the index links are nowrap and the box scrolls sideways on the narrowest phone. This is round 1's resolution, now recorded.
- Overrides by rule 9, recorded as waivers in the stamp: 7b/22 pure white paper (sqlite.org's ground; the captured logo has a white plate that showed on a tint, seen in the 404 render); 49b real file names wrap at 320; 77 the owner's Sponsors section kept at its own weight; F2 "More Information..." keeps three periods; 58 (note level) the owner's 60-word paragraph and 26 links stay in the first screen. A Floor waiver for 58 was rejected by the linter; it is a NOTE, left as is and recorded here.
- WARN 23 (display type in the accent): the statements use #044a64, sqlite.org's own heading and link colour. Kept.

## Side by side (lead's look at before, round 1 and round 2 first screens)

- **Before:** the index and intro side by side; the tagline a 15px italic aside; nothing to remember but the feather.
- **Round 1:** the tagline huge in teal; a dark rounded shell panel in a split; the index a screen down.
- **Round 2:** the before page's own composition, with the band grown into the tagline's field and the prompt as a line on it, the index back in its box beside the intro. Below: the SELECT diagram at poster scale, the fopen line over the file's first 16 bytes.
- Which would a stranger remember? Round 2 or round 1 over the original, for the tagline. Between round 1 and round 2 the first screens are close in memory; round 2 is more clearly sqlite.org (the silhouette and the index box are there), and the second screen is new. That is a judgment by the lead, not a result; the character check is in the packet.

## Human pass (marks added after the build was clean)

1. **Optical:** the tagline set by hand as two unbreakable lines the block hung 0.05em left so the S's stem, not its sidebearing, meets the field's margin, and the second line nudged 0.04em right so the round C sits optically under it. On phones it breaks after "Fast." and "Reliable." by choice, not by the browser.
2. **A small pleasure in an ordinary place:** the 404 answers in the engine's own idiom (`sqlite> select * from pages where name = 'this one';` / `Error: no such page`), then gives the index. Lead's copy, flagged.
3. **A line only this subject could have written:** the footer closes on about.html's "And just as you have received SQLite for free, so also freely give, paying the debt forward."
4. **Deliberate asymmetry:** the nav band's bottom-left corner is square and the bottom-right is round: the band grows down into the main column only and stops short of the index, as a tab would.
5. **The nul byte:** the file header's last byte is shown as a grey `\0`, and the two spaces as underlines, not ironed into a tidy row of letters.

Motion: none authored; the engine's answer appearing is the only change on the page. Stillness is the subject's.

## Changed copy (before → after)

- Tagline (15px italic aside, top right) → H1, same words.
- (none) → "Run" button and note "SQLite 3.55.0 for WebAssembly, running in this page. The full shell is SQLite Fiddle." and, with scripts off, "Scripts are off here. Try it live in SQLite Fiddle."
- Home paragraph, public-domain sentence, "Latest Release", the release line, "Common Links" and all 26 entries: **unchanged, verbatim, in the original order** on desktop. On phones (≤640px) the Latest Release block moves above the paragraph so Download is in the first screen.
- (not on home page) → "SQL Syntax" heading with "The SELECT statement, as drawn on its syntax page. The rest of the language: SQL As Understood By SQLite." (lead's caption; titles are the owner's).
- (whentouse.html) → "SQLite competes with fopen()." as a statement and the full two sentences quoted with "From Appropriate Uses For SQLite".
- (fileformat2.html) → the 16 bytes and "Every valid SQLite database file begins with the following 16 bytes." with "Database File Format".
- (download.html) → "Version 3.55.0 files" table, descriptions verbatim; "Binaries and SHA3-256 hashes: Download page."
- (about.html) → footer quote "And just as you have received SQLite for free, so also freely give, paying the debt forward." with "From About SQLite".
- (none) → "Unofficial concept for the SQLite home page. Every fact and link is taken from sqlite.org as captured on 9 and 10 December 2026."
- (none) → 404 copy: "No such page.", "The address may be old or mistyped. Try the Documentation page, the Common Links, or Search.", "Back to the home page." (lead's, awaiting the owner)
- Search: link that toggles a form → a disclosure holding the same form posting to the same endpoint.

Dropped content: none. Sponsors keep random order (script; static order without scripts).

## Absent

Benchmarks; users beyond the site's own wording; testimonials; prices; a square favicon or mark file (none on the site, none drawn); a 404 on sqlite.org to compare with.

## What would most improve it

A real blind read and the character check from the packet; then the owner's word on two lifts from other pages (fopen() and the entreaty) and on the tagline at poster scale.
