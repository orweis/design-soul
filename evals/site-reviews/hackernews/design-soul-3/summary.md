# Hacker News, round 3: summary

Unofficial concept. Page: `after3/index.html`. Working file: `design-soul-3/score.md`.

## Idea and rules

Rank is points weighed against age, so every row sets its points and its age in the same columns and the order explains itself.

- Shape: the row. Rank gutter, arrow, title; under it a ledger line on fixed tab stops. No boxes, no rules between rows.
- Behaviour: every row states its two forces, points and age, in the same columns, running straight down the page.
- Limit: one family (Verdana stack), three sizes, ink, one grey, beige, white, orange. No pictures, icons beyond the arrow, cards, shadows, bold titles or motion.
- Signal: orange #ff6600 means the house speaking: the top bar, the rule above the footer, the rule beside the FAQ note.
- Voice: the FAQ's, quoted: "You can't derive rank from votes and time alone."

## Kind, row and exception

A list page, built as a restraint job. No story. The row is drawn once and repeated thirty times. The groups are three tens, separated by space alone. After revision, the one exception and peak sits on the first screen, in the right column beside rows 1 to 3. It reads "46 points, ranked 1. 1099 points, ranked 3." at 30 px (the only large type), followed by two FAQ sentences, the source and the time. The column continues down the page: a small orange tick and "points, ranked N" sit beside each of the page's five highest scores (rows 11, 19, 21 and 28; row 3 is in the lead note). The ends: the page opens on the orange bar and "1." and closes on an unnumbered "More", the dated line, and the orange rule.

## Kept, cut, merged

Kept: the orange bar, the Y file, nav order, login, the beige sheet in white, Verdana, the rank gutter, the arrow, the grey second line (amplified into aligned columns), grey visited titles, "discuss", the orange footer rule, the footer links and search. Retired: the pipes in the second line, replaced by tab stops. Merged: "More" sits in the title column (it was briefly numbered 31 in the draft; that was removed). Added: one dated line ("Rows 1 to 30 as read on 10 December 2026 at 10:44 UTC.") and the note at row 28. Changed: the grey darkened from #828282 (3.54:1) to #6b6b6b (4.91:1). After revision, titles are 14 px and the ledger 11 px. About 24 rows show above the fold (Hacker News shows 25), and the page is 1.5 screens long (Hacker News: 1.3).

## Builder and lint

Hallmark 2.0.0, custom route, `copy: verbatim`. sloplint `--render` after revision: 0 FAIL, 0 WARN, 44 WAIVED, 3 DISMISSED, 5 NOTE. F25 was dismissed because the note is shortened on phones, not dropped. Waived: 7b (pure black and white are HN's own, `surface: absolute`), 79 (no hero, a list), 49b (titles wrap on phones), 39b (small footer search), 26b (no disabled controls). Dismissed: 77 (one section by design), 23 (the bar is a brand surface). Notes: 19 (dashes in submitted titles), 58 (word counts on a link board). Not used: Hallmark's hero rule, section count, word budget, its hero and finish reviews, and the log.

## Fresh eyes

One round. Word: **restrained**. Protect: the note's voice, a plain claim in large type, a sourced quote and dated numbers.

Their three changes, and what I did:
1. *Move the idea to the first screen and keep it going down the right column.* Done. The lead note now sits beside rows 1 to 3 ("46 points, ranked 1. 1099 points, ranked 3."), with small marks beside the five highest scores. Partly declined: they suggested marking the rows "whose rank and points disagree most". That would need a measure I would have to invent, so I used "the five highest scores on the page", which anyone can check.
2. *Bring back density.* Done. The title cap is gone (row 5 fits on one line), titles are 14 px and the ledger 11 px, and tiers are 1/4/14 px. About 24 rows show above the fold, up from 19.
3. *Fix the phone and the tail.* Done. The nav stays on one line and scrolls inside the bar, "More" is unnumbered, and a one-line note sits under the bar on the phone. "by user" now joins the ledger line, but it still wraps on rows with long counts and names at 390 px.

Draft captures for comparison are in `design-soul-3/draft/`. The difference shows in the strip: the peak has moved from frame 2 into frame 1, and orange ticks run down the right column. The cost is the first screen's quiet area: the largest quiet rectangle fell from 0.36 to 0.11, because the empty right half now holds the house's column. No second critic was run.

## Pictures

None. The logo is the site's own `y18.svg`, downloaded as a file.

## Not checked or unsure

- Real Verdana rendering. This machine falls back to DejaVu Sans, which is wider, so measures and tab stops may shift on Windows and macOS.
- The data is a frozen snapshot. A live version would need a rule to pick the exception row automatically (for example, the row with the most points ranked in the bottom third), and the page would need to cope with a day that has no such row. No YC job row was on the page that morning, so the job-row state is not designed.
- The notes say nothing about why any row sits where it does, and make no claim about it.
- Phone tap targets: the arrow and ledger links have enlarged hit areas, but these are under 44 px tall. Title links are single text lines.
- Logged-in states are not designed: vote arrows after voting, hide, flag, past, the orange asterisk, and green usernames.
- Not tested with a screen reader. Reduced motion is moot because the page has no motion.
- `PRODUCT.md` and `deal.json` in the site folder were seen at the start. They were not used for facts, and `deal.json`'s sketcher deal was not followed.
