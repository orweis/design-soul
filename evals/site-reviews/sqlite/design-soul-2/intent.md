# Intent card (round 2)

```
Subject · surface · life     SQLite · sqlite.org home page (unofficial concept) · years; weekly for a returning engineer
The idea                     SQLite's own front page with its volume turned up: the joke at poster size in its own teal, the engine answering on the band, the index where it always was.
For whom, when               A programmer back for the release or one reference page; second, a newcomer asking whether a database belongs inside their program.
Kept                         Feather logo as captured; the rounded teal nav band and its items in order (Home, About, Documentation, Download, License, Support, Purchase, Search); search posting to /search (s=d|c, q); the home paragraph verbatim with its six links; the release sentence with Download and Prior Releases as buttons; all 26 Common Links in order and nesting, BESIDE the intro on desktop; the public-domain sentence verbatim; the sponsor sentence and four logos in random order; Verdana and underlined links; readable with scripts off.
Broken                       Volume, not layout. The tagline leaves the corner and becomes the largest type SQLite has set. The documentation's own syntax diagram comes onto the home page as its one large picture. The prompt sits on the band as a line of text, not in a dark box.
Fixed set                    1. The teal #044a64 is the band: nav, tagline field, foot. Nowhere else as a fill. 2. Verdana for everything read; the condensed display face only for the tagline and the two statements. 3. Every link underlined (the index keeps the owner's no-underline list style). 4. Mono only for what a machine reads or writes: the prompt, the bytes, file names.
Device                       The band: a nav bar that grows into a field for the three words and the prompt, then shrinks back to a nav bar at the foot. Small: the captured feather.
Type                         Saira Extra Condensed 800: the tagline and two statements. Verdana (the subject's face; DejaVu Sans where Verdana is absent): all reading, the index, buttons. JetBrains Mono: prompt, query results, the 16 bytes, file names.
Colour                       #044a64 teal: the band, link ink. Pale teal (#e9f2f5): the diagram's paper. White: the page. Near-black: text. Grey buttons as today's (the owner's own control look).
Image                        Feather logo and four sponsor logos as served. The SELECT syntax diagram as served in lang_select.html (Pikchr SVG), recoloured to the brand teal. No photographs, no illustration, no generated image.
Motion                       None authored. The engine's answer appears when the query runs.
Voice                        Plain, never curt. Dry, never sarcastic. Exact, never padded.
                             Welcome (theirs): "SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine."
                             Wait: "Loading SQLite 3.55.0 for WebAssembly…"  Error: the engine's own text, e.g. "Error: no such table: t".
The exception                The tagline, ten times the size SQLite has ever set it, once, in the band.
Goes quiet                   The index, the sponsors, the release files: plain Verdana on white, as today.
Never                        1. No dark panel for the shell: the prompt is a line on the band (hero). 2. No illustration or generated picture: the only large picture is the docs' own diagram (section 2). 3. No stat row, star count or "trusted by": sponsors under their own sentence (sponsors). 4. No moved index: Common Links in the first screen at 1280 and 1440 (hero). 5. No redrawn feather (header, footer).
Targets                      WCAG 2.2 AA; first screen under 250 KB before interaction (engine loads on Run only); 320, 390, 1280x800, 1440x900, 1920x1080.
Hypotheses                   Returning engineers use the index from the first screen. The owner would accept the tagline at poster scale. The diagram reads as the language, not as decoration.
```

## How the direction was chosen (stage 4)

Sketches in `directions/A|B|C/` (index.html, shot-desktop-fold.png, shot-mobile-fold.png, note.md). Dealt with `scripts/deal.py deal --seed sqlite-round-2` (`deal.json`).

Round 1's three were: invite (band + tagline + dark shell panel, split), show (scorecard), state (fopen() on tinted paper). Round 2's three differ in move and composition: A demonstrate inside the subject's own two-column page; B index as the whole first screen; C stage the world (the syntax diagram full-frame).

**Blind judge: not run, packet ready.** No subagent tool. The six sketch images are in `directions/*/shot-*-fold.png`; the masked versions were not made for sketches (the final page's masked renders are in `readback/`). The lead's look below is self-review.

**Lead's five looks (self-review).**
1. Thumbnail. C has the strongest shape (a drawing nobody else has). A has a clear shape: a teal slab with a bordered list beside it, recognisably sqlite.org's silhouette made loud. B reads as a dark docs portal.
2. At 390. A survives: tagline, prompt, intro, release, then the index (today's phone order). C survives as a poster but the card covers the drawing. B becomes a long list of large links.
3. Headline aloud. All three use the owner's tagline. Nobody else can say it.
4. Remove the subject's material. A loses the tagline, the engine, the index: everything. C loses its picture and its tagline. B loses its index.
5. Next screen obvious. A: yes (the index is already in view; the next screen is the language). C: the index has to come next and is a demotion. B: nothing to try.

The current page as a fourth option: on desktop it already does A's job at whisper volume. A beats it on memory (the tagline at scale, the engine answering) without losing the hub. Restraint was considered and rejected: round 1 showed volume is welcome, and the fault was the lost hub, not the volume.

**Chosen: A.** Taken from the losers, tested in pixels: **from C**, the SELECT diagram at poster scale on pale teal paper, as section 2, full bleed (C's render proves it holds at that size and is legible). **From B**, nothing in the first screen; B showed that the index set large becomes a portal, which confirms keeping the index at reading size in its box.

**Given up.** C's first screen: the most striking image of the three, set aside because the index would leave the first screen again and because a real diagram used as a backdrop is the closest of the three to decoration. B's contents page in a book serif on teal. The serif voice altogether.
