# SQLite home page: summary (round 3)

**Fresh eyes: not run, packet ready** (`design-soul-3/critique/`). This page is a draft until the critique comes back.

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
5. **Peak, page 5:** a full-bleed wall of `53 51 4c 69 ... 33 00 |SQLite format 3.|` with one line lit, around "Over one trillion SQLite databases are likely in active use."
6. Silent beat (page 6): "SQLite source code is in the public domain and is free to everyone to use for any purpose." The ending (page 7) gives the blessing the source carries instead of a license, then the sponsors, then the release row again. The footer reads "end of file, offset 28672".

The first and last frames make a pair: the header every database file starts with, and the blessing the source code offers in place of a license.

## Kept, cut, merged

- Kept as they were: the feather logo (the real SVG), "Small. Fast. Reliable. Choose any three.", the blue nav bar, every Common Link with its nesting in the first screen, the opening paragraph and its links, the release line with both buttons, and the sponsor logos (the real files).
- Made larger: the release, which became the offset 96 row; the public-domain sentence, which became the silent beat.
- Retired: the Common Links box. A hairline does its job now.
- Moved: the sponsors went from the first screen to the last. This lowers their prominence. The change is deliberate and counts as a loss.
- Added from pages the home page already links to: fopen (About), testing (How SQLite Is Tested), most deployed, the blessing (Distinctive Features), Long Term Support.

## Pictures

No generated pictures. Every picture is either type (the hex line, the byte wall, the 1-to-590 bar drawn to scale in CSS) or one of the owner's own files (the logo and the four sponsor logos). I chose not to generate any: the material is type.

## Builder and lint

I used Hallmark 2.0.0 on its custom route. Its final lint gave: 0 FAIL, 0 WARN, 1 WAIVED (77: one sentence on page 2 with an empty right third), 1 ANSWERED (F2: "More Information..." is the owner's link text), 2 DISMISSED (23: the accent area is SQLite's own nav bar; 25: the silent beat is set at 28ch) and 4 NOTE (58: the page has 733 words against a budget of 450, because the copy is carried verbatim and Common Links alone is a fifth of it).

## Not checked or unsure

- Verdana is not installed here, so every capture shows the fallback, DejaVu Sans. On Windows and Mac visitors would see Verdana. I did not look at it rendered in Verdana.
- The section offsets (4096, 8192 ...) are a conceit built on the default page size. They are not a claim about any real file. A pedant might read them as one.
- "Nothing to install, configure or administer" is my paraphrase of zeroconf.html, not a quotation.
- The links point at sqlite.org paths taken from the live page. I did not click through them, except the ones I fetched for facts.
- Search is a plain link to /search. It is not the live site's search box.
- I did not test keyboard order by hand, beyond the lint's render tier.
- The first screen's quiet area is modest (largest quiet rectangle 0.21). That is the price of keeping the full Common Links list where it was.
