# Summary: Berkshire Hathaway home page, round 6

**Status: draft, critique packet ready.** Packet: `ultimate-6/critique/`. A separate critic should write `review.md` there; I then revise once.

**Idea.** Berkshire's one-row-a-year performance table, drawn once, is the way into its one-letter-a-year archive.

**Signature object: the year row.** 61 bars, 1965–2025, each that year's change in per-share market value (to scale, from the 2025 letter), plus an empty dashed slot for 2026.
- Opening (first screen): bars from 1977 are purple links to that year's letter; 1965–76 navy; 2025 marked "Greg Abel's first letter"; hover/focus updates the line above.
- Return (In memory): the row small, with a bracket for the handover Warren E. Buffett (1977–2024 online) → Gregory E. Abel (2025).
- Decisive (peak, ~55% down): the 61 rows compounded: $1 → about $61,000 vs about $462, columns at 660 px and 5 px. The only element that breaks the row height. Abel's line "the math of compounding works against us" follows.
- Answered (ending): the same row at the same size; every bar purple and opening a letter (1965–76 to the page offering the full collection); 2026 slot reads "next"; "Read the letters" at the row's right end, as on the first screen.

**One action:** read the shareholder letters. Old first screen: 19 exits (16 index links, 2 GEICO links, Legal Disclaimer). All 16 index links remain on the first screen, in the old order, with their "Updated" dates.

**Objections and proof**
| Objection | Proof | Rung |
|---|---|---|
| Who runs Berkshire now? | 18 Sept 2026 release; Abel's first letter; Howard G. Buffett Chairman | 3 |
| Is that endorsement real? | Berkshire's fraud notice, quoted | 6 |
| Why read the letters? | 19.7% vs 10.5%; 6,099,294% vs 46,061%, drawn | 1 |
| Can it go on? | Abel: "the math of compounding works against us" | 7 |
| What is Berkshire? | the release's one-sentence description; 70 operating-company links | 3 |

**Kept:** wordmark with large initials, address, "Official Home Page"; navy text, purple links, red visited links (visited bars turn red); Times; bullets and rules; all 16 links and dates; GEICO gif and capitals ad; the "comments about our WEB page" notice; Legal Disclaimer; copyright.
**Added:** year row; In memory; the table (with "All 61 years" in a `<details>`); the dollar peak; the 70 companies (from the subsidiary page); the 2027 meeting row; the letters ending.
**Cut:** nothing. **Merged:** letter links into the ending's year grid.

**Pictures:** none generated. Real file: `after6/assets/geicoimg.gif` (from berkshirehathaway.com). Bars and columns drawn in CSS from the 2025 letter's table.

**Derived figures:** $1 → 1 + 60,992.94 = $60,993.94 ("about $61,000") from 6,099,294%; $1 → 1 + 460.61 = $461.61 ("about $462") from 46,061%; 60,993.94 / 461.61 = 132.1 ("132 to 1"); columns 660 px : 5 px = 132.

**Critic:** pending.

**Skills used:** ultimate-design (whole); Design Soul material.md (Finding, Keep, True), idea.md (Finding it, Tests on paper), score.md §2 (kinds of turn and peak); cro-methodology Quick Diagnostic; obviously-awesome Step 1; storybrand-messaging "2. Has a Problem"; Hallmark gates via the lint (two runs). Not opened, for time: made-to-stick, top-design, refactoring-ui, web-typography, ux-heuristics, Design Soul space.md and pictures.md; their steps were done from core.md's own text.

**Lint overrides (second sloplint run: 4 FAIL, 74 REFLEX, 2 WARN):** 19 "Acme" is Acme Brick, a real subsidiary; 19 en dashes are year ranges and inside Abel's quotation; 20 no Hallmark stamp (not a dealt theme); 58 word count, driven by the 70-company reference list. REFLEX left: mostly long owner-written link titles wrapping at 320–768 px, and off-scale spacing.

**Not checked:** that all 61 letter URLs resolve (built from the site's own patterns; 2024 and 2025 fetched); every company URL; screen-reader output; Safari/Firefox; measured contrast of the 12 px domain labels (#5a5a8c on white); the Tinos fallback where Times New Roman is missing.
