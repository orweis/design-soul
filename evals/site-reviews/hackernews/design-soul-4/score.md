# Score: Hacker News (news.ycombinator.com, front page)

Opens with: the content itself (rank 1 is the first thing under the bar)
Body: list
Scope: restraint job
Copy: fixed as the owner wrote it (titles, nav, footer links are the community's and the site's words; I set them, I do not rewrite them)

## 1. Look

Captured live with `look.js` on 10 Dec 2026, 14:51 UTC (`design-soul-4/before-*`). The squint is one grey slab hanging from the left under an orange band; 67% of the first screen is quiet, but the quiet is the unused right half of every row, not a composed field. One type family (Verdana), sizes 9/11/13 px. The meta line is 7pt (9.3 px) in #828282 on #f6f6ef, about 3.6:1: too small and too pale. On the phone the bar is two lines (name above nav), rows are readable, vote arrows are a 13 px target.

### Material (ten facts, no adjectives)

1. The front page is 30 numbered rows; "More" opens rows 31 to 60 (`?p=2`).
2. Each row holds: rank, an up-arrow, a title, the source domain in brackets, then a second line of points, submitter, age and comment count.
3. "The basic algorithm divides points by a power of the time since a story was submitted." (FAQ) So a 27-point story 46 minutes old sits at rank 5 above a 1,207-point story 20 hours old at rank 11.
4. "There are no down arrows on stories." (FAQ) The only control on a row is the up-arrow.
5. "If you click on a black link it will turn grey." (FAQ) A read title recedes.
6. Guidelines: "Please don't do things to make titles stand out, like using uppercase or exclamation points, or saying how great an article is."
7. A row with no comments says "discuss" instead of a count (rank 24 on 10 Dec).
8. "Ask HN" and "Show HN" are title prefixes, not sections; job posts arrive in the same list without points.
9. The page is an orange #ff6600 bar with an 18 px white-bordered Y, on a #f6f6ef ground, set in Verdana, framed at 85% of the window, closed by a second orange rule above the footer.
10. The footer holds Guidelines, FAQ, Lists, API, Security, Legal, Apply to YC, Contact, and a search box that sends to hn.algolia.com.

Native object: the row (rank, arrow, title, domain / points, user, age, comments).
Its states: unread (black) and read (grey); fresh (minutes old, low points, high rank) and old (hours old, many points, sinking); "discuss" (no comments yet) and N comments.
The sentence only they say: "Please don't do things to make titles stand out."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| Orange #ff6600 bar, full width of the frame | carry, same place, same height |
| Y mark, 18 px, white border (real file y18.svg) | carry |
| "Hacker News" bold in the bar + new / past / comments / ask / show / jobs / submit, lowercase, pipe-separated | carry, same order, same words |
| login, top right | carry |
| #f6f6ef ground framed at 85% width on white | carry |
| Verdana, one family, no web font | carry (HN's own face; loading a web font would be a change of voice) |
| The two-line row: title black, meta line grey, domain in brackets | amplify: same anatomy, meta line made readable (larger, darker) |
| Rank numbers in grey to the left | carry |
| The grey up-arrow (real triangle.svg) | carry, tap target enlarged on phone |
| Visited titles turn grey | carry (it is the page's one behaviour) |
| "discuss" for zero comments | carry |
| Density: 30 rows in about one and a half screens | carry, within 10%: the new pitch is a little looser, not airy |
| "More" at the foot of the list | carry |
| Second orange rule above the footer | carry |
| Footer links (8) and Search box | carry; search box made a usable width |
| No pictures, no thumbnails, no ads | carry: a picture would be the first thing on HN to make one title stand out |

First-screen controls to tick off in the build: Y (home), Hacker News, new, past, comments, ask, show, jobs, submit, login, 30 upvote links, 30 title links, 30 domain links (`from?site=`), 30 user links, 30 age links (`item?id=`), 30 comment links, hide is logged-in only (not on the logged-out page), More, 8 footer links, Search.

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| The 30 rows: rank, title, url, domain, points, user, age, comment count, item id | news.ycombinator.com, front page HTML | 10 Dec 2026, 14:51 UTC |
| The submitted timestamps (title attr of age) | same | same |
| Nav and footer link labels and hrefs | same | same |
| "The basic algorithm divides points by a power of the time since a story was submitted." | newsfaq.html | 10 Dec 2026 |
| "There are no down arrows on stories." | newsfaq.html | same |
| "If you click on a black link it will turn grey." | newsfaq.html | same |
| "Please don't do things to make titles stand out…" | newsguidelines.html | same |
| Colours #ff6600, #f6f6ef, #828282; Verdana; 85% frame; 7pt subtext | news.css and front HTML | same |
| y18.svg and triangle.svg | news.ycombinator.com | same |

Points, ages and counts change by the minute. The page carries the time it was read, once, in the footer line.

## 2. The idea

The one fact true here and of no rival: HN asks that no title be made to stand out, and the page obeys it: the only differences between rows are their place in the order and their small grey numbers. (Reddit leads with pictures and coloured flair; Lobsters with coloured tags.)

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Rank is points over time → set points, age and comments as columns so the formula can be read across | layout | "Each story's numbers sit in columns so you can see why it ranks where it does." | Mostly not (needs HN's formula), but any ranked board could do it | 6: table yes, number yes, button no, empty state ("discuss") yes, picture none, break none, footer no, phone poorly (columns collapse), last screen no |
| B. No title may stand out → every row the same voice; the page only makes the row easier to read and hit | material (the row) | "It's the same list, every story the same size; you can just read the small print now and hit the arrows." | Lobsters would accept it, but HN's own guideline is the reason | 8: table = the row; button = the arrow, larger target; quotation = none on this page, the guideline is the page's behaviour; number = the meta line made legible; empty state = "discuss"; picture = deliberately none, and the Y; break = the orange rules at top and end; footer = same links, search usable; phone = same row, larger targets; last screen = More and the closing orange rule |
| C. A read link goes grey → the one behaviour is receding: read rows step back, unread stay forward | behaviour | "Anything you've already read fades; the rest stays black." | Every browser default does this; weak on swap | 5 |

Chosen: B, with C kept inside it as the Behaviour rule (it is HN's own and costs nothing).

This skill's habits the chosen idea uses (file or log in mono, left line with dots, dark cut, giant word, struck list, no pictures), and the subject's reason for each:
- **No pictures.** HN's front page has never carried a picture beyond the Y; its guideline forbids making a title stand out, and a thumbnail is the strongest way to do that. Sibling test: what the visitor sees that they would not on the old page: a meta line they can read without leaning in, arrows they can hit on a phone, a search box they can use, and one marked "newest here".
- None of the others: no mono, no left line, no dark cut, no giant word, no struck list.

Two-frame sketches made for: A and B (`sketches/sketch-{A,B}-frame{1,2}.png`). Frame 2 is the least promising content: rows 20 to 30, More, the footer.
Chosen, and what it did with the middle frame: B. In A's middle frame the numbers sit 700 px from their titles at 1440 wide: points, age and comments separate from the story they belong to and the right half of the screen becomes a spreadsheet; "2 hours ago" wraps. B's middle frame reads as the same page as its first frame: the row is the idea, so the dull part is the idea too.

## 3. The rules

- Shape: the HN row, two lines on one left edge (title, then meta), hung from the rank and arrow; nothing on the page is built in any other shape.
- Behaviour: rows recede once read (visited title goes grey); nothing else moves, nothing animates.
- Limit: Verdana only; three sizes (title, meta, rank/nav share the title size); no boxes, cards, shadows, icons beyond the real arrow and Y; no pictures; no new sections; no dark mode; no web font.
- Signal: orange #ff6600 belongs to HN's frame (bar, Y, closing rule). Inside the list it marks one thing only: the newest story on the page. Visited grey is the browser's convention and stays.
- Voice, with one sentence in it: HN's own, lowercase and terse in the chrome, owners' words untouched in the rows: "46 minutes ago · newest here".
- The one place the rules break: the newest row's age, underlined in orange with "newest here". Rule that picks it: the row whose submission timestamp is latest among the 30 (computed in the page from the timestamps; falls back to the marked row with no script).

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | Rank 1 to about rank 17 at desktop: the content is the opening, no headline |
| Navigation and its smallest control | The bar unchanged in words and order; links get a visible focus ring and an underline on hover, so the bar works by keyboard |
| Where-you-are marker (long pages) | The rank numbers are the marker (1 to 30); no added device |
| Section headings | None: HN has none, and adding one would be a new section |
| Break between sections | The orange bar at the top and the orange rule before the footer; nothing between |
| List or table row | The two-line row, meta at 12 px #5f5f57 (from 9.3 px #828282), comments link darker than the rest of the meta as the row's second door |
| Buttons and links | The arrow, 10 px drawn, 32 px hit area (44 on phone); title hover underlines; focus ring 2 px #ff6600 offset 2 px |
| Numbers and data | Points, age and comments in tabular figures inside the meta line, as HN writes them ("1184 points") |
| Pictures | The Y only, real file; deliberately nothing else (see Keep) |
| Quotations and proof | None on this page; the titles are the community's own words, set verbatim |
| Footer | Orange rule, More above it, the eight links, a search box wide enough to type in, and one quiet line: unofficial concept + the time read |
| Phone layout | HN's own two-line bar kept; rows full width, arrow hit 44 px, meta at 13 px |
| Last screen | Row 30, More, orange rule, footer: the closing rule answers the bar |

## 4. The score

### The story

Not written: this is a list page. The visitor drives.

Source sections cut or merged, and why: none cut. Bar, list, More, footer, search: all carried in place.

Reference blocks (table, list, wall, quotations): the footer link row is the only one; carried in place below the ending (it already is), compressed to one line.

### For a list page, in place of the story and the beats

The row (largest, smallest, where the eye lands, gap to the next):
- Largest: the title, 15 px black (#000, HN's own), regular weight. Smallest: the meta line, 12 px #5f5f57. Rank 15 px #6b6b62, right-aligned in a 2.2em gutter.
- The eye lands on the title's first word; the domain sits after it in brackets at 12 px, as now.
- Inside the row: title to meta 3 px. Between rows: 13 px. Ratio about 4:1 (HN today: 2 px / 13 px with smaller type, so rows already read as rows; the change is legibility, not grouping).

The groups (gap between groups against gap between rows; what starts a group): there are no groups on the front page and I add none. The list is one run of 30; its only boundaries are the bar and the closing rule.

The opening (real entries or real navigation): the real bar, then rank 1 eighteen pixels below it.

The one exception, and the rule that picks it: the newest story on the page (latest submission time of the 30). Its age is underlined in orange and followed by "· newest here". On 10 Dec 14:51 UTC that is rank 5, "AlphaFold Kinome", 46 minutes ago. It marks the meta line, never the title, so the guideline holds. A regular scanning "what has moved since I looked" gets the fastest arrival without reading every age.

The ends: top is orange bar + rank 1; bottom is rank 30 + More + orange rule + footer. The rule at the bottom answers the bar at the top, as on the live page.

Turn, silent beat: none (list page).

### Space

First-screen studies made (three arrangements), and the one chosen: see section 5.
Grid: one frame, 85% of the window, centred (HN's own). Inside it three verticals: rank right edge (gutter 2.2em), arrow column, title/meta left edge. Footer centred (HN's own formal moment).
Distance tiers (inside a unit / between units / between sections): 3 px (title to meta) / 13 px (row to row) / 26 px (bar to list, list to More, More to rule). 
Type stance (one size / two far apart / calm headline) and the sizes: one size with weight and tone doing the work: 15 px for titles, rank and nav; 12 px for meta, domain and footer. Bar name in bold.
First screen: figure is the column of titles (one mass, left two thirds); the emptiness is the right third of the frame, full height, which the titles face into. Order: bar, rank 1 title, the column. 

### What the visitor is shown

The one picture only this subject could have: none made. HN is better without one: its visitors come for thirty lines of text, the Y is its only mark, and a picture would be the first thing on HN to make one title stand out. Someone could disagree; I hold it.
Real views of the thing itself, and where each sits: the page is the thing itself. The real 30 rows, read live, are the first screen.
Proof marks kept (logos, badges, faces), as real files: the Y (y18.svg) and the arrow (triangle.svg), both downloaded from the site.
Medium and line: none made.
Palette: #ff6600, #f6f6ef, #000, #5f5f57, white.
Crop and frame: n/a.
Never in them: n/a.
