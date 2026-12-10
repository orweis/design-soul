# Score: craigslist, SF bay area home page

Opens with: the content itself (the full directory of categories), with a working tool (search) in the first screen
Body: list
Scope: restraint job
Copy: fixed as the owner wrote it (every label, abbreviation and emoji carried verbatim; the only words I add are the footer disclaimer and accessible names)

## 1. Look

`design-soul-4/before-*` captured 10 Dec 2026. Readings: 1.3 screens, one mass, 1 type family (open sans), 20 lists with a rule on every row (211 ruled rows), 3 boxes in the first two screens, left edges 2 per screen. The squint is one grey block with a lighter left rail. Phone: a 45 px header, search, then a two-column tab picker (group names on a grey left column, "jobs" open by default, its links on the right), and a faint vertical "craigslist" wordmark behind.

### Material (ten facts, no adjectives)

1. The home page is the whole board: 8 named groups of category links plus resumes, about 190 links, every one a plain text link to a search (`/search/area/sfbay?cat=apa`).
2. Groups and counts as served on 10 Dec: community 16, services 21, discussion forums 51, housing 12, autos 12, for sale 33, jobs 31, gigs 8, resumes (a single link).
3. Each group heading carries an emoji: 🌈 community, 🛠 services, ☕ discussion forums, 🏠 housing, 🚗 autos, 📚 for sale, 🌞 jobs, 🌛 gigs, 📎 resumes.
4. The region is "SF bay area", split into six subareas written as three-letter codes: sfc, sby, eby, pen, nby, scz (titles: san francisco, south bay, east bay, peninsula, north bay, santa cruz).
5. The left rail holds: the wordmark, "post an ad" in green, "search craigslist", an "event calendar" month grid whose dates each link to that day's events, with today (10) on a pale yellow (#ffc) square and past days greyed.
6. The left rail also holds help, faq, abuse, legal / avoid scams & fraud / personal safety tips, then about craigslist / best-of-craigslist / craigslist is hiring / what's new / system status, then craigslist charitable (with 🌎🐮🐷🐔🐟) and craig newmark philanthropies.
7. The right rail holds a language select (15 languages, english selected), "nearby cl" with 18 nearby sites (bakersfield ... yuba-sutter), then us cities, us states, ca cities, ca provs, cl worldwide.
8. Links are #00E blue; visited links #800080 purple; "post an ad" #090 green; the wordmark is "craigslist" in Times New Roman, #551A8B, preceded by a peace-sign glyph from the site's own icon font.
9. The header strip has faves (star), post, acct.
10. Footer: help, safety, privacy, terms, about, app, sitemap, "© 2026 craigslist". The about page says of scams: rule #1 is "deal locally".

Native object: the category link, a lower-case plain blue word or two that opens a search ("rooms / shared", "free", "missed connections").
Its states: unvisited blue, visited purple, hovered; the calendar date: past (grey, no link), today (yellow), future (link).
The sentence only they say: "rants & raves", "missed connections", "rofo", "haiku", "dying" as forum names; "rule #1 is 'deal locally'".

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The whole board on one page, every category one click away | carry, exactly; no category hidden behind a menu on desktop |
| Three-rail layout: tools left, directory centre, places right | carry, same places |
| Wordmark: "craigslist" in Times, #551A8B, with the peace glyph | carry, set in type with the site's own icon font file for the glyph (real file, `after4/assets/cl-icons.ttf`) |
| "post an ad" in green, top of left rail | carry, same place |
| search craigslist (left rail) | **amplify**: the one exception (see 3) |
| event calendar with today on yellow, past days grey | carry, same grid, same yellow |
| emoji on each group heading | carry (owner's own; Hallmark floor 11 overridden, see 5) |
| lower-case labels, slashes and plus signs ("cell / mobile", "farm + garden") | carry verbatim |
| subarea codes sfc sby eby pen nby scz | carry, codes as written, full names as titles |
| faves, post, acct | carry, header right |
| language select | carry, top of right rail |
| nearby cl and the five place links | carry |
| help, safety and about links, charitable, craig newmark philanthropies | carry, left rail, with the dead gaps between them closed |
| blue links, purple visited | carry |
| footer links and © line | carry |
| density: the board in about one and a third screens | carry; spacing may grow only where it costs no more than a quarter screen |
| grey rails (#eee) and grey group header bands | rails carry (lighter); the header bands retire, replaced by the heading set closer to its list with a larger gap above it |
| hairline under every link row | retire, replaced by row pitch and group distance (rows on an even pitch are already rows) |
| phone: tab picker, one group at a time, jobs open | carry, rebuilt as radio tabs that work without script |

Working controls in the old first screen, to tick off after the build: post an ad, search, event calendar (link and 35 dates), help links (3), about links (5), charitable (2), SF bay area, 6 subareas, faves, post, acct, language select, all category links, nearby (18), us cities, us states, ca cities, ca provs, cl worldwide.

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Every category label, href and group order | live DOM of sfbay.craigslist.org (Playwright) | 10 Dec 2026 |
| Subarea codes and titles | home page HTML `/subarea/sfc title="san francisco"` etc. | 10 Dec 2026 |
| Calendar: 6 to 9 Dec shown as past, 10 is today, through 9 Jan; date links `?cat=eee&sale_date=YYYY-MM-DD` | home page HTML; before capture | 10 Dec 2026 |
| Colours #00E, #800080, #090, #551A8B, #ffc, #eee; Open Sans; Times New Roman wordmark | homePage css | 10 Dec 2026 |
| Peace glyph `\ed00` in the site's icomoon font | homePage css (embedded font) | 10 Dec 2026 |
| 15 language options, english selected | home page HTML | 10 Dec 2026 |
| Footer links and "© 2026 craigslist" | live DOM | 10 Dec 2026 |
| "rule #1 is 'deal locally'" | craigslist.org/about/ | 10 Dec 2026 |

Not on the True list, so not on the page: any posting count, any user count, any listing.

## 2. The idea

The one fact true here and of no rival: the whole bay area board, every kind of thing people trade, seek or talk about, is on one page as plain words that are links. Marketplace, OfferUp and Nextdoor open on a feed of pictures; craigslist opens on its index.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The board is its index → every category a bare link, grouped by distance alone; search the one box | material | "It's still the list of every category, but the lists breathe and the search box is the one thing that's big." | No: rivals have no index to show | 9 (table: the groups; button: post in green, search the only box; quotation: none, n/a; number: calendar dates; empty state: resumes, a heading with no list; picture: none, the index is the view; break: distance; footer: one line of links; phone: tab picker; last screen: forums wall then footer) |
| B. One region, one sheet → the board set as a newspaper classified index, six flowing columns, today's date in the masthead | layout | "It's craigslist laid out like the classifieds page of a paper." | Partly: any classifieds site could wear a newspaper index; a borrowed look | 7 |
| C. Links go purple once you have been → the page keeps your trail; visited is the only state | behaviour | "Every category you've opened turns purple, so the page is your own map." | No, but it is a browser default, not a page | 5 (says nothing of space, phone, footer, groups) |

This skill's habits the chosen idea uses: "no pictures at all". The subject's reason: the craigslist home page has never had a picture; its visitors come for the index, and the old page's only images are its owner's emoji, which are kept. Not used: mono, left line with dots, dark cut, giant word, struck list.

Two-frame sketches made for: A and B (`sketches/A-open.png`, `A-mid.png`, `B-open.png`, `B-mid.png`). Middle frame: the discussion forums wall (51 one-word links), the least promising block on the page.

Chosen, and what it did with the middle frame: A. In A's middle frame the 51 forum names sit as a calm five-column block under one heading, readable as a group by distance, with gigs beside it; it is the same page, easier to scan. B's first frame is striking (the whole board in one screen) but it moves the rails, loses the calendar and nearby sites from their places, and its middle frame is the same as its first: the page has no middle at all, and the newspaper masthead is a look borrowed from the category. A also passes the restraint test: "same place, easier to use."

Hallmark's Spent list, read before the rules: "a pale ground with one timid accent", "a hue picked for the category", "middle-dot strings". The page is pale with blue links because that is craigslist's own and has been for decades (Keep list wins). I do not use middle-dot strings; subareas are separated by space.

## 3. The rules

- Shape: the bare link in a column, pitched evenly; groups made by distance, never by a box or a rule.
- Behaviour: every word is a door: links underline on hover and focus and go purple once visited; nothing else moves.
- Limit: Open Sans for everything, Times only for the wordmark; no boxes, bands, cards, shadows or rules on rows; no icons except the owner's emoji; no pictures; no new words.
- Signal (colour and its one meaning): green #090 means "put something on the board" (post an ad, post). Link blue and visited purple are conventions kept in their own territory; the calendar's yellow means today and is the owner's.
- Voice, with one sentence in it: the owner's own lower-case labels, unedited; the one line I add is in the same register: "unofficial design concept. not affiliated with craigslist."
- The one place the rules break: the search field. It is the only box on the page, a full rail wide and twice the old height, with a 2 px wordmark-purple border, set directly under the wordmark. The rule that picks it: it is the control a visitor uses before any link.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the whole directory's top half, in three columns, with the left rail tools and right rail places; nothing introduces it |
| Navigation and its smallest control | the subarea codes are bare links spaced like category links; faves/post/acct are words, post in green |
| Where-you-are marker (long pages) | not needed at 1.5 screens; the "SF bay area" crumb heads the centre column |
| Section headings | the group name as a bold link with its emoji, 8 px above its list and 36 px below the last group |
| Break between sections | distance only (36 px between groups, 8 px heading to list, 0 between rows beyond line pitch) |
| List or table row | one link per line at a 24 px pitch, no rule |
| Buttons and links | there are no buttons except the search's submit (the field itself) and the language select; links underline on hover/focus with a 2 px focus outline |
| Numbers and data | the calendar's dates, a grid of bare numbers: past grey, today yellow, future links |
| Pictures | none; the index is the view of the thing (see "What the visitor is shown") |
| Quotations and proof | none on the old page; none added |
| Footer | one line of bare links as on the old page, then the © line and the disclaimer |
| Phone layout | header one row (glyph, SF bay area, post, acct); search full width; the tab picker: group names left, the open group's links right, jobs open |
| Last screen | the forums wall and for sale's tail, then the footer line |

## 4. The score

Kind of page: a list. Section 6 of the score reference applies; there is no story, turn or silent beat.

### For a list page, in place of the story and the beats

The row: one lower-case link, 15 px Open Sans, 24 px pitch, no rule. The eye lands on the first word. Gap to the next row is the line pitch only. Two-column groups (community, services, autos, for sale) pair rows side by side with a 24 px gutter.
The groups: 36 px between groups against 0 extra between rows (ratio 36:24 pitch, and 8 px between heading and its first row); a group starts with its emoji and bold name, which is itself a link to the whole group. No band, no box.
The opening: real navigation, as before: wordmark, post, search, calendar in the left rail; community, housing, jobs at the top of the three centre columns; nearby cl on the right.
The one exception, and the rule that picks it: the search field, the control used before any link: full rail width (250 px), 48 px tall, 17 px text, 2 px #551A8B border. It is the only box on the page.
The ends: the page starts with the wordmark and the region and ends with the old footer line of links, the © line and the disclaimer. Nothing is added below the directory.

Source sections cut or merged, and why: none cut. The grey group header bands are retired (replaced by distance). The dead gaps in the left rail between calendar, help and about are closed to the group gap.

Reference blocks: the discussion forums wall (51 names) is carried as a calm multi-column block in the centre, as before; nearby cl carried as a list in the right rail.

### Space

First-screen studies made (three arrangements), and the one chosen: see section 5.
Grid: content capped at 1240 px and centred: left rail 250, centre 3 columns, right rail 170. Vertical lines: left rail edge, centre column edge (directory and crumb), right rail edge.
Distance tiers: 8 px heading to list / 24 px row pitch / 36 px between groups / 48 px between rail blocks.
Type stance: one size (15 px for every link and heading; headings bold), with the wordmark the only large type (34 px Times) and the search field at 17 px.
First screen: figure is the directory mass in the centre (as before); the emptiness is the left rail's lower half and the space above the wordmark row... order of seeing: wordmark and search, then the community/housing/jobs columns, then the calendar.

### What the visitor is shown

The one picture only this subject could have: none. The page is better without one because craigslist's home page is the index of its own board and has never shown a listing or a photograph; a picture would be the first thing on it that is not a door. Its view of the thing is the directory itself, shown whole.
Real views of the thing itself, and where each sits: the full category directory, first screen onwards.
Proof marks kept (logos, badges, faces), as real files: none on the old page. The wordmark's peace glyph from the site's own font file.
Medium and line: n/a (no made pictures).
Palette: n/a.
Crop and frame: n/a.
Never in them: n/a.
