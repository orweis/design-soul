# Summary: craigslist, SF bay area front page (round 3)

Kind: list page, done as a restraint job. Copy fixed: every category name and link is carried verbatim from the live page (read 2026-12-10).

## The idea

Deal locally → the page reads from here outward: the bay area's board sits in the white middle, and every other place is in the grey margin, nearest first.

Rules
- Shape: the column of lowercase words. No boxes, bands or per-row hairlines; a group is a head and its words, held by distance.
- Behaviour: things sit at the distance they are from you. Here (region, today, board) in the white middle; elsewhere (nearby cl, other states, the world, help pages) on the grey margins, smaller and quieter.
- Limit: Times New Roman for the name, the region and the closing line; the live Open Sans/Helvetica/Arial stack for everything else; link blue, purple, and the old green for "post an ad" only; no pictures, no icons beyond the owner's emoji, no shadows, no motion.
- Signal: purple #551a8b (the logo's own colour) means "here": the region name, today, visited links, hover and keyboard focus.
- Voice: the owner's, unchanged. The closing line is theirs: rule #1 is "deal locally".
- The break: today in the event calendar is the only filled shape on the page.

## The score (list page)

- The row: one lowercase category name, 15 px, link blue, 23 px line, underlined only on hover.
- The groups: the nine groups in the old three-column arrangement, held by 40 px gaps and a bold head 6 px above its words. Forums is the one denser group (three sub-columns at 14 px).
- The opening: the whole board on the first screen. No headline.
- The one exception (the peak): today, 10 December, a purple square in the calendar. It is the first thing the squint shows.
- The ends: "SF bay area" at the top of the board; "rule #1 is "deal locally"" at the bottom, in the same face, colour and left edge. The right margin walks outward on the way: nearby cl, then us cities to cl worldwide. On the phone the same order runs down the page: here, the board, the calendar and help, nearby cl, the world, the closing line.
- No turn and no story, by design (score.md, lists).

## Kept, cut, merged

Kept: the purple Times name with the peace sign (taken from craigslist's own icon font, glyph U+ED00, not redrawn); "post an ad" in green under it; search; the three-column board in the old group order; all ~190 category links with their real addresses; the emoji on every group head, faves/post/acct and 🌎🐮🐷🐔🐟; the grey side panels; the event calendar with today marked; subarea codes; nearby cl and the us/ca/worldwide links; help, about and charity links; footer links; the phone's tab habit (groups on the left, jobs open by default), built so every group is listed with scripting off.

Changed: board widened from 960 to 1320 px so names stop crowding each other; body up from about 14 to 15 px (17 on the phone); side panels left-aligned instead of centred; today's cell from pale yellow with a black border to solid purple; "post an ad" green darkened from #090 to #007a00 to pass 4.5:1; calendar and phone tap rows taller.

Retired, with replacement: the grey band behind each group head and the grey hairline under every link (replaced by spacing tiers 0 / 6 / 40 px); the faint giant "craigslist" watermark behind the phone list (replaced by nothing; it lowered contrast behind text).

Added: one line in the owner's own words from craigslist.org/about, rule #1 is "deal locally", linked to the scams page; the footer's unofficial line.

## Pictures

None. Declined: the subject is a list of words and no made picture would be evidence. Generated pictures: 0.

## Builder

Hallmark 2.0.0, custom route (redesign: polish). Stamp and waivers are in the page's CSS. Final lint: 17 FAIL, 0 REFLEX, 0 WARN, 28 WAIVED, 1 DISMISSED, 27 NOTE.
- All 17 FAILs are gate 30a (emoji as icon). Override, recorded not waived (Floor gates cannot be waived): the emoji are craigslist's own group marks and the Keep list outranks the builder.
- Waived: 7b (pure white ground; craigslist's board is white and the white middle is the idea's "here"), 38iii (emoji before each head read as an accent word), 49b (long verbatim names wrap at 320 px; one at 1024 px, "craig newmark philanthropies").
- Dismissed: F25 (phone groups sit behind tabs; one tap away, all shown without scripting).
- Not followed, by design: Hallmark's hero, 80-words-per-screen, 6 to 9 sections and big section heads (NOTE 58, 77, 78). A category index opens on its categories.

## Fresh eyes

fresh eyes: not run, packet ready. Packet: design-soul-3/critique/ (fold, full, mobile, squint, strip; before/ with the same five for the live page; brief.txt with one line). Until the critique comes back this page is a draft.

Self-check (not a substitute): the squint shows the board as one mass with today's square as its figure; the strip is two frames, dense then open; first and last frames pair ("SF bay area" / "deal locally").

## Not checked

- Search posts `query` to craigslist.org/search/area/sfbay; parameter not verified against live search.
- "faves" links to the account page; on the live page it is a script action with no address.
- Subarea links use /subarea/sfc etc. as found in the page source; not followed.
- us cities / us states / ca cities / ca provs / cl worldwide open menus on the live page; here they link to about/sites#US, geo.craigslist.org/iso/us, about/sites#CA, geo.craigslist.org/iso/ca and about/sites. Not followed.
- The language select has only "english"; the live one lists more.
- Calendar dates 3 to 9 January use the same sale_date pattern as the live links (the live HTML lists links only to 2 January).
- "Open Sans" is named but not loaded, as on the live page; the capture machine's fallback rendered it.
- Phone list rows are about 37 px tall (calendar 40 px), under the 44 px finish target; kept for density.
- No screen-reader or real-device test. Contrast checked by calculation for the main pairs only.
