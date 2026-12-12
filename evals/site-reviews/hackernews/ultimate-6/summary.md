# Summary: Hacker News front page (round 6)

**Status: final.** Revised once after an outside critique (`ultimate-6/critique/review.md`). The draft's captures are in `ultimate-6/draft/`.

**Idea.** Stories rise by votes and sink with time → the front page also draws itself as a field of points against age, and every ▲ in it opens its story.

**Signature object.** The front-page field: each story on pages 1–2 as a ▲ (HN's own vote arrow) at its age (log, now → 2 days) and points (log). Filled ▲ = front page; hollow △ = 31–60; orange = next to read.
- Opening (first screen, right column beside rows 1–19): ranks 1–30 lit, #1 orange, under "How are stories ranked?" and the FAQ's own answer.
- Decisive (peak, after row 30, ~45–65% down): full-width orange ground, the one break of the rules. The FAQ's question "Why is A ranked below B even though A has more points and is newer?", set with today's real A (#38, 477 points, 21 h) and B (#27, 327 points, 1 day). The field is zoomed to their corner, with A and B joined by a line. The answer is the FAQ's "You can't derive rank from votes and time alone." plus its list of other factors.
- Answered (ending): the first screen's composition again. Rows 31–60 are on the left, all thirty. The field is in a sticky right column with 31–60 lit, 1–30 gone hollow and #31 orange. The filled **More** button sits under it.

**One action.** Read the next story (the orange ▲ / row). At the end that becomes **More**. The old first screen had about 160 exits: 10 in the bar and about 6 per row across 25 rows. All of them are still there.

**Objections → proof** (all in HN's published words, rung 6, or the live data, rung 5):
- Is it current? The ages on every row and on the axis.
- Is it just popularity? The #8 line: 1,682 points, eighth, 23 hours old.
- Who decides? The #23 note: 3 points at rank 23, the second-chance pool, and "Y Combinator owns and funds HN. The HN team is editorially independent."
- Is it all news? Show HN, answered in the same merged note as #23 (one small field: Show HN hollow orange, #23 solid orange).
- Is the discussion worth it? Left unanswered on the page after the revision. The guidelines link stays in the footer.
- The peak answers "why this order" with the FAQ's candour.

**Kept.** All of these are kept: the Y logo (the real `y18.svg`), the orange bar, the beige ground and Verdana, the #828282 grey, the ▲, rank numbers, the (site) links and the subtext line. So are the 30-row density (19 rows on the desktop first screen against about 25 before, 10 on the phone against about 14), the pipe nav, login, More, the footer links and Search.
- **Amplified:** the ▲ becomes the plot mark, and orange becomes the peak's ground.
- **Added:** one merged side note, the peak band, and rows 31–60 with the answered field.
- **Cut:** nothing.

**Pictures.** No generated pictures. There is no illustrated world to extend. The fields are drawn in code (SVG) from the real snapshot, in Verdana and the brand colours. The logo is HN's own file.

**Derived figures.** Ages are taken from each item's submission timestamp at the snapshot time, 18:51 UTC on 12 Dec 2026. Where that disagreed with the age HN displays (re-upped items), I used the displayed age.

**Hallmark lint.**
- Run 1: 53 FAIL.
- Fixed in one pass: colour tokens, black focus ring, peak text set black on orange (as HN's own bar does), aria on SVGs, the eyebrow, overflow-x clip, the meta description.
- Run 2: 12 FAIL. What is left is the brand's #828282 grey on beige (3.54:1, kept as a brand asset), Hallmark's word and section budgets (ignored for a list), dashes inside the owners' titles, and the Hallmark stamp.

**Critic.** Verdict *composed*; overall 7; "better" than the old page. Protect: the triangle as both upvote and data point, and the orange "next to read" marker that moves from #1 to #31.

| Critic's change | What I did |
|---|---|
| 1. Raise the first screen: fill the hole in the right column, make #1 survive the squint, and on the phone cut the chart to a thin band so story #1 is on the first screen | The right column is now one flow. The #8 line and an A/B teaser link ("Why is #38, with 477 points, on page two?") sit under the chart, then the merged note follows, with no gap. The orange #1 ▲ is drawn 2× with a bold 14px label. On the phone the chart is a 104px band; #1 is at y≈230. The critic also noted the phone menu hid the nav, so the menu button is replaced by a scrolling nav row inside the one-row header, with a fade edge (new / past / comments / ask visible). |
| 2. Make frame 4 honest: list 31–60 or retitle; fix the 10/9 label collision; draw A hollow and B filled, marking the pair by size alone | The ending now lists all thirty (31–60) under "And the next thirty."; its chart column is sticky. Labels that collide flip to the left side. In the peak, A (rank 38) is a large hollow △ and B (rank 27) a large filled ▲. A and B labels sit above and below their marks, outlined in orange. The A/B title indents are fixed. |
| 3. Drop the ruled sidebar boxes and merge the small charts; remove "What the threads ask of you"; even out the row gaps | The orange-ruled boxes are gone. One note, "Not only votes", has one small field: Show HN in hollow orange, #23 in solid orange, plus a key. The guidelines note is removed. The rows no longer sit in a grid stretched by notes, so the only extra gaps are the breaks after 10, 20, 40 and 50. |

Strip before and after: the draft had 4 frames, the revision has 5. Frame 1's right column is now full and frame 4 lists 31–60. The difference is visible.

**Finish list.**
- True: every figure comes from the snapshot or from HN's FAQ, guidelines and lists pages.
- Kept: everything on the Keep list. The phone nav is now visible in the header.
- Visitor text: the search for maker's words came back clean.
- Phone: one-row header (52px); all nav links are 51px tall; login is 50px; no sideways scroll.
- Reduced motion and scripting off: the peak line is drawn complete, all 60 rows are there, no file fails to load.
- Headings in order: h1, then three h2s.
- Brand grey #828282 on beige is 3.54:1, kept as a brand asset.
- Hallmark lint was run twice, on the draft, as the brief asks. It was not run again after the revision.

**Not checked.**
- Whether #23 is actually a second-chance pool item. The page says only that some links are picked for a second chance; it does not say #23 is one.
- The ages are a snapshot, so the page is a frozen front page.
- Screen-reader pass.
- Keyboard order through 60 SVG links per field.
- Scripting off was tested with Playwright (JS disabled), but only on desktop.
- The logo tap target on the phone is 20px.
