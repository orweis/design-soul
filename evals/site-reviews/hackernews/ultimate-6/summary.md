# Summary: Hacker News front page (round 6)

**Status: draft, critique packet ready.** The packet is in `ultimate-6/critique/`. No outside review yet; no revision yet.

**Idea.** Stories rise by votes and sink with time → the front page also draws itself as a field of points against age, and every ▲ in it opens its story.

**Signature object.** The front-page field: each story on pages 1–2 as a ▲ (HN's own vote arrow) at its age (log, now → 2 days) and points (log). Filled ▲ = front page; hollow △ = 31–60; orange = next to read.
- Opening (first screen, right column beside rows 1–19): ranks 1–30 lit, #1 orange, under "How are stories ranked?" and the FAQ's own answer.
- Decisive (peak, after row 30, ~45–65% down): full-width orange ground, the one break of the rules. The FAQ's question "Why is A ranked below B even though A has more points and is newer?", set with today's real A (#38, 477 points, 21 h) and B (#27, 327 points, 1 day). The field is zoomed to their corner, with A and B joined by a line. The answer is the FAQ's "You can't derive rank from votes and time alone." plus its list of other factors.
- Answered (ending): the first screen's composition again. Rows 31–47 are on the left. The field is on the right with 31–60 lit, 1–30 gone hollow and #31 orange. The filled **More** button sits under it.

**One action.** Read the next story (the orange ▲ / row). At the end that becomes **More**. The old first screen had about 160 exits: 10 in the bar and about 6 per row across 25 rows. All of them are still there.

**Objections → proof** (all in HN's published words, rung 6, or the live data, rung 5):
- Is it current? The ages on every row and on the axis.
- Is it just popularity? The #8 line: 1,682 points, eighth, 23 hours old.
- Who decides? The #23 note: 3 points at rank 23, the second-chance pool, and "Y Combinator owns and funds HN. The HN team is editorially independent."
- Is it all news? The Show HN note, with the Show HN ▲s marked in a small field.
- Is the discussion worth it? The guidelines line.
- The peak answers "why this order" with the FAQ's candour.

**Kept.** All of these are kept: the Y logo (the real `y18.svg`), the orange bar, the beige ground and Verdana, the #828282 grey, the ▲, rank numbers, the (site) links and the subtext line. So are the 30-row density (19 rows on the desktop first screen against about 25 before, 10 on the phone against about 14), the pipe nav, login, More, the footer links and Search.
- **Amplified:** the ▲ becomes the plot mark, and orange becomes the peak's ground.
- **Added:** the margin notes and the 31–47 preview.
- **Cut:** nothing.

**Pictures.** No generated pictures. There is no illustrated world to extend. The fields are drawn in code (SVG) from the real snapshot, in Verdana and the brand colours. The logo is HN's own file.

**Derived figures.** Ages are taken from each item's submission timestamp at the snapshot time, 18:51 UTC on 12 Dec 2026. Where that disagreed with the age HN displays (re-upped items), I used the displayed age.

**Hallmark lint.**
- Run 1: 53 FAIL.
- Fixed in one pass: colour tokens, black focus ring, peak text set black on orange (as HN's own bar does), aria on SVGs, the eyebrow, overflow-x clip, the meta description.
- Run 2: 12 FAIL. What is left is the brand's #828282 grey on beige (3.54:1, kept as a brand asset), Hallmark's word and section budgets (ignored for a list), dashes inside the owners' titles, and the Hallmark stamp.

**Critic.** Pending.

**Not checked yet.**
- Whether #23 is actually a second-chance pool item. The page says only that some links are picked for a second chance; it does not say #23 is one.
- The ages are a snapshot, so the page is a frozen front page.
- Screen-reader pass.
- Keyboard order through 60 SVG links per field.
- Behaviour with scripting off was checked by reasoning, not by test.
