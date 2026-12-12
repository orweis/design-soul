# Review: craigslist SF bay area home page (redesign concept)

**1. The idea.** Covering frame 1, the rest says it: craigslist is a place where you post what you want and a stranger answers, so the search box is rewritten as a want ad ("wanted: ___") and the page pays it off with a real "(found)" story. That is an idea and not only a style.

**2. Reach.** The idea is visibly at work in frame 1 (the big "wanted:" field and the "(found) 'any chance I can get my rock back?'" line under it), frame 2 ("wanted: someone honest, nearby" and the trust quote), frame 3 (the rock headline with the stamped (FOUND)) and frame 4 (the "wanted: ___ (found)" field again, with "rule #1: deal locally."). The lower half of frame 1 and the top of frame 2 are the category directory. It is craigslist's own taxonomy so it could not be lifted onto another site, but nothing in it carries the wanted/found idea. The "best of the SF bay area" list in frame 3 is a plain table that could sit on any listings site.

**3. Figure.** In the squint the figure of the first screen is the "wanted:" word with the dark search button to its right. It is the only large dark mass, but the grey field of the category grid below outweighs it in area, so it is a figure on a heavy ground and not a clear winner. Frame 2: one dominant thing, the "It's a stranger. That's the part that makes you hesitate." headline. Frame 3: one dominant thing, the giant rock headline with the stamp. The quotes and the best-of list under it are two of equal weight sitting side by side. Frame 4: one dominant thing, the repeated "wanted: (found)" field.

**4. Emptiness.** On the first screen the empty space is a single band. It runs from the right of "wanted:" across the empty input line to the search button, then down into the gap above the grid. It is one shape and it works, because the field is meant to be empty. The rest of the fold is packed: left rail, three columns, right rail. Frame 2 is allowed to be quiet and is the best breath on the page. The roughly 150 px band between the pink section and the closing field in frame 4 frames nothing. With the footer this far down it reads as a pause before an ending and not as a failure, but it is the loosest gap on the page. The tail of the forums and for-sale lists at the top of frame 2 leaves ragged white to the right of column three, where jobs/gigs end early.

**5. Grouping.** The old page's boxed grey headers and per-row rules are gone; a single rule under each heading now does the work, which is right. The pink band behind frame 3 is a band doing what distance already does, since the section is already set apart by its type size. The rows of best-of listings are true equals. The left rail mixes unequal things at one weight: calendar, help/scam links, about links and the charity emoji row. The worst frame is frame 3, with about five left edges: the page margin at 48 px (eyebrow, headline, quotes), the list column at 750, the stamp at about 515, the right-aligned dates, and the 288 px grid edge that every other frame uses. Frame 3 breaking out to 48 px is deliberate, but the closing field in frame 4 goes back to 288 px while the footer sits at 20 px, so the ending has three edges of its own.

**6. Tempo.** It moves. The directory in frames 1 and early 2 is the dense floor. The turn is frame 2's "It's a stranger." line, where the page goes from tool to voice. The peak is frame 3's rock headline with the (FOUND) stamp. Frame 4 resolves it. No two frames are interchangeable. For the directory part itself, judged as an index: the rows read cleanly with a single rule per group and two even columns. The one exception, discussion forums as a run-on word cloud instead of columns, is well chosen, because it stops a 50-item list from taking a whole column.

**7. The ending.** Side by side, frame 4 answers frame 1 directly. The empty "wanted:" field of the top now has "(found)" written into it at the same size as "wanted:". It is the same weight as the opening, not a small note, and "rule #1: deal locally." is a fitting last line. It only partly earns its place, though. It is a second search box with no new route into the site, and "have one to give? post an ad" is a small green afterthought beside it.

**8. Pictures.** No photographs or drawings, and none are needed; craigslist's thing is the listings themselves, and frame 3 shows real ones (the rock, the guinea-pig lawn service, the Muni car). The only "made pictures" are platform emoji in the category heads and the charity row, plus the typographic (FOUND) stamp. The emoji are stickers by another hand than the serif type, the same as on the old page. Nothing sits on a busy picture and there are no generated-image faults.

**9. The mark of a person.** The rock story. It is a real-sounding free-stuff post with its follow-up edit ("rock is being returned to its child caretakers and place of glory in our garden beds"), tagged "from nearby cl: redding" with a date. That, together with "rule #1: deal locally." and the "nominated by readers" best-of list, is something only someone who knows craigslist's culture would choose.

**10. Faults.**
- The search button floats above the input line: its top is level with the cap height of "wanted:" while the line it belongs to sits about 40 px lower. On desktop the input has no placeholder or caret, so a first-time visitor may read it as a headline rule and not a field.
- The (found) teaser in frame 1 is right-aligned on the same row as "in SF bay area", so the two read as one line of metadata.
- The rock headline's stamp overlaps nothing, but the rotated box pushes line 3 of the headline down, which loosens its leading.
- Phone: the header is one row (logo, post, menu) and the first screen shows the search and the community list, so the page is legible. But the categories are an accordion with community open, and the most used ones, for sale, housing and jobs, are collapsed below it. Jobs and for sale fall below the first screen; on the old phone page they were one tap away in a side tab list. The neighbourhood chips (sfc, sby…) wrap tightly but fit.
- "Unofficial design concept. Not affiliated with craigslist." in the footer is a maker's note, honest for a concept and to be removed in any real build.
- The footer repeats the left rail's about/best-of/hiring/what's new/status links.

**11. Seen before.** The directory is craigslist's own and unmistakable. The big-serif "wanted:" search, the editorial pull-quote section and the giant-headline story with a rotated stamp are the 2024-26 "editorial redesign of a utilitarian site" move: big serif, tinted feature band, stamp. They are familiar from portfolio concepts for Hacker News, Wikipedia and the like. What lifts it above the template is that the words are craigslist's own.

**12. Against the old page.** The old page had a strict boxed grid that let you scan every category and its header at once, a search box in a fixed, obvious place, and, on the phone, a fast tabbed category picker. The new page keeps the whole taxonomy, the calendar, nearby cl and the rails, so a regular visitor would know exactly where they are. What it loses is some scan speed: centred box headers become left-aligned serif heads, and the phone hides most categories behind accordions. The new page is clearly the one where somebody cared, and the rock is what you would remember tomorrow. The old page is remembered only as "craigslist", which is its own kind of strength.

## Three changes, in order of effect
1. Make the "wanted:" field read as a field. Seat the search button on the input line, give the line a blinking caret or a quiet rotating placeholder drawn from real category names ("a couch", "a room in the mission", "a ride to tahoe"), and move the "(found)" teaser onto its own line under the field so it reads as an answer and not as metadata.
2. On the phone, open the category list in the order people use it: for sale, housing and jobs first or open by default, or bring back a compact tab row of the seven category names under the search, so every main section is one tap from the first screen.
3. Give the closing field in frame 4 a job. Turn "have one to give? post an ad" into the second half of the ending, at the same size as "rule #1", so the page ends on both of the site's actions (find, post). Then pull the frame 3 best-of list onto the 288 px grid edge so the feature has one column system and frames 3 and 4 share a left edge.

## One thing to protect
The rock: frame 3's real found post with its stamped (FOUND), answered by the closing "wanted: (found)" field. It is the page's idea made concrete with craigslist's own material.

## One word
**composed**

## Scores
| | score |
|---|---|
| Idea | 7 |
| Reach of the idea | 6 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 7 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **7** |

**Against the old page:** better. Same structure and nothing lost a regular would miss on desktop, plus an idea and a story the old page never had. Only the phone's buried categories keep it from "much better".
