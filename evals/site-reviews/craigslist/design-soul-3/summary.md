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
- The groups: the nine groups in the old three-column arrangement, held by 40 px gaps and a head in the region's serif (21 px, link blue) 6 px above its words. Every two-column group sits on one shared pitch. Forums is the one denser group (three sub-columns at 14 px).
- The opening: the whole board on the first screen. No headline.
- The one exception (the peak): today, 10 December, a purple square in the calendar. It is the first thing the squint shows.
- The ends: "SF bay area" at the top of the board; "rule #1 is "deal locally"" at the bottom of the board, directly under the lists, at the name's size, with avoid scams & fraud and personal safety tips beside it, in the same face, colour and left edge. The grey margins run down to it. The right margin walks outward on the way: nearby cl, then us cities to cl worldwide. On the phone the same order runs down the page: here, the board, the calendar and help, nearby cl, the world, the closing line.
- No turn and no story, by design (score.md, lists).

## Kept, cut, merged

Kept: the purple Times name with the peace sign, "post an ad" with its green pencil glyph (both glyphs taken from craigslist's own icon font, U+ED00 and U+E916, not redrawn); search; the three-column board in the old group order; all ~190 category links with their real addresses; the emoji on every group head, faves/post/acct and 🌎🐮🐷🐔🐟; the grey side panels; the event calendar with today marked; subarea codes; nearby cl and the us/ca/worldwide links; help, about and charity links; footer links; the phone's tab habit (groups on the left, jobs open by default), built so every group is listed with scripting off.

Changed: board widened from 960 to 1040 px of white with the grey margins filling the rest of the window, so names stop crowding each other; body up from about 14 to 15 px (17 on the phone); side panels left-aligned instead of centred; today's cell from pale yellow with a black border to solid purple; "post an ad" green darkened from #090 to #007a00 to pass 4.5:1; calendar and phone tap rows taller.

Retired, with replacement: the grey band behind each group head and the grey hairline under every link (replaced by spacing tiers 0 / 6 / 40 px); the faint giant "craigslist" watermark behind the phone list (replaced by nothing; it lowered contrast behind text).

Added: one line in the owner's own words from craigslist.org/about, rule #1 is "deal locally", linked to the scams page; the footer's unofficial line.

## Pictures

None. Declined: the subject is a list of words and no made picture would be evidence. Generated pictures: 0.

## Builder

Hallmark 2.0.0, custom route (redesign: polish). Stamp and waivers are in the page's CSS. Final lint (after revision): 17 FAIL, 0 REFLEX, 0 WARN, 27 WAIVED, 1 DISMISSED, 31 NOTE.
- All 17 FAILs are gate 30a (emoji as icon). Override, recorded not waived (Floor gates cannot be waived): the emoji are craigslist's own group marks and the Keep list outranks the builder.
- Waived: 7b (pure white ground; craigslist's board is white and the white middle is the idea's "here"), 38iii (emoji before each head read as an accent word), 49b (long verbatim names wrap at 320 px; one at 1024 px, "craig newmark philanthropies").
- Dismissed: F25 (phone groups sit behind tabs; one tap away, all shown without scripting).
- Not followed, by design: Hallmark's hero, 80-words-per-screen, 6 to 9 sections and big section heads (NOTE 58, 77, 78). A category index opens on its categories.

## Fresh eyes

One round (design-soul-3/critique/round-1.md). Verdict: **restrained** (overall 5 of 10; "better, slightly" than the old page). The critic read the draft as a cleanup with a voice whose idea stops below the first line, with a figureless grey weave and an orphaned ending.

Three changes, in order, and what I did:
1. Make the nine group heads the page's anchors in the region's serif. Done: Times New Roman 21 px. They are set in link blue, not the purple the critic proposed, because purple means here and visited, and purple heads would read as nine visited links. The emoji stay (Keep list) at 15 px.
2. Rebuild the bottom. Done in full: the margins fill the window and run to the bottom of the page; "rule #1 is "deal locally"" now sits in the board directly under the lists at 34 px, with avoid scams & fraud and personal safety tips beside it; legal links and the unofficial line under that.
3. One grid pitch for the board. Done for every two-column group (equal columns, inner gap = column gap; six lines at one pitch); "resumes" is now a link line, not an empty head; on the phone, faves and "all jobs" are back. Declined: jobs in two columns (column 3 would drop to about 20 rows and leave the largest hole on the board; one long jobs column is the old habit); forums on the shared pitch (two columns would make it 26 rows, the densest group stays the one change of density); phone wordmark (the live phone header has only the peace sign); the phone watermark (text sits on it); the location pin (glyph not identified in the site's font, and not to be redrawn); tighter phone leading (the critic measured a 2x capture; rows are 38 px).

Protected: "SF bay area" beside the peace-sign name, unchanged. Draft captures kept in design-soul-3/draft/ for comparison. Only one round was run; the verdict was not stack or poster, so no second round was required.

## Not checked

- Search posts `query` to craigslist.org/search/area/sfbay; parameter not verified against live search.
- "faves" links to the account page; on the live page it is a script action with no address.
- Subarea links use /subarea/sfc etc. as found in the page source; not followed.
- us cities / us states / ca cities / ca provs / cl worldwide open menus on the live page; here they link to about/sites#US, geo.craigslist.org/iso/us, about/sites#CA, geo.craigslist.org/iso/ca and about/sites. Not followed.
- The language select has only "english"; the live one lists more.
- Calendar dates 3 to 9 January use the same sale_date pattern as the live links (the live HTML lists links only to 2 January).
- "Open Sans" is named but not loaded, as on the live page; the capture machine's fallback rendered it.
- The live page's location pin before "SF bay area" is not carried (glyph not identified).
- Phone list rows are about 37 px tall (calendar 40 px), under the 44 px finish target; kept for density.
- No screen-reader or real-device test. Contrast checked by calculation for the main pairs only.
