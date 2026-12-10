# Score: craigslist, SF bay area front page (sfbay.craigslist.org)

Kind of page: list (an index of categories), done as a restraint job
Copy: fixed as the owner wrote it. Every label, link name and abbreviation is carried verbatim ("write / ed / tran", "sm biz ads", "rofo"). I may reorder, set and space them, not rewrite them.

## 1. Look

`look.js` on the live page (design-soul-3/before-*): 1.3 screens, one ground, one texture all the way down (density range 0, value range 0, ground changes 0). Squint: one grey wall of equal grey lines in three columns flanked by two grey side panels. Nothing is a figure; the logo is the only mass that reads at a squint, and barely. 1 type family (Open Sans stack), 7 type sizes between 10 and 32 px, close together. 3 boxes in the first two screens (the grey band headings, the side panels, the calendar). Every link row carries its own grey underline, and every group head sits in a grey band, so it groups with rules and with tints and with space at once.

### Material (ten facts, no adjectives)

1. The page is one region's board: its title is "SF bay area", and the board is scoped to that region (`/search/area/sfbay?cat=…`).
2. The region splits into six subareas, written as three-letter codes: sfc, sby, eby, pen, nby, scz.
3. The board has nine groups: community, services, discussion forums, housing, autos, for sale, jobs, gigs, resumes. About 190 category links in all.
4. Each category is a short lowercase word or abbreviation with slashes or plus signs: "write / ed / tran", "farm + garden", "cds / dvd / vhs", "etc / misc".
5. Each category has a three-letter code in its address: apa (apts / housing), zip (free), mis (missed connections), rnr (rants & raves).
6. The page carries an event calendar of five weeks, starting the Sunday of this week; today (10 December 2026) is marked and the four days before it are greyed and not links.
7. Around the board are other boards: 18 "nearby cl" sites (bakersfield to yuba-sutter), then us cities, us states, ca cities, ca provs, cl worldwide.
8. Its help and about pages say: rule #1 is "deal locally" (about page, "Avoiding Scams & Fraud").
9. Its hiring page describes it as "free classifieds for humanity" and "billion-page-view-per-day scale".
10. Its logo is the word craigslist in Times New Roman, in purple #551A8B, after a peace sign drawn from its own icon font (`.icom-peace`, glyph U+ED00). Each group head has an emoji: 🌈 🛠 ☕ 🏠 🚗 📚 🌞 🌛 📎. The charity line is five animals and a globe: 🌎🐮🐷🐔🐟.

Native object: the category link, a lowercase word in link blue, one of about 190, under a group head.
Its states: unvisited (blue), visited (purple), focused; the calendar day: past (grey, dead), today (marked), coming (blue).
The sentence only they say: rule #1 is "deal locally".

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| Purple Times "craigslist" with the peace sign, top left | carry: same place, same face, same colour; the peace glyph taken from craigslist's own icon font |
| "post an ad" in green, directly under the logo | carry: same place; it stays the one green thing |
| Search box under that | carry |
| The whole board visible on one desktop screen, three columns of groups in the old order (community+services+forums / housing+autos+for sale / jobs+gigs+resumes) | carry: the position of each group is a habit; do not reorder |
| The density: about 190 links, no pictures, no prose | carry; no hero, no headline, no added copy |
| Link blue and visited purple | carry, and make purple mean one thing (see Signal) |
| Grey side panels left and right of a white board | amplify: they are the "here / elsewhere" structure the idea is built from |
| Event calendar in the left panel with today marked | amplify: today becomes the page's one exception |
| Emoji on each group head; ⭐ ✍️ 👤 faves / post / acct; 🌎🐮🐷🐔🐟 | carry (overrides Hallmark's "no emoji as icon": they are the owner's marks) |
| Subarea codes sfc sby eby pen nby scz next to "SF bay area" | carry, set as the region's own row |
| nearby cl list and us cities / us states / ca cities / ca provs / cl worldwide in the right panel | carry |
| Help, safety, about links in the left panel; footer © 2026 craigslist help safety privacy terms about app sitemap | carry |
| Phone layout: logo + "location / SF bay area" header, search, a column of group tabs on the left with one group opened on the right | carry the tabs habit; build it so it works without scripting (all groups listed) |
| Grey band behind each group head and a grey hairline under every link | retire, replaced by: distance (the gap between groups is several times the line gap) and a heavier head that sits close to its list. Groups read by space alone, so the board is one field instead of 190 strips |
| The faint giant "craigslist" watermark behind the phone list | retire, replaced by: nothing. It is a decoration behind text and lowers contrast; the peace sign and purple name carry the mark |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Every group name, category name, link address and subarea code | sfbay.craigslist.org home page HTML | 2026-12-10 |
| Calendar: weeks from Sun 6 Dec 2026 to Sat 9 Jan 2027, today 10 Dec, links `?cat=eee&sale_date=YYYY-MM-DD` for 10 Dec onward | same page | 2026-12-10 |
| nearby cl: bakersfield, chico, fresno, gold country, hanford, mendocino co, merced, modesto, monterey, redding, reno, sacramento, san luis obispo, santa maria, stockton, susanville, visalia-tulare, yuba-sutter | same page (desktop right panel) | 2026-12-10 |
| rule #1 is "deal locally" | craigslist.org/about/ ("Avoiding Scams & Fraud rule #1 is "deal locally"") | 2026-12-10 |
| "craigslist charitable", "craig newmark philanthropies", 🌎🐮🐷🐔🐟 | home page | 2026-12-10 |
| © 2026 craigslist | home page footer | 2026-12-10 |
| Logo face Times New Roman, colour #551A8B, peace glyph U+ED00 of the site's embedded icomoon font | homePage CSS on craigslist.org/static | 2026-12-10 |
| Body face stack "Open Sans", Helvetica, Arial, sans-serif | computed style of the live page | 2026-12-10 |

No numbers of listings or users appear on the page; the live page has none and I have none.

## 2. The idea

The one fact true here and of no rival: the page is one region's board, scoped to a place with its own subarea codes, and the owner's rule #1 is "deal locally". Marketplaces that rival it start from you or from a feed, not from a named place with its neighbours around it.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Deal locally → the page reads from here outward: this region's board in the middle, elsewhere at the edges | layout | "The bay area's board sits in the middle; every other place is in the margin, nearest first." | No: Facebook Marketplace and eBay have no "here" with neighbours | 9 (table: the board; button: post to this area; quotation: rule #1 as the closing line; number: the calendar; empty state: past days dead; picture: none, by rule; break: distance; footer: the world ring; phone: here first, elsewhere after; last screen: the outermost ring answering "SF bay area". Price: none on this page) |
| B. One board holds the whole region → every category on one sheet, words only, edge to edge | material | "Everything the bay area trades, on one sheet of words." | Half: any link directory could say it | 6 (middle frame failed: forums, nearby and world fell into one texture with no reason to stop) |
| C. Rule #1 is deal locally → every link narrows to a place: choosing sfc rescopes the whole board | behaviour | "Pick your corner of the bay and the whole board follows you." | No | 7, but it adds a function the site does not have on this page and needs scripting to mean anything; it is a product change, not a page |

Two-frame sketches made for: A and B (design-soul-3/sketches/A-open, A-mid, B-open, B-mid; .html and .png).
Chosen, and what it did with the middle frame: A. Its middle frame is the forums block, the dullest content (54 one-word links). Under A the forums stay inside the board column and the next thing down the page is elsewhere (nearby cl, the world), so the scroll still means something: you are walking out from the bay. Under B the same frame was one undifferentiated sheet. A also matches the old page's own structure (white board, grey margins), so it serves the restraint job: the idea was already there and the work is to make it legible. The "ring" labels in the sketch were scaffolding; they do not go on the page. Distance and ground say it.

## 3. The rules

- Shape: the column of lowercase words. No boxes, no bands, no hairline per row; a group is a head and its words, held by distance.
- Behaviour: things sit at the distance they are from you. Here (the region, today, the board) in the white middle; elsewhere (nearby, other states, the world, help pages) on the grey margin, in smaller, quieter type.
- Limit: two families only (Times New Roman for the name and the region, the Open Sans stack for everything else); two link colours from the old page (blue, purple) plus the old green for "post an ad"; no pictures, no icons beyond the owner's emoji, no shadows, no radius above 3 px, no motion.
- Signal: purple #551A8B means "here": the place you are (SF bay area), the day you are in (today), the link you have been to (visited), and keyboard focus. Nothing else is purple.
- Voice: the owner's, unchanged, lowercase and abbreviated. "rule #1 is "deal locally"".
- The one place the rules break: today in the calendar. It is the only filled shape on the page, the only white-on-purple, the only box. It is "here" at its most exact.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the name, then "SF bay area" with its six subarea codes, the whole board, the margins with elsewhere; nothing to scroll for |
| Section headings | group heads: emoji, bold lowercase word, 2 px closer to their own list than to anything else |
| Break between sections | distance: a group ends with a gap five times its line gap; no rule, no band |
| List or table row | one lowercase word, link blue, line height 1.55, no underline until hover |
| Buttons and links | blue; underline on hover; focus is a purple outline ("you are here"); visited purple |
| Numbers and data | the calendar: past days grey and dead, today purple and filled, coming days blue |
| Pictures | none. Emoji are the owner's and stay where they were |
| Quotations and proof | one: rule #1 is "deal locally", set at the end beside the safety links, the page's closing line |
| Footer | the world: us cities to cl worldwide, then © 2026 craigslist and the legal links, then the unofficial line |
| Phone layout | header with name and "SF bay area"; search; group tabs on the left, the open group on the right; then the margins stacked below, nearest first |
| Last screen | "deal locally" answers "SF bay area": the first frame names the place, the last tells you to stay in it |

## 4. The score (list page)

### The row

One category link: a lowercase word at 15 px on desktop, 17 px on the phone (body size, up from 14), link blue #0000cc on white, line height 1.55 (23 px). No underline at rest, underline on hover, purple when visited. The gap to the next row (8 px of leading) is the smallest distance on the page; the gap between the two sub-columns of a group is 24 px; groups are 40 px apart. Eye lands on the left edge of the word, so every word in a column hangs from one left edge. Long names wrap under themselves, not under the column.

### The groups

Nine groups in the old three-column arrangement, read top to bottom:
- col 1: community (2 sub-columns), services (2), discussion forums (3, at 14 px: the densest group, the one change of density on the board)
- col 2: housing (1), autos (2), for sale (2)
- col 3: jobs (1), gigs (2), resumes (1)

A group starts with its head: emoji, bold word, 15 px, 6 px above its first row, 40 px below the previous group's last row. Space only; no rules inside the board. The board's columns are separated by 40 px of white.

### The opening

The first screen is the whole board, the region name above it and the two grey margins. No headline, no promise. Order of seeing: 1 the purple name top left, 2 "SF bay area" over the board, 3 the board as one field, then the margins.

### The one exception

Today in the event calendar, 10 December: a filled purple square with the number in white, in a calendar whose other days are plain numbers on grey. It is the peak: the most exact "here" on the page, and the only box.

### The ends

Top: the name and "SF bay area / sfc sby eby pen nby scz", the first statement of here.
Bottom: the right margin walks outward (nearby cl → us cities → cl worldwide) and the left margin ends on the safety links and the owner's rule #1 is "deal locally". The page closes on the instruction to stay here. Footer below that: © 2026 craigslist, the legal links, the unofficial line.

First frame and last frame, as a pair: "SF bay area" (where you are) / "deal locally" (stay there).

### Tempo

The board carries its own tempo through content: single columns (housing, jobs) against double (community, services, autos, for sale, gigs) against triple at a smaller size (forums). Margins are grey and quieter (14 px, muted ink); the board is white and full. One ground change on each side, and it is the idea.

### Space

Grid: container 1320 px centred (1240 in the first build; widened in step 6) (the old page was 960 px with cramped two-up columns that truncated "missed connections" against "lost + found"). Three tracks: left margin 232 px, board 1fr (about 860 px), right margin 188 px. Vertical lines everything hangs from: the left margin's inner edge, the board's three column edges, the right margin's inner edge.
Distance tiers: inside a unit 8 px (row leading) and 6 px (head to list) / between units 40 px (group to group, column to column) / between regions 0 px of gap but a change of ground (white board to grey margin), padded 28 px inside each margin.
Type stance: one size (15 px) for the board, 14 px for margins and forums, 16 px bold for heads; the name at 34 px and the region at 28 px in Times are the only display type. Calm.
First screen: figure is the board as one field of blue words. Emptiness: the white under the shorter columns (housing, jobs) and the long grey of the right margin below its lists. Order: name, region, board, margins.

### Pictures

None. Medium: type only. The owner's emoji are carried where they were. Declined generating anything: the subject is a list of words and nothing a picture could add would be evidence.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | The board is one field; the darkest single mark is today's square in the calendar, then the name. 7 type sizes (13 to 34). | Two frames: dense board, then the white ending with "deal locally". "missed connections", "motorcycle parts", "computer parts" wrapped in their sub-columns; the phone group heads sat out of line with their words (a hanging indent leaking into inline-blocks). | Container 1240 to 1320 px, column ratios changed, hanging indent removed, sizes cut to four (14, 15, 28, 34): post an ad, heads, weekday letters and small labels moved onto 14 or 15. |
| 2 | Same: one field, today's square reads first, the purple name second. Largest quiet rectangle 0.05, consolidation 0.10: far under the "composed" range, as expected for a list page that fills its first screen edge to edge with one mass (space.md, the second honest way to be bold). The quiet is the white under the short columns and the grey under the far margin. | Unchanged in shape: frame 1 dense, frame 2 open with the closing line. Density range 0.25. | Hallmark lint fixes: field borders to #767676 (3:1), 44 px search field, untracked emoji line, :active and :disabled states, breakpoint for the tab layout moved from 760 to 900 px so the 768 px tablet does not crush the board, middle widths narrowed to keep names on one line. |
| 3 | Same. | Same. Phone full page checked by hand: header, tabs with jobs open, then calendar, help, nearby cl, the world, the closing line. | Nearby cl on the phone set in two columns to halve its length. |

Self-check (not fresh eyes; questions 2, 3, 6 and 7 of critique.md, read cold from the strip and squint):
- Reach: frame 1 is entirely the board between its margins; frame 2 is the far end of the margins and the closing line. Nothing on either frame could be lifted onto another site.
- Figure: the board is the mass; the one figure inside it is today's purple square. Frame 2: the closing line, alone in white.
- Tempo: two frames, dense then open. No turn, by design (list page). The exception is in frame 1, not between half and three quarters down; on a 1.5-screen index that is where it has to be.
- Ending: "SF bay area" in purple Times at top left of the board; "rule #1 is "deal locally"" in the same face, colour and left edge at the bottom. They pair.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | not run, packet ready | | | |
