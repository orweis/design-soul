# Summary: Berkshire Hathaway home page, round 6

**Status: final** (one revision after the outside critique in `ultimate-6/critique/review.md`). Draft captures: `ultimate-6/draft/`.

**Idea.** Berkshire's one-row-a-year performance table, drawn once, is the way into its one-letter-a-year archive.

**Signature object: the year row.** 61 bars, 1965–2025, each that year's change in per-share market value (to scale, from the 2025 letter), plus an empty dashed slot for 2026.
- Opening (first screen): bars from 1977 are purple links to that year's letter; 1965–76 navy, with a key under the row (navy: in the full collection; purple: opens its letter; dashed: 2026 still to be written); 2025 boxed and labelled "Greg Abel's first letter"; hover/focus updates the line above.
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
**Added:** year row; In memory (with the 2027 meeting merged in as its last dated row); the table (with "All 61 years" in a `<details>`); the dollar peak; the letters ending; the 70 companies (from the subsidiary page) below the ending.
**Cut:** the second, mid-page strip and the quoted fraud paragraph (the notice is still the second link on the first screen); the duplicate "Read the 2025 letter" on the first screen. **Merged:** letter links into the ending's year grid; the meeting into In memory.

**Pictures:** none generated. Real file: `after6/assets/geicoimg.gif` (from berkshirehathaway.com). Bars and columns drawn in CSS from the 2025 letter's table.

**Derived figures:** $1 → 1 + 60,992.94 = $60,993.94 ("about $61,000") from 6,099,294%; $1 → 1 + 460.61 = $461.61 ("about $462") from 46,061%; 60,993.94 / 461.61 = 132.1 ("132 to 1"); columns 660 px : 5 px = 132.

**Critic:** one word **composed** (overall 7, "much better" than the old page). Protect: the year strip ending in the dashed 2026 slot.
1. *Cut the second strip, tighten the Buffett section, move the directory below the letters.* Done: mid strip and fraud paragraph cut; dated rows set date-first (no floating leaders); meeting merged into that column; companies moved below the ending; the internal-problem line "Everyone quotes him. Here is what he wrote." moved to lead the ending, where the letters actually follow it.
2. *Close the dead gap beside the tall column; share the left margin.* Done: the headline, sentence and Abel quote now start level with "about $61,000"; the table sheet moved from centred to the 148 px margin the peak uses.
3. *Fix the strip's marks.* Done: stray 2025 leader removed (2025 bar boxed, label beside it); Abel underline measured exactly under the 2025 bar (1255–1274 px); 2026 slot one fixed 34 px height in both strips; key added under the first strip; the first screen has one action, the button.
Also from the review: "INC." restored to the phone wordmark; 1965 axis label kept inside the margin.

**Skills used:** ultimate-design (whole); Design Soul material.md (Finding, Keep, True), idea.md (Finding it, Tests on paper), score.md §2 (kinds of turn and peak); cro-methodology Quick Diagnostic; obviously-awesome Step 1; storybrand-messaging "2. Has a Problem"; Hallmark gates via the lint (two runs). Not opened, for time: made-to-stick, top-design, refactoring-ui, web-typography, ux-heuristics, Design Soul space.md and pictures.md; their steps were done from core.md's own text.

**Lint overrides (second sloplint run: 4 FAIL, 74 REFLEX, 2 WARN):** 19 "Acme" is Acme Brick, a real subsidiary; 19 en dashes are year ranges and inside Abel's quotation; 20 no Hallmark stamp (not a dealt theme); 58 word count, driven by the 70-company reference list. REFLEX left: mostly long owner-written link titles wrapping at 320–768 px, and off-scale spacing.

**Not checked:** that all 61 letter URLs resolve (built from the site's own patterns; 2024 and 2025 fetched); every company URL; screen-reader output; Safari/Firefox; measured contrast of the 12 px domain labels (#5a5a8c on white); the Tinos fallback where Times New Roman is missing.
