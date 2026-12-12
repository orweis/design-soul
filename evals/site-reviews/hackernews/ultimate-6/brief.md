# Brief: Hacker News (front page)

Kind of page: **list** (a ranked feed of 30 rows), with a thin story told in the side column and at one break in the list. Plan from `list-pages.md`.

Data: the real front page and page 2, fetched Sat 12 Dec 2026, 18:51 UTC (scratch `snap/p1.json`, `snap/p2.json`). The page is set from that snapshot; every row links to its real item.

## Material (ten facts)
1. The front page is 30 rows; "More" opens rows 31–60. (page)
2. A row is: rank, ▲, title, (site), "N points by user", age, "N comments". (page)
3. "The basic algorithm divides points by a power of the time since a story was submitted." (FAQ)
4. "Other factors affecting rank include user flags, anti-abuse software, software which demotes overheated discussions, account or site weighting, and moderator action." / "You can't derive rank from votes and time alone." (FAQ)
5. "There are no down arrows on stories." (FAQ)
6. On-topic: "anything that gratifies one's intellectual curiosity." Off-topic: "If they'd cover it on TV news, it's probably off-topic." (guidelines)
7. pool: "Links selected for a second chance at the front page." Today #23 sits on the front page with 3 points; #18 was submitted on 8 Dec and shows "3 hours ago". (lists page; snapshot)
8. Today #8 (GPT-6.3 Astra) has 1,682 points, the most on page 1, and sits eighth; #1 has 133 points at 39 minutes. (snapshot)
9. "Why is A ranked below B even though A has more points and is newer?" is the FAQ's own question; today #50 (64 points, 4 h) sits below #20 (59 points, 6 h) and #24 (25 points, 5 h). (FAQ; snapshot)
10. "Y Combinator owns and funds HN. The HN team is editorially independent." "We moderate less, not more, when YC or a YC startup is the topic." (FAQ)
11. Visited links turn grey. Show HN "is for something you've made that other people can play with." (FAQ, showhn)

Native object: **the row, with its ▲.**
Its states: new (1 point, minutes old) → rising → No. 1 → sinking with age → No. 31, off the front page; also visited (grey), second chance.
The sentence only they say: "anything that gratifies one's intellectual curiosity." Runner-up, for the peak: "You can't derive rank from votes and time alone."

## Keep
- Y logo (real `y18.svg`) — carry, same place, white-bordered on orange.
- Orange #ff6600 bar — carry; **amplify** once at the peak (orange as ground).
- Beige #f6f6ef ground, Verdana, black titles, #828282 grey subtext, grey (site) — carry.
- ▲ vote arrow — **amplify**: it becomes the plot mark.
- Density: 30 rows, two lines each; old fold shows ~25 rows desktop, ~14 phone — carry (≥ 19 desktop, ≥ 10 phone).
- Pipe-separated nav and footer — carry.
- First-screen controls: logo, "Hacker News", new, past, comments, ask, show, jobs, submit, login, per-row ▲ / title / site / user / age / comments — tick when built. [x] all built (▲ is a link to the item page, since voting needs login).
- "More", footer links (Guidelines, FAQ, Lists, API, Security, Legal, Apply to YC, Contact), Search box — carry.
- Voice: dry, plain, FAQ question-and-answer — carry.

## True (fact — source)
- All 60 rows (titles, sites, points, users, ages, comments, item ids) — snapshot 12 Dec 2026 18:51 UTC.
- FAQ ranking sentences, karma "No.", "no down arrows", YC independence, pool definition, guidelines lines, Show HN line — newsfaq.html, newsguidelines.html, lists, showhn.html, read 11 Dec 2026.

## Art
HN has no illustration. Its art is the Y mark, the orange bar and the ▲. Pictures: one drawing made from the data (the plot), in code, in Verdana and the brand's colours. No generated pictures (the skill only allows them to extend an illustrated world; there is none).
Opening: Y + orange bar, plot with ▲s. Peak: orange ground, white ▲s (the Y logo's own colouring). Ending: Y + plot, answered.

## Three lines
The one action (old first screen had ~160 exits: 10 in the bar + ~6 per visible row): **read the story at the top of the plot** — the row with the orange ▲. At the ending, that becomes the next story, #31, beside the filled "More".
The alternative / villain: the general news feed — "If they'd cover it on TV news, it's probably off-topic." Villain: the feed ranked to keep you, not to be read.
The problem — external: too much to read, little worth it. internal (as copy): **"Thirty links for curiosity, not for keeping you here."** philosophical: what gets read should be chosen by readers, in the open.

## Idea
Three candidates:
- A (behaviour): stories rise by votes and sink with time → the page plots its own rows on points against age; every ▲ is a link.
- B (layout): the front page is a day passing → rows hang on a 24-hour rule by when they were submitted.
- C (material): the row is the whole interface → one row drawn at full size and annotated, then the list.
Tests: A passes phone ("the front page, with each story also placed on a chart of its votes against its age"), swap (Reddit uses hot ranking too, but not this row, ▲, FAQ, or a published "you can't derive rank..."), ten questions (table=rows, button=▲, quotation=FAQ in margin, number=points as height, empty=page 2 below the line, picture=plot, break=the 30/31 line, footer=pipes, phone=plot strip, last=next 30) 9/10. B fails the middle (rank order lost). C is a poster.
Chosen: **A**, by the middle frame: rows 11–20 carry their ▲ in the margin plot and the side notes; B's middle is a time-sorted list that no regular wants.
Rules —
- shape: the ▲ on a points-against-age field; rows on an even pitch, no boxes.
- behaviour: things sink with time; the plot and the row share one ▲ per story; visited turns grey.
- limit: Verdana only, no cards, icons, shadows, photos; one hairline only at the 30/31 line.
- signal: orange = "read this next" (the top story's ▲; at the end, #31's). The bar stays orange as the brand's own.
- voice: the FAQ's — question, then a plain answer. "How are stories ranked? By points, and by time."

## Signature object
What it is: the front-page plot — every story on pages 1–2 as a ▲ at (age, points), log points, ranks 1–30 lit, 31–60 faint, each ▲ a link.
Opening state (first screen): right column beside rows 1–20; 30 ▲ lit; #1 orange; caption "How are stories ranked?" + the FAQ answer.
Decisive state (peak, ~60%): after row 30, full width on orange ground (the one break): the FAQ's own question "Why is A ranked below B even though A has more points and is newer?" with today's A (#50) and B (#20) joined; answer "You can't derive rank from votes and time alone." + the other factors.
Answered state (ending): first-screen composition again: rows 31–40 left, plot right, now 31–60 lit and 1–30 grey ("read"), #31 orange, filled **More** beside it, "new" link at the plot's origin ("every story starts here, at 1 point").
Sameness check: not text-left/dark-panel (no dark, the panel is the list's own data in brand colours); no painted scene; no serif italic; not centred; not monospace; no left-edge dot line; the turn is a cut to **orange**, not dark, because orange is HN's own ground; no 01/02/03, stat band, three cards, logo strip. The peak is a question, not one enormous word.

## Plan (list-page plan)
| Part | Decision |
|---|---|
| Opening | orange bar; rows 1–20 left (two-line rows, 30px pitch); plot right, 420 px, opening state |
| The row | rank · ▲ · title (site) / subtext. Inside a row 2px, between rows 10px, between groups 64px+ |
| Groups | 1–10, 11–20, 21–30 marked only by space and a small rank-ten numeral in the margin; side notes appear where their objection arises |
| The return | at #8 (most points, eighth) and #23 (3 points, second chance) a small margin plot repeats the field with that one ▲ marked |
| The one exception | the peak band: orange ground, full width, white ▲s |
| Ending | rows 31–40 + plot answered + filled More; then footer |

Objections and published counters (placed where they arise):
1. Is this current? → the ages on every row and the plot's age axis (rung 5, the thing itself). Opening.
2. Is it just popularity? → #8: 1,682 points, eighth; FAQ ranking sentence (rung 5+6). Margin at #8.
3. Who decides — is YC steering it? → pool line at #23; "Y Combinator owns and funds HN. The HN team is editorially independent." (rung 6). Margin at #23.
4. Is it all news? → Show HN line beside the Show HN rows; on-topic line (rung 6). Margin at #12–#16.
5. Is the discussion worth it? → guidelines: "Be kind. Don't be snarky. Converse curiously; don't cross-examine." (rung 6). Margin at #27.
Peak answers the whole: "You can't derive rank from votes and time alone." (rung 7, candour).

Beat table:
| Section | Sentence | Objection | Idea here | Figure | Ground/density | Height | Hand-over |
|---|---|---|---|---|---|---|---|
| Bar + rows 1–20 + plot | opening | current? | plot, opening | plot + rows | beige, dense | 1 | rows continue |
| Rows 11–30 + margin notes | every day | popularity, YC, news, discussion | small plots, one ▲ marked each | the rows | beige, dense | 1.5 | the 30/31 line drops into orange |
| Peak | until finally | "why this order?" | A and B joined, full width | the field | orange, open | 1 | line back to beige |
| Rows 31–40 + plot answered + More | ever since | — | 31–60 lit, #31 orange | plot + More | beige, dense | 1 | footer |
| Footer | — | — | pipes; search | — | beige | 0.3 | — |
Turn and peak are one (short page). Kind: viewpoint/direction — the list read down becomes the field read across.

First and last frames, as a pair: [rows 1–20 | plot, 1–30 lit, #1 orange, "How are stories ranked?"] ↔ [rows 31–40 | plot, 31–60 lit, #31 orange, "And the next thirty." + More].
Reference blocks: footer links carried as pipes; Search carried; no other blocks.

## Pre-build check
1. Idea: the front page also shows itself as a field of its stories' votes against their age, so the order can be seen and every point opened.
2. Signature object: the points-against-age plot; opening 1–30 lit, #1 next; decisive today's A-below-B pair answered by the FAQ; answered 31–60 lit, #31 next.
3. One action: read the next story (orange ▲ / row); last screen: filled "More" right under the orange #31 in the plot column.
4. Internal line: "Thirty links for curiosity, not for keeping you here." — under the plot caption.
5. Middle: popularity → #8 margin plot; YC → #23 margin plot; news-only → Show HN margin; discussion → guidelines margin. Each is the field small with one ▲ marked.
6. First/last: as above, same column split and plot size.
7. Brand art: Y + bar at opening; orange ground with white ▲ (the Y's colouring) at peak; Y beside the answered plot at ending.
8. Unlike a rival's page made the same way: Reddit or Lobsters would plot votes against age too, but only HN publishes "You can't derive rank from votes and time alone", has the pool and the 3-point second chance, and is drawn in Verdana on #f6f6ef with this ▲.

## Status
final (revised once after outside critique)
