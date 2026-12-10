# SQLite home page: summary (round 3)

**Fresh eyes: one round.** The critic answered *poster*. I made its three changes except for two parts I declined, listed below. The draft captures are in `design-soul-3/draft/`. No second critic has seen the revision.

## Idea

Every SQLite database is one ordinary file that opens with the same sixteen bytes, so the home page reads like that file: it opens on the header at offset 0, and each section after it is the next 4096-byte page, labelled with its offset, down to the end of the file.

Rules
- Shape: the header row. A narrow mono gutter (offset, size) on the left, a hairline across, the description on the right.
- Behaviour: everything is addressed. Sections open at their offset; numbers name the document they come from.
- Limit: Verdana and one mono, no web fonts; no cards, icons, gradients, shadows or generated pictures.
- Signal: SQLite's own nav blue means "you can go here" (links, buttons, nav) and nothing else.
- Voice: plain and exact, with the owner's sentences used as written. "Offset 96 of every database header holds the version number of the library that last wrote the file."
- Break: at the peak, the gutter disappears and the bytes run edge to edge with no address.

## Story

1. SQLite is a C library, and a whole database is one file that opens with sixteen known bytes (page 1: the header string, then offset 96 = 3055000 with Download, with Common Links kept on the right).
2. You use it like `fopen()`, not like a server (page 2: field and value rows).
3. Because it is trusted like a file, it has 590 times as much test code as library code, drawn to scale, and every file since 2004 still opens (page 3).
4. **Turn, page 4:** the background goes dark and the list shows where SQLite already is: every Android device, iPhone, Mac, browser and more.
5. **Peak, page 5 (offset 16384):** a full-bleed wall of `53 51 4c 69 ... 33 00 |SQLite format 3.|` with one line lit, around "Over one trillion SQLite databases are likely in active use."
6. Page 6 (offset 20480) has the public-domain sentence, the blessing the source carries instead of a license, and the sponsors. Then comes the end of file (offset 24576), the quiet last screen: `$ sqlite3 ex1.db` at the headline's size, the command that creates your own file, then Download, then `^D`, the end-of-file key.

The first and last frames make a pair: the sixteen bytes every database file begins with, and the command that makes yours.

## Kept, cut, merged

- Kept as they were: the feather logo (the real SVG), "Small. Fast. Reliable. Choose any three.", the blue nav bar, every Common Link with its nesting in the first screen, the opening paragraph and its links, the release line with both buttons, and the sponsor logos (the real files).
- Made larger: the release, which became the offset 96 row; the public-domain sentence, which became the silent beat.
- Retired: the Common Links box. A hairline does its job now.
- Moved: the sponsors went from the first screen to the last. This lowers their prominence. The change is deliberate and counts as a loss.
- Added from pages the home page already links to: fopen (About), testing (How SQLite Is Tested), most deployed, the blessing (Distinctive Features), Long Term Support.

## Fresh eyes and revision

The critic's word was **poster**. Its three changes:
1. Make each page look like the bytes it claims to be.
2. Make the end answer the opening.
3. Close the hole after the peak and fix the sequence.

The thing to protect was the fold headline. I left it unchanged.

What I changed:
- Page 3 is now a to-scale grid: one blue square for the library against 590 grey squares for the tests.
- Page 2 is now a spec table with field, value and description heads.
- Every gutter has a third line saying what the page holds.
- The "Every…" list is in three groups by kind, at three sizes.
- The repeated version block is cut. The page now ends on `sqlite3 ex1.db` and `^D` (both from cli.html).
- The empty band is cut. Public domain, the blessing and the sponsors are now one page.
- Page 5 is labelled.
- The faults it listed are fixed: the logo box, the phone hex break, the blessing widow, the sponsor sizes, and the phone fold, which now reaches Download.

What I declined:
- Byte rows scaled by how many copies each item stands for. SQLite publishes no per-item counts, so it would need invented numbers.
- A `CREATE TABLE` dump of the facts. It would be invalid SQL posing as code.
- A Menu button on the phone. The two-row bar keeps every link visible.

## Pictures

No generated pictures. Every picture is either type (the hex line, the byte wall, the 1-to-590 bar drawn to scale in CSS) or one of the owner's own files (the logo and the four sponsor logos). I chose not to generate any: the material is type.

## Builder and lint

I used Hallmark 2.0.0 on its custom route. After the revision the lint gives: 0 FAIL, 0 WARN, 5 WAIVED, 1 ANSWERED (F2), 1 DISMISSED (23: the accent area is SQLite's own nav bar) and 5 NOTE. The waived gates are 7b (pure white paper, SQLite's own ground), 77 (page 2 at a reading measure), 82 (the 590 squares, drawn to scale) and 64 (mono gutter). The notes cover the word budget, about 800 words because the copy is carried verbatim, and Hallmark's warning that four Reflex waivers amount to a house style.

## Not checked or unsure

- Verdana is not installed here, so every capture shows the fallback, DejaVu Sans. On Windows and Mac visitors would see Verdana. I did not look at it rendered in Verdana.
- The revision has not been seen by a second critic.
- The section offsets (4096, 8192 ...) are a conceit built on the default page size. They are not a claim about any real file. A pedant might read them as one.
- "Nothing to install, configure or administer" is my paraphrase of zeroconf.html, not a quotation.
- The links point at sqlite.org paths taken from the live page. I did not click through them, except the ones I fetched for facts.
- Search is a plain link to /search. It is not the live site's search box.
- I did not test keyboard order by hand, beyond the lint's render tier.
- The first screen's quiet area is modest (largest quiet rectangle 0.23). That is the price of keeping the full Common Links list where it was.
