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
| Density: 30 rows in about 1.3 screens | carry was the aim; the build is 1.9 screens (see Space: the cost of a readable meta line) |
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
- Voice, with one sentence in it: HN's own, lowercase and terse in the chrome, owners' words untouched in the rows: "46 minutes ago · newest here". (Revised after round 1: "Underlined: the newest story on it.", in the key under More.)
- The one place the rules break: the newest row's age, underlined in orange with "newest here". Rule that picks it: the row whose submission timestamp is latest among the 30 (computed in the page from the timestamps; falls back to the marked row with no script). (Revised after round 1: the words are gone; the underline is 3 px and a key under More explains it.)

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | Rank 1 to about rank 17 at desktop: the content is the opening, no headline |
| Navigation and its smallest control | The bar unchanged in words and order; links get a visible focus ring and an underline on hover, so the bar works by keyboard |
| Where-you-are marker (long pages) | The rank numbers are the marker (1 to 30); no added device |
| Section headings | None: HN has none, and adding one would be a new section |
| Break between sections | The orange bar at the top and the orange rule before the footer; nothing between |
| List or table row | The two-line row, meta at 12 px #5f5f57 (from 9.3 px #828282), comments link darker than the rest of the meta as the row's second door |
| Buttons and links | The arrow, 10 px drawn, 32 px hit area (44 on phone); title hover underlines; focus ring 2 px ink, offset 2 px (orange failed 3:1 on its own bar) |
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
- Largest: the title, 14 px black (#000, HN's own), regular weight. Smallest: the meta line, 12 px #5f5f57. Rank 14 px #6b6b62, right-aligned in a 2.2em gutter.
- The eye lands on the title's first word; the domain sits after it in brackets at 12 px, as now.
- Inside the row: title to meta 2 px. Between rows: 11 px. Ratio about 5:1 (HN today: about 2 px / 13 px with smaller type; rows already read as rows; the change is legibility, not grouping).
- Pitch: about 48 px against HN's 34. 18 rows show in the first desktop screen against HN's 25. This is the price of a meta line at 12 px instead of 9.3 px; it breaks my Keep promise of "within 10%" and I record it rather than hide it.

The groups (gap between groups against gap between rows; what starts a group): there are no groups on the front page and I add none. The list is one run of 30; its only boundaries are the bar and the closing rule.

The opening (real entries or real navigation): the real bar, then rank 1 22 px below it.

The one exception, and the rule that picks it: the newest story on the page (latest submission time of the 30). Its age is underlined in orange and followed by "· newest here". On 10 Dec 14:51 UTC that is rank 5, "AlphaFold Kinome", 46 minutes ago. It marks the meta line, never the title, so the guideline holds. A regular scanning "what has moved since I looked" gets the fastest arrival without reading every age. (Revised after round 1: no visible words on the row; key under More.)

The ends: top is orange bar + rank 1; bottom is rank 30 + More + orange rule + footer. The rule at the bottom answers the bar at the top, as on the live page.

Turn, silent beat: none (list page).

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/study-s1|s2|s3` (+ `studies/squints-compared.png`). s1: HN's 85% frame, list hung left, right third empty (consolidation 0.57, quiet rectangle 0.39). s2: a 760 px centred reading column (0.35 / 0.24): space split into two gutters, the bar shrinks to a strip, and the page stops looking like HN. s3: full-width frame with the list pushed to a 22% left margin (0.38 / 0.25): an empty left band that frames nothing. Kept s1: one mass, one quiet shape, and it is HN's own frame.
Grid: one frame, 85% of the window, centred (HN's own). Inside it three verticals: rank right edge (gutter 2.2em), arrow column, title/meta left edge. Footer centred (HN's own formal moment).
Distance tiers (inside a unit / between units / between sections): 2 px (title to meta) / 11 px (row to row) / 22 px (bar to list, list to More, More to rule). Phone: 2 / 10 / 14.
Type stance (one size / two far apart / calm headline) and the sizes: one size with weight and tone doing the work: 14 px for titles, rank and nav (HN: 13.3); 12 px for meta, domain and footer (HN: 9.3 and 10.7). Bar name in bold. Phone: 15 / 13.
First screen: figure is the column of titles (one mass, left two thirds); the emptiness is the right third of the frame, full height, which the titles face into. Order: bar, rank 1 title, the column. 

### What the visitor is shown

The one picture only this subject could have: none made. HN is better without one: its visitors come for thirty lines of text, the Y is its only mark, and a picture would be the first thing on HN to make one title stand out. Someone could disagree; I hold it.
Real views of the thing itself, and where each sits: the page is the thing itself. The real 30 rows, read live, are the first screen.
Proof marks kept (logos, badges, faces), as real files: the Y (y18.svg) and the arrow (triangle.svg), both downloaded from the site.
Medium and line: none made.
Palette: #ff6600, #f6f6ef, #000, #5f5f57, white.
Crop and frame: n/a.
Never in them: n/a.

## 5. Build

Rough pass (whole page, real headings, blocks at true size): `studies/rough-*`. The strip is two frames of one texture, as a list should be; no dead gaps; one left edge per screen. What moved: on the phone the rank and arrow gutters ate a fifth of the width and "| 37 comments" wrapped with the pipe leading, so the gutter shrank (2.05em + 28 px), the pipe moved to the end of the line before, and the meta parts became unbreakable. Phone type came down from 16 to 15 px because the phone showed ten rows against HN's fifteen. The desktop gap between rows came down from 13 to 11 px for the same reason.

Built from a script (`build.py` in my scratch folder) that writes the 30 real rows from the front-page HTML read at 14:51 UTC. Every href is HN's own (absolute to news.ycombinator.com), so every control works or goes to HN's login.

Builder: Impeccable 4.13.1. The page is an interface people work in, and this is refinement, not redesign; its "Refinement preserves" line is the same instruction as this score's restraint. `impeccable context` loaded the site folder's PRODUCT.md, which an earlier run wrote. I read it as evidence and checked its quotations against the FAQ and guidelines myself. I read its craft floor before the build. Its detector (`impeccable detect --json`) returned `[]`. Hallmark's sloplint was run as the brief's lint.

Lint (Hallmark sloplint --render), three runs: 40 FAIL, 21 REFLEX, 3 WARN. I fixed overflow-x clip, field edge contrast, colour and font literals lifted into tokens, the 11 px note to 12 px, a meta description and an :active state. That gave 19 FAIL, 24 REFLEX, 2 WARN; the new fails were the focus ring under 3:1 on the orange bar and the ground. I changed the ring from orange to ink, giving 3 FAIL, 24 REFLEX, 2 WARN.

| Builder finding | Why the subject wins |
|---|---|
| FAIL 19: en dash "–" in copy | It is in submitters' titles ("Olo – A whole desktop…"), set verbatim. |
| FAIL 20: no Hallmark stamp | Hallmark was the lint, not the builder. |
| FAIL 58 / WARN 58: 296 words on a screen, 634 on the page | The content is the page: 30 real titles. `copy: verbatim`. |
| WARN 77: one section; REFLEX 79: 870 px of nothing after the "hero" | There is no hero; the list starts under the bar. The lint read the bar as a hero. |
| REFLEX 7b: pure #000 and #fff | HN's own ink and its white outside the frame. Kept. |
| REFLEX 24b: spacing off a 4 px scale (2, 6, 10, 18 px…) | The bar's 2 px padding and 18 px Y are HN's own; the rest are tuned to Verdana's line, not a grid. Left. |
| REFLEX 26b: no :disabled | Nothing on the page can be disabled. |
| REFLEX 39b: input 34 px, outside 44–52 | An app control (32–40 by its own text), in a footer; HN's is 17 characters wide. |

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| studies s1 | one grey column under the bar, right third quiet | n/a | chosen |
| rough | same; meta lines now read as a second tone, not a smear | 2 frames, one texture, ending on the orange rule and centred footer | phone gutter, pipe wrap, phone type 16 → 15, row gap 13 → 11 |
| build 1 | unchanged | unchanged | lint fixes (above); focus ring to ink; phone arrow hit area widened to 44 × 44 |
| build 2 (final, `after4/after4-*`) | one figure (the title column), one quiet shape (right third, full height); order: bar, rank 1, the column | 1.9 screens, one texture; the ends pair: orange bar over rank 1, orange rule over the footer | none |

Readings, read as a list page: one left edge per screen; no dead gaps; no sideways scroll at 390; phone header 55 px with all ten links shown. Consolidation 0.59 and centre of mass 0.28 come from the list hanging left in HN's frame.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | restrained (overall 6; better than the old page) | 1. Drop the words "newest here", make the underline heavy enough to survive a squint, and explain it in a key on the as-of line. 2. Win back density (about 22 stories on the desktop fold, 13 on the phone), keeping the larger meta line, and let no line end in a pipe. 3. Calm the footer: search field back to about 150 px at meta-text height, with the as-of line under More at the titles' left edge. | the new row typography: rank on the title's baseline, readable meta, "N comments" darker | all three taken; details below |

Round 1 changes, in the order given (draft captures kept in `design-soul-4/draft/`):
1. **The exception.** The visible words "· newest here" are gone. The underline is now 3 px, solid #ff6600, and skips nothing. A screen-reader-only "(the newest story on this page)" stays on the row. The key sits on the line under More: "Front page as of 14:51 UTC, Thu 10 Dec 2026. Underlined: the newest story on it.", where "Underlined" carries the same orange underline. The end of the list now answers the one mark in the first screen.
2. **Density.** The gap between rows went from 11 to 7 px (phone 10 to 7), title to meta from 2 to 1 px, and title and meta line-height from 1.3/1.35 to 1.22/1.25. The sizes, colours and baseline-aligned rank are unchanged, which protects the row typography. Desktop fold: 18 → 21 full rows (HN: 25; the critic asked for about 22). Phone: 10 → about 12.5 (HN: 15; asked for 13). Page: 1.9 → 1.6 screens. "| N comments" is now one unbreakable unit, so a wrapped line starts with the pipe and never ends on one.
3. **Footer.** The search field went from 300 × 34 to 150 × 22 px, set in 12 px type like the old one; the phone keeps 16 px type and 32 px height so iOS does not zoom. The as-of line moved from the footer to under More, on the titles' left edge. The rank gutter is now set in px so the two share that edge exactly. The footer keeps the links, search and the required "Unofficial design concept. Not affiliated with Hacker News or Y Combinator." line.

Declined: nothing of substance. Two parts were taken only partly. (a) Density stops at 21 rows, not 22: going further means shrinking the meta line, the thing to protect. (b) The phone header stays HN's two-line bar, which the critic did not ask to change.

Look again after revision: strip 1.9 → 1.6 screens, still one texture, which is right for a list; the draft and revised strips differ visibly in length. Squint: one figure (the title column), right third quiet. Consolidation 0.62, quiet rectangle 0.41, one left edge per screen, no dead gaps, no sideways scroll, phone header 55 px with all ten links.

Lint after revision: Hallmark sloplint 3 FAIL / 23 REFLEX / 2 WARN (run once). The same three FAILs as before are overridden (verbatim dashes, no Hallmark stamp, word count of the list). REFLEX 39b now reads input 22 px; it is overridden because the critic asked for the old size, and HN's own field is smaller. Impeccable detect: 20 "tight-leading" warnings, line-height 1.22 on the rows. Overridden: these are mostly one-line link titles in a dense index, HN's own is 12 pt on 10 pt (1.2), and density was the critic's first-order complaint.

Self-check (not evidence, because I made the page), from the strip and squint read cold:
- Reach (q2): every frame is the row. Nothing on the page could be lifted onto another site except the footer link line, which is HN's own.
- Figure (q3): frame 1 is the title column; frame 2 is the column, then the orange rule. No frame has two figures.
- Tempo (q6): no turn, rightly. The exception is visible in frame 1 at rank 5 only if you look for it; at squint size it does not register. That follows the guideline, but it may be too quiet to count as an exception.
- Ending (q7): the bar and the closing rule pair, but the last frame is lighter than the first: half rows, half footer. Same as HN.

## 8. Finish and summary

True / Kept / Readable / Whole, with what was found:
- **True:** every row is the live front page at 14:51 UTC, 10 Dec 2026; the page says so once, in the line under More. The underlined newest story is computed from the rows' own timestamps. No numbers, quotations or pictures were added. The Y and the arrow are HN's files.
- **Kept:** every Keep item is present. Every first-screen link of the old page is present with HN's href: Y, Hacker News, new, past, comments, ask, show, jobs, submit, login, 30 × (arrow, title, domain, user, age, comments), More, 8 footer links, Search. Density is partly kept: after revision, 21 rows in the first screen against 25 (draft: 18).
- **Readable:** meta text 5.9:1 (was 3.5:1), rank 4.95:1, title 19:1. Focus ring 2 px ink on every link and the field. At 390: no sideways scroll; arrow hit area 44 × 44; the meta links (user, age, comments) are about 18 px tall, under 44, as on HN. I did not enlarge them because it would halve the rows on a screen. The phone header is two lines in one 55 px bar (HN's own), not one row; all ten links show. No motion on the page.
- **Whole:** renders from `after4/` with its two SVGs; Verdana is a system face on purpose (HN's own). No scaffolding text. The footer line reads "Front page as of Thu 10 Dec 2026, 14:51 UTC. Unofficial design concept. Not affiliated with Hacker News or Y Combinator." Lint run three times, findings fixed or dismissed above.

The idea in one sentence: HN asks that no title stand out, so every row keeps the same voice and the page only makes the row easier to read and to hit, with one exception: the newest story, its age underlined in orange and explained by a key at the end of the list, never on its title.

Rules: shape = the two-line HN row; behaviour = read rows recede (visited grey); limit = Verdana only, three sizes, no boxes, icons, pictures, sections, web font or dark mode; signal = orange is HN's frame, and in the list marks only the newest story; voice = HN's own, terse ("Underlined: the newest story on it.").

Story: none (list page). Turn: none. Peak / exception: the newest row's age, picked by latest submission time.

Kept, cut or merged, and why: everything kept (bar, Y, nav, login, frame, ground, Verdana, row anatomy, arrow, visited grey, "discuss", More, closing rule, footer, search). Changed: meta line 9.3 → 12 px and #828282 → #5f5f57; title 13.3 → 14 px; row gap; search box widened and given a real edge; focus rings; phone arrow targets. Nothing cut. Nothing added except the orange underline on the newest story's age, its one-line key with the time read, and the unofficial line.

What fresh eyes said, and what changed: round 1 said *restrained*, overall 6, better than the old page. All three changes were taken (see section 7): the exception is now a heavier underline explained by a key under More; density is back to 21 rows on the desktop fold and about 12.5 on the phone; the search field is small again. A second critic has not yet seen the revision.

Made pictures and their prompts: none. Real files: y18.svg, triangle.svg.

Not checked, placeholders, and what I am unsure of:
- Not checked in a screen reader, in Safari or in Firefox. Not checked with HN's logged-in row (hide, flag, favourite links, the orange asterisk on your own posts).
- No job post (no points, no arrow) appeared in this snapshot, and neither did an Ask HN row without a domain. The builder handles a missing domain, but the no-points job row was not exercised.
- Whether regulars would accept 18 rows a screen instead of 25. I think the readable meta line is worth it; a regular may not.
- Whether the newest-story underline is worth its place. It is true and cheap, but it is a new device on a page that has added almost none in years.
- No placeholders on the page.
