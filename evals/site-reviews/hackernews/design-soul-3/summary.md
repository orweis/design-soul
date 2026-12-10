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

A list page, built as a restraint job. No story. The row is drawn once and repeated thirty times. The groups are three tens, separated by space alone. The one exception, and the peak, sits beside row 28 (90% down the list). Row 28 has the second-highest points on the page and sits near the bottom. Beside it: "988 points, ranked 28." at 40 px, the only large type and the only orange inside the list, with two FAQ sentences under it. The ends: the page opens on the orange bar and "1." and closes on "31. More" and the orange rule.

## Kept, cut, merged

Kept: the orange bar, the Y file, nav order, login, the beige sheet in white, Verdana, the rank gutter, the arrow, the grey second line (amplified into aligned columns), grey visited titles, "discuss", the orange footer rule, the footer links and search. Retired: the pipes in the second line, replaced by tab stops. Merged: "More" became row 31. Added: one dated line ("Rows 1 to 30 as read on 10 December 2026 at 10:44 UTC.") and the note at row 28. Changed: the grey darkened from #828282 (3.54:1) to #6b6b6b (4.91:1). Titles went from about 13 to 15 px. Row pitch went from about 34 to 42 px, and the page from 1.3 to 1.9 screens.

## Builder and lint

Hallmark 2.0.0, custom route, `copy: verbatim`. sloplint `--render`: 0 FAIL, 0 WARN, 45 WAIVED, 2 DISMISSED, 5 NOTE. Waived: 7b (pure black and white are HN's own, `surface: absolute`), 79 (no hero, a list), 49b (titles wrap on phones), 39b (small footer search), 26b (no disabled controls). Dismissed: 77 (one section by design), 23 (the bar is a brand surface). Notes: 19 (dashes in submitted titles), 58 (word counts on a link board). Not used: Hallmark's hero rule, section count, word budget, its hero and finish reviews, and the log.

## Fresh eyes

Not run, packet ready: `design-soul-3/critique/` (five after captures, five before captures in `before/`, a one-line brief). This page is a draft until that step runs.

My own check of the strip (not evidence): the points column reads in both frames. The note is the only event. The gaps between groups of ten are nearly invisible at strip size. The ending answers the opening quietly.

## Pictures

None. The logo is the site's own `y18.svg`, downloaded as a file.

## Not checked or unsure

- Real Verdana rendering. This machine falls back to DejaVu Sans, which is wider, so measures and tab stops may shift on Windows and macOS.
- The data is a frozen snapshot. A live version would need a rule to pick the exception row automatically (for example, the row with the most points ranked in the bottom third), and the page would need to cope with a day that has no such row. No YC job row was on the page that morning, so the job-row state is not designed.
- The note does not say why row 28 sits at 28, and no claim is made about it.
- Phone tap targets: the arrow and ledger links have enlarged hit areas, but these are under 44 px tall. Title links are single text lines.
- Logged-in states are not designed: vote arrows after voting, hide, flag, past, the orange asterisk, and green usernames.
- Not tested with a screen reader. Reduced motion is moot because the page has no motion.
- `PRODUCT.md` and `deal.json` in the site folder were seen at the start. They were not used for facts, and `deal.json`'s sketcher deal was not followed.
