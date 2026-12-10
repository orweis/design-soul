# Intent card (round 2)

```
Subject · surface · life   Hacker News · the front page (/news), a working list · years; one reader, many visits a day
The idea        Keep every fix round 1 made and pay for none of them in rows: the page a reader knows, at the same
                density, with nothing that can't be reached.
For whom, when  A returning reader scanning thirty stories between other work, desktop tab or phone (inferred-high).
Kept            Orange #ff6600 bar, Y mark as served with its 1px white keyline, #f6f6ef ground, Verdana at HN's sizes
                (10pt/7pt desktop, 11pt/9pt phone), HN's geometry (shared right-aligned rank column, 14px vote column,
                5px spacer, 18px phone vote column), hanging ranks on phones, title then gray domain, subtext line,
                nav order, login right, visited gray, More, footer row, Search, every href, id and query string.
Broken          None, because plainness is the signature (character.md S1) and density is carried exactly (S2).
Fixed set       1. One size for every title. 2. Orange only in the bar, the footer rule, and a reached-for triangle.
                3. Gray means secondary or already read. 4. Same rows per first screen as the 9 Dec capture.
Device          The orange bar. Large: full width at the top. Small: the vote triangle warming to orange on hover/focus.
Type            Verdana (system) for everything; HN's monospace only in the search input. No web fonts.
Colour          #ff6600 = HN (bar, footer rule, a triangle under the reader's hand). #000 = unread title.
                #707070 (was #828282; round 1 #6b6b6b) = secondary and read, 4.56:1, the smallest passing step.
                #8e8e8e-class triangle at rest (was #999, 2.62:1) for 3:1 non-text contrast. Dark preference kept.
Image           y18.svg and triangle.svg as served. No generated images (refused: see character.md).
Motion          None. The triangle's colour change is instant.
Voice           Plain, never cute; terse, never curt; lowercase chrome. Welcome: none. Error: HN's own, server-side.
The exception   The orange triangle under the pointer or keyboard focus: the one place a reader sees HN's colour
                in the list, and only when they reach for it.
Goes quiet      Everywhere else.
Never           1. No added row height or indentation (row pitch 34px desktop; phone first screen = before's).
                2. No title larger, bolder or coloured (story 1 looks like story 30). 3. No new visible copy (skip
                link only on focus). 4. No picture. 5. No web font.
Targets         WCAG 2.2 AA: text 4.5:1, non-text 3:1, targets 24x24 via out-of-flow hit areas, visible focus.
                Widths 320, 390, 1280x800, 1440. No font requests; page under 40 KB.
Hypotheses      Returning readers dominate; plainness is policy; density is valued; dark rendering wanted;
                #707070 reads as "the same gray" to regulars.
```

## The short list (round 2)

| # | Change | Since round 1 | Reason |
| --- | --- | --- | --- |
| 1 | Secondary gray `#828282` → `#707070` | was `#6b6b6b` | smallest step that passes 4.5:1 on `#f6f6ef`; nearest HN's own `.c73` ramp |
| 2 | Vote hit area ≥ 24×24 as an absolutely positioned `::before`; triangle 10px as served | was margins and a wider column | target size without adding a pixel of row height |
| 3 | Triangle at rest drawn at 3:1 (`mask` of the served SVG) | new | WCAG 1.4.11; round 1 missed it |
| 4 | Visible `:focus-visible` outline | kept | keyboard |
| 5 | Semantics: header/nav/main/footer, `ol` of stories, skip link on focus, vote links named, search labelled, Y mark alt | kept | screen readers, no visible change |
| 6 | Dark preference, print, no horizontal scroll at 320 | kept | as round 1 |
| 7 | HN geometry restored: shared max-content rank column, hanging ranks on phones, 5px spacers, HN line-heights | **new: reverses round 1's density loss** | S2, S3 |
| 8 | Human mark: triangle warms to `#ff6600` on hover and focus | new | the one mark in an ordinary place |
