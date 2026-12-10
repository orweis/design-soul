# Intent card

```
Subject · surface · life   Hacker News · the front page (/news), a working list · years; one reader, many visits a day
The idea        The page changes nothing you can see, except what was keeping some readers out: earned rank stays the only emphasis.
For whom, when  A returning reader scanning thirty stories between other work, on a desktop tab or a phone (inferred-high).
Kept            Orange #ff6600 bar with the Y mark as served (1px white border); #f6f6ef ground; Verdana; title 10pt (11pt phone)
                then gray domain in parentheses; second line "points by user age | comments"; rank numbers; vote triangle
                (triangle.svg); nav order new | past | comments | ask | show | jobs | submit, login at right; visited
                links turn gray; More; footer link row; Search box; every href, id and query string.
Broken          None, because the subject's plainness is policy (guidelines: "Please don't do things to make titles stand
                out") and its returning readers read familiarity as working. Departures sit below the look: contrast,
                target size, focus, semantics, dark preference.
Fixed set       1. One size for every title. 2. Orange only in the bar (and the footer rule). 3. Gray means secondary
                or already read. 4. Thirty rows, single column, rank order.
Device          The orange bar. Large: full width at the top, nowhere else. Small: the 18px Y mark / favicon.
Type            Verdana (system) for everything: titles 10pt / 11pt on phones; subtext 7pt / 9pt on phones; the
                search input stays monospace as HN sets it. No web fonts.
Colour          #ff6600 = HN, the bar. #000 = an unread title. #6b6b6b (was #828282) = secondary text and read titles,
                now 4.91:1 on #f6f6ef. #f6f6ef = the page. Dark preference: #1d1d1b page, #e8e6df titles, #a3a199
                secondary/read, orange bar unchanged with black text.
Image           None besides y18.svg and triangle.svg, as served. No generated images.
Motion          None.
Voice           Plain, never cute; terse, never curt; lowercase chrome, never shouting. Welcome: none (story 1 is the
                welcome). Error/empty: not shown on this page; the site's own wording is kept wherever it exists.
The exception   The dark rendering: the one place the page looks different, and only when the reader's system asks.
Goes quiet      Everywhere. The world is the plainness itself.
Never           1. No thumbnails, avatars or cards (every row). 2. No title made larger, bolder or coloured (story 1
                looks like story 30). 3. No orange beyond bar and footer rule (points stay gray). 4. No new copy in the
                visible page beyond what HN already prints (skip link appears only on keyboard focus). 5. No web font.
Targets         WCAG 2.2 AA (text contrast 4.5:1, target size 24×24 for votes, visible focus); first-screen weight
                under 25 KB with no font requests; widths 320, 390, 1280×800, 1440.
Hypotheses      Returning readers are the main audience; the plainness is deliberate; density is valued. Dark rendering
                is wanted (tier 5, not seen on HN). The gray darkening keeps the look (a judgement, not measured).
```

## The short list of changes (restraint)
| # | Change | Reason |
| --- | --- | --- |
| 1 | Secondary gray (subtext, domain, rank, read titles, footer) `#828282` → `#6b6b6b` | 3.54:1 fails WCAG AA; 4.91:1 passes while staying recognisably gray |
| 2 | Vote link hit area at least 24×24 CSS px (44px tall on phones) around the unchanged 10px triangle; triangle drawn at `#999` as served | WCAG 2.2 target size; the phone target is the smallest control on the page and the one used most |
| 3 | Visible `:focus-visible` ring (2px black outline, 2px offset; white inside the orange bar) | Keyboard readers currently rely on the browser's faint default |
| 4 | Semantic structure: `header`/`nav`/`main`/`footer`, stories as an `<ol>`, a skip link shown only on focus, the vote link named "upvote" (HN's own title text), search input labelled by its existing "Search:" | Screen readers get a list of 30 instead of a layout table; no visible change |
| 5 | `prefers-color-scheme: dark` rendering of the same page | An expectation for a screen opened at night many times a day; orange bar and all layout unchanged |
| 6 | No horizontal scroll at 320px; long domains wrap | `commonplace-technologies.github.io` and long titles must not push the page wider |
| 7 | Print: bar and votes drop, list prints as text | Cheap edge; HN pages get printed for reading |
