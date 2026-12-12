# Summary: SQLite home page, round 6 (ultimate-design)

**Status: final** (one revision made after the outside critique). Packet and review: `ultimate-6/critique/`. Draft captures: `ultimate-6/draft/`.

**Idea.** SQLite plans for fifty years → the page is one fifty-year ruler (2000 to 2050), every release drawn at its date, and your file placed at today.

**Signature object: the 2000-2050 release ruler** (379 ticks from the chronology, to scale; solid to today, dashed to 2050).
- Opening (first screen): the tall barcode, all 379 releases at full height, today's tick lit (3.55.0), the empty future dashed to a large "2050"; Download under the chart.
- Decisive (peak, about 70% down, the only full-bleed and tinted screen): "Since 2004, one file format." Short ticks, with the pre-3.0 releases greyed; one unbroken line from 3.0.0 (2004-06-18) to today, running dashed to a huge "2050"; the caption "Every SQLite 3 release since, 273 of them, reads and writes a database file made by this one"; the Library of Congress mark at 2018-05-31; the long-term-support quote.
- Answered (ending): the first screen's grid again with the small ruler; a heavy blue dashed line, "your.db, still opening in 2050"; Download 3.55.0; the H1 becomes the developers' grandchildren line.
- Middle: a zoomed "today" strip (35 releases since January 2024) above the fopen() section.

**One action.** Download 3.55.0. The old first screen had about 52 exits; all are still reachable (nav, search, the 26 Common Links in their old right column, release links, licence links, sponsors).

**Internal-problem line.** "A file format of your own is a promise you have to keep forever."

**Objections and proof.**
| Objection | Proof on the page | Rung |
| Fit / effort | "SQLite does not compete with client/server databases. SQLite competes with fopen()."; fopen() vs sqlite3_open(); the mostdeployed list (every Android device, iPhone, Mac, Windows 10/11, major browsers...) | 6, 3, 5 |
| Trust and price (one proof screen) | left: every branch tested both ways, 100% branch coverage, one square for the library beside 590 for the tests (as of 3.42.0); right: the public-domain grant verbatim, affidavits in a firesafe, Warranty of Title, the four real sponsor marks | 1, 6, 3 |
| Longevity | 273 SQLite 3 releases read 3.0.0's files; 2050 plan; Library of Congress 2018-05-31 | 3, 6 |

**Kept / cut / merged.** Kept: logo SVG (same size), nav bar in #044a64 in its order, Verdana, link colours, the owner's intro paragraph and public-domain sentence verbatim, Latest Release (amplified into the action), Common Links (right column, same place, sub-lists run in), sponsors as real files. Amplified: the motto, now the H1 in its own italic; search (now a visible form in the header, which replaces the nav's Search link). Moved: motto from the header's right corner to the H1; the public-domain sentence from the first screen to the head of the licence column. Merged: tests, licence and sponsors into one screen. Cut in revision: two zoomed ruler strips (3.42.0, and 2000 to today).

**Pictures.** No generated pictures. Real files from sqlite.org: `sqlite370_banner.svg`, `bloomberg.png`, `bentley.gif`, `nds.png`, `expensify.png`. Drawn in code: every ruler (SVG built by a script from chronology.html), and the 1-to-590 squares (CSS).

**Derived figures.**
- 379 releases = count of rows in chronology.html (read 2026-12-11).
- 273 SQLite 3 releases = rows whose version starts "3."; 106 earlier = 379 - 273.
- 1 square beside 590 squares (59 x 10): 92,053.1 / 155.8 = 590.8; the site says 590.
- 35 releases since January 2024 = chronology rows dated 2024-01-01 or later (read 2026-12-11).
- Tick positions: (date - 2000-01-01) / 50 years.

**Skills used.** ultimate-design throughout; Design Soul material.md (Finding, Keep, True), idea.md, score.md 1-4, space.md 1-4, look.js; cro-methodology Quick Diagnostic; obviously-awesome Step 1; storybrand 2; made-to-stick 3-4; top-design Design Process 1-2; Hallmark floor rules and lint (two runs).

**Critic.** Word: composed (overall 7, "better" than the old page). Protect: the barcode and the 3.0.0 caption (kept word for word).
1. *Put the tall barcode on the first screen; keep the small chart plus your.db at the end; cut the band to caption and quote.* Done. The first screen now has the full-height barcode and a large 2050. The peak keeps the file line, the caption, 2050 and the quote, with short ticks only, so the chart is not drawn at full size twice.
2. *Cut the zoomed strips, or make them say something.* Cut the 3.42.0 strip (and the 2000-to-today strip). The "today" strip now says "35 releases since January 2024", with its ends written as January 2024 and December 2027.
3. *Recompose tests, licence and sponsors into one proof.* Done: one two-column screen. The tests are led by the branch-coverage line at headline weight, the library is drawn as a visible square beside 590, the other bullets are folded into one line, and the licence and sponsors fill the right half. The dead white before the band is reduced. The duplicate Search is removed. Declined: "set the headlines in a chosen face". Verdana is SQLite's own face (sqlite.css) and is kept; the captures show this sandbox's DejaVu fallback. Also declined: changing the footer's unofficial line, which the brief requires.

**Overrides.** Hallmark: italic inside h1 (the brand's motto is italic), pure white (the brand's ground), word budget and 12-word hero (owner's own paragraph kept verbatim), side stripe on the "today" list (it is the today tick hanging down), off-scale spacing values (not changed). Signal blue #0f80cc kept for strokes; a darker #0a6aa6 used for text and the button to reach 4.5:1.

**Finish list.** True: every figure is on the True list or derived above; no testimonials, prices or urgency; no screenshots. Kept: every old first-screen link is reachable, and the logo is the same size. Phone at 390: one-row header, the Menu (details) opens and reaches every main link, the barcode and Download are on the first screen, and there is no sideways scroll at 320 to 1440. Reduced motion and no-JS: the file line is drawn by default, and the only animation is off under reduce. Focus: visible on all controls. Contrast: text at 4.5:1 or more (the brand blue is darkened for text). Maker's notes: only the required footer line. Hallmark lint (three runs on the draft, one more than the brief allows, because I re-ran it once only to list the FAILs; one confirming run after revision): remaining open findings are the brand italic in the h1, the mask colour literal, the word budget (owner's own text) and spacing-scale reflexes.

**Not checked.** Real Verdana rendering (captured with a DejaVu fallback in this sandbox); screen reader pass; Safari/Firefox; whether sqlite.org/search accepts a cross-origin GET from another host; the mostdeployed list and chronology may change after 2026-12-11.
