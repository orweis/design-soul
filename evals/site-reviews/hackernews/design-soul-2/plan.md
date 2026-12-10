# Plan (round 2)

Restraint. The plan is HN's current front page rebuilt from the 9 Dec 2026 capture on HN's own geometry, with the short list in `intent.md`. No new rows, sections, claims or visible words.

## Storyboard (an app surface: rows are regions on the critical path)
| # | Question the reader has now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Am I on HN; where can I go? | the orange bar: Y mark, Hacker News, new · past · comments · ask · show · jobs · submit; login | real nav | one full-width bar | loud (the only loud thing) | what is on today |
| 2 | What has moved since I last looked? | stories 1–30 in rank order; read ones gray | 30 real stories as captured | single column, two lines per row, 34 px pitch | quiet, dense | which to open |
| 3 | Is this one worth a vote? | the triangle; it warms to orange when reached for | HN's own triangle | a 10 px control with a 40×24 (phone 44×28) hit area | silent until touched | the vote |
| 4 | Is the discussion worth it? | comment count, linked | real counts; "discuss" at 0 (row 24) | inline link | quiet | thread |
| 5 | Is there more? | More | `?p=2` | one link | quiet | page 2 |
| 6 | Rules, API, search | orange rule; Guidelines … Contact; Search | real footer | centred row and form | quiet | — |

Ending: the orange rule returns the bar's colour, as today.

## Copy
All visible copy is HN's own as captured 9 Dec 2026. Unchanged from round 1's list of invisible additions: skip link "Skip to stories" (on focus only), vote links named "upvote: <title>", "Search:" as the label, landmark names "Sections"/"Stories". New in round 2: the Y mark's accessible name moves from `<img alt>` to `aria-label="Hacker News"` on the inlined SVG.

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `after2/assets/y18.svg` | downloaded from news.ycombinator.com as served (round 1) | inlined in the bar unchanged (so it cannot fail to load); favicon |
| `after2/assets/triangle.svg` | as served | used as a CSS mask (data URI of the same file) so its colour can carry contrast and the hover mark |
| Generated images | none (refused; `character.md`) | — |

## States and ordinary places
Unread/read (visited gray `#707070`); hover (subtext/domain underline as HN; triangle orange); focus (2px outline; inside the vote cell, never over rank or title; triangle orange); 0 comments "discuss"; Ask HN row without domain; long domain and long name wrap at 320; dark preference; print; images blocked (mark inline, triangle data URI: nothing breaks).
**Ordinary place for the deep check:** the vote triangle under hover/focus, and the footer row.

## Motion
None. The triangle's colour change is instant (no transition), so reduced motion needs no fallback.

## Builder route
Impeccable 4.13.1, Operate mode, refinement of an established world ("Refinement preserves; redesign replaces"). No concept-seed roll: stage 4 widened in pixels and chose restraint. `craft-floor.md` read before the edit. Detector run once on the built file. Geometry verified against a pixel-exact replica of HN's own table markup and `news.css` (`work/replica.html`, 0 differing pixels against `before/`).
