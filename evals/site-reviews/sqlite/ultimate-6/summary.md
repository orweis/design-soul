# Summary: SQLite home page, round 6 (ultimate-design)

**Status: draft, critique packet ready.** Packet: `ultimate-6/critique/`. Critic's review not received yet; one revision pending.

**Idea.** SQLite plans for fifty years → the page is one fifty-year ruler (2000 to 2050), every release drawn at its date, and your file placed at today.

**Signature object: the 2000-2050 release ruler** (379 ticks from the chronology, to scale; solid to today, dashed to 2050).
- Opening (first screen): today's tick lit (3.55.0, 2026-12-07), 24 empty dashed years ahead, Download under the tick.
- Decisive (peak, about 70% down, the only full-bleed and tinted screen): all 379 releases at 4x height, the 273 SQLite 3 releases underlined by one unbroken file-format line from 3.0.0 (2004-06-18) that runs on dashed to a large "2050"; the Library of Congress mark at 2018-05-31; "we plan as if we will be supporting SQLite until 2050."
- Answered (ending): the first screen's grid again; the ruler now carries a blue dashed line, "your.db, still opening in 2050"; Download 3.55.0 on today's tick; the H1 becomes the developers' grandchildren line.
- The middle sections carry zoomed segments of the same ruler: "today" (2024-2027), "3.42.0, 2023-05-16" (2022-2024), and "2000 to today" bracketed as public domain.

**One action.** Download 3.55.0. The old first screen had about 52 exits; all are still reachable (nav, search, the 26 Common Links in their old right column, release links, licence links, sponsors).

**Internal-problem line.** "A file format of your own is a promise you have to keep forever."

**Objections and proof.**
| Objection | Proof on the page | Rung |
| Fit / effort | "SQLite does not compete with client/server databases. SQLite competes with fopen()."; fopen() vs sqlite3_open(); the mostdeployed list (every Android device, iPhone, Mac, Windows 10/11, major browsers...) | 6, 3, 5 |
| Trust | 590x as much test code as library, drawn to scale (155.8 vs 92,053.1 KSLOC, as of 3.42.0); 100% branch coverage; branch-instruction sentence | 1 |
| Price | public-domain grant quoted verbatim; affidavits in a firesafe; Warranty of Title; the four real sponsor marks and Consortium | 6, 3 |
| Longevity | 273 SQLite 3 releases read 3.0.0's files; 2050 plan; Library of Congress 2018-05-31 | 3, 6 |

**Kept / cut / merged.** Kept: logo SVG (same size), nav bar in #044a64 in its order, Verdana, link colours, the owner's intro paragraph and public-domain sentence verbatim, Latest Release (amplified into the action), Common Links (right column, same place, sub-lists run in), sponsors as real files. Amplified: the motto, now the H1 in its own italic; search (now a visible form in the header). Moved: motto from the header's right corner to the H1. Nothing cut.

**Pictures.** No generated pictures. Real files from sqlite.org: `sqlite370_banner.svg`, `bloomberg.png`, `bentley.gif`, `nds.png`, `expensify.png`. Drawn in code: every ruler (SVG built by a script from chronology.html), the 590x bars (CSS).

**Derived figures.**
- 379 releases = count of rows in chronology.html (read 2026-12-11).
- 273 SQLite 3 releases = rows whose version starts "3."; 106 earlier = 379 - 273.
- Bar scale: test bar width / 590.8 = library bar (92,053.1 / 155.8 = 590.8; the site rounds to 590).
- Tick positions: (date - 2000-01-01) / 50 years.

**Skills used.** ultimate-design throughout; Design Soul material.md (Finding, Keep, True), idea.md, score.md 1-4, space.md 1-4, look.js; cro-methodology Quick Diagnostic; obviously-awesome Step 1; storybrand 2; made-to-stick 3-4; top-design Design Process 1-2; Hallmark floor rules and lint (two runs).

**Overrides.** Hallmark: italic inside h1 (the brand's motto is italic), pure white (the brand's ground), word budget and 12-word hero (owner's own paragraph kept verbatim), side stripe on the "today" list (it is the today tick hanging down), off-scale spacing values (not changed). Signal blue #0f80cc kept for strokes; a darker #0a6aa6 used for text and the button to reach 4.5:1.

**Not checked.** Real Verdana rendering (captured with a DejaVu fallback in this sandbox); screen reader pass; Safari/Firefox; whether sqlite.org/search accepts a cross-origin GET from another host; the mostdeployed list and chronology may change after 2026-12-11.
