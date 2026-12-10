# Review: read back, harden, finish

All roles below were done by the lead in sequence because no Agent/Task tool was available. Each is labelled self-review. The blind read-back is the step most damaged by this: the "reader" wrote the brief, the soul statement and the page.

## First-screen gate (stage 6, self-review, on `after/after-desktop-fold.png`, `after-mobile-fold.png`)
| Check | Result |
| --- | --- |
| Five-second read: what, who, next | Pass (self): a ranked list of tech links with votes and comment counts; for people who read HN; next: open a story or its comments. |
| Swap test, name covered | Pass (self): the orange bar, `#f6f6ef` ground, triangle and gray second line are HN's alone among the reachable cohort. Unverified against unreachable rivals (Lobsters et al.). |
| Idea visible, leads on | Pass: story 1 is the first thing under the bar; the list continues to `More`. |
| Headline, sentence, action visible at 1280×800 and 390 | N/A as written (no headline exists, by decision). Nav, story 1 and its links are in the first screen at both widths. |
| Not the generated baseline | Pass: no cards, thumbnails, avatars, pills or web font. |

## Builder records (Impeccable 4.13.1)
- `impeccable context`: `NO_PRODUCT_MD`, `PRODUCT_INIT_REQUIRED` (for new builds), `MANUAL_DETECTOR_REQUIRED`. Init's interview could not run (no question tool, no person); `PRODUCT.md` written from `soul.md` with every line marked observed or inferred. Route: refinement of an established world, so no `concept-seed` roll, no direction contract, no DESIGN.md rewrite.
- `craft-floor.md` read before the edit.
- `impeccable detect --json after/index.html`, run 1: 235 warnings (216 `undersized-ui-text`, 18 `tight-leading`, 1 `cramped-padding`). Mechanical fixes applied: title and rank line-height 1.25 → 1.3; phone domain 8pt → 11px. Run 2 (the one that counts): **217 warnings**: 216 `undersized-ui-text` (150 at 9.33px = the 7pt subtext line, 66 at 10.67px = 8pt domain and footer links, all at desktop width), 1 `cramped-padding` (the bar and footer rule run flush to the page edge, as HN's do). Both passed to the reviewer as incumbent identity. Run 3, after the task-walk fixes (min-width, subtext wrap, phone padding): unchanged, 217 warnings of the same two kinds.
- **Finish reviewer:** run inline from `reference/degraded/finish-reviewer.md` (no subagent capability; disclosed). Inputs: request, `PRODUCT.md`, `after/index.html`, `.impeccable/review/desktop.png` and `mobile.png`, detector findings, craft floor. No direction contract (refinement path), no comp, no QUALITY BAR card (no world was rolled). Returned:

```
missing inputs: direction contract, QUALITY BAR card, comp (none exist on a refinement of an established world; reviewed against the incumbent capture in before/ instead)
disposition: ship
persistence: pass. PRODUCT.md present (inferred lines labelled). No DESIGN.md; refinement of incumbent, not a new world, so no documenter run owed. No .impeccable/mocks.
fidelity (against incumbent before/ captures): bar, mark, nav order, login: match. Row anatomy (rank, triangle, title, domain, subtext): match. Ground #f6f6ef: match. Secondary gray #828282→#6b6b6b: adaptation, cites accessibility need (3.54:1 → 4.91:1). Vote hit area: adaptation, cites WCAG 2.2 target size; visible triangle unchanged. Footer rule, links, search: match; search label: adaptation, accessibility. Dark rendering: added, cited in intent card as the sanctioned exception, only under prefers-color-scheme. Row spacing desktop ~34px both: match. Nothing missing or contradicted.
ceiling: reached for an Operate refinement; no world devices exist to use.
material_fixes: none. Detector undersized-ui-text (desktop 7pt/8pt) is the incumbent type scale, preserved under "Refinement preserves"; it is a legibility debt the owner should decide, not a defect introduced by this build.
keep: one size for every title; orange only in the bar and footer rule.
```
The reviewer is the lead in a fresh pass, not a fresh context. Its `ship` is self-review and is reported as such.

## Blind reader (self-review; NOT blind)
Masked renders: `review/masked-desktop-fold.png`, `masked-desktop-full.png`, `masked-mobile-fold.png` (wordmark replaced by `[SITE]`, Y mark replaced by a gray square). Masking is incomplete: story titles contain "Show HN" and "Ask HN", and the orange bar is left because it is the asset under test. Name list (shuffled): Lobsters, arXiv, Techmeme, Hacker News, Slashdot, SQLite, Berkshire Hathaway.

First pass:
1. "A ranked list of links to technology and science articles with points and comment counts, for programmers and tech readers who check it often; I'd open a story or its comments."
2. Hacker News. Told by: the orange bar with lowercase pipe-separated `new | past | comments | ask | show | jobs | submit`; the gray triangle; "Show HN"/"Ask HN" in titles (a leak in the mask).
3. Believes: the links should speak for themselves, nothing promoted. Left out: images, thumbnails, avatars, sign-up prompt, any description of what the site is.
4. Eye: orange bar → story 1 title → the column of rank numbers. Right order for a returning reader.
5. Remember: the orange bar and how much fits on one screen.
6. Habit or machine: nothing looks generated; desktop secondary text is very small. No doubted facts.

Second pass (with `intent.md`):
7. Idea in the first screen: story 1 is set the same as story 30. Ordinary place (lead's choice, footer): the orange rule closes the page and the links are plain; consistent. Reader's choice, row 24 "discuss": kept as found.
8. Never list: no thumbnails/avatars/cards (every row): found. No title larger/bolder/coloured: found. No orange beyond bar and rule: found (points are gray). No new visible copy: found (skip link only on focus). No web font: found (no font requests).
9. Sanctioned exception: the dark rendering (`review/walk-dark-1440.png`). Mistakes: none seen.
10. What the old one did better: nothing visible; the change is so small that a returning reader would likely not notice the gray darkening. That is the intended result, and also the reason this read-back proves little.

**Verdict: picked Hacker News, correct. Worthless as evidence of particularity: the reader is the author and the mask leaks.**

## Task walk (self-review, real browser: Playwright Chromium; script `scratchpad`, log `review/walk-log.txt`)
Task, in the visitor's words: "See what's new on HN and open the discussion of something interesting."
| Where | What happened | Should have | Disposition / recheck |
| --- | --- | --- | --- |
| 390, touch, vote arrows | Probe grid 25×35 px around each of the first five arrows: 35/35 hits each | ≥24×24 target | pass |
| 320–1280 widths | Run 1: horizontal scroll at 751–800 px (scrollWidth 805 at 751) from HN's `min-width: 796px` | none | fixed: `min-width: min(796px, 100%)`; recheck 751/760/800 → no scroll |
| 320, longest plausible label | Run 1: 389px scrollWidth from an unbroken username in the subtext | wrap | fixed: `overflow-wrap: anywhere` on subtext; recheck 320/320 |
| 320, right edge | "155 comments" touched the viewport edge | inset | fixed: 6px right padding on phones; recaptured |
| Keyboard, desktop | Tab order: skip link → mark → Hacker News → new → past → comments → ask → show …; each focus shows a 2px solid ring (`walk-focus-skip.png`, `walk-focus-story.png`) | visible focus | pass |
| Skip link | Tab, Enter, Tab lands on "upvote: The internet needs new locks…" | first story | pass (run 1 test script was wrong; corrected and rerun) |
| Reduced motion | `document.getAnimations()` = 0 | no motion | pass |
| 200% zoom (1280 at 2×, `walk-zoom200.png`) | phone layout, no overflow | readable | pass |
| Images blocked (`walk-noimg.png`) | Y mark shows a broken-image glyph in its 18px box; vote arrows disappear (same as HN today) | alt or graceful | open, minor: recorded, not fixed |
| Dark preference (`walk-dark-1440.png`, `walk-dark-390.png`) | same page, bar kept; secondary 6.52:1, titles 13.52:1 | readable | pass |
| Print (`walk-print.png`) | bar/nav/votes/search hidden, list prints | list only | pass |
| Console | no errors, no failed requests | none | pass |
| Links | 199 hrefs: 165 to news.ycombinator.com (item, user, from, vote, nav, footer), 30 story URLs as read from HN's HTML on 9 Dec, github.com ×2, ycombinator.com ×2, mailto ×1, search form to hn.algolia.com. Links were not followed (most outbound hosts are blocked here). | each works | **not run** beyond checking that every href is absolute and well formed |

## Sorting
1. Broken or invented fact: none found. All 30 rows trace to `before/before-text.txt`; hrefs and ids trace to HN's HTML (matched by title, user agrees for all 30).
2. Blocked task: none after fixes.
3. Failed read-back: none recorded, but the read-back was not blind (see above).
4. Craft: broken-image glyph when the mark is blocked (open). Desktop 7pt/8pt text below Impeccable's 11px floor (kept deliberately; owner decision).
5. Preference: none acted on.

Send-backs used: 0 of 2 (fixes were within the walk, not a gate send-back).

## Detail pass (lead, `finish.md`)
- Words: no headings to read; all copy is HN's. Straight apostrophes kept as HN prints them in titles ("Don't"), because titles are submitted text and are carried as found.
- Type: one face, two sizes per row as before; numerals in Verdana are tabular by default.
- Alignment: rank right-aligned against the triangle; titles share one left edge; `More` aligns to titles.
- States: hover underline on subtext/footer links; focus ring; visited gray; no disabled or error states on this page.
- Edges: title "Hacker News", favicon `y18.svg`, RSS alternate link, selection colour themed (`#ffd2b3` light, `#7a3a12` dark), print stylesheet. No share card (HN has none; not added).
- Ordinary place: footer unchanged except label and gray; the world is absent there as intended.

## Not run / limits
- No blind reader in a fresh context. No blind judge in a fresh context. No field scout in a fresh context.
- Direct competitors (Lobsters, Reddit, Slashdot, Techmeme, Tildes) unreachable; only-ness unverified against them.
- No real visitors; any claim that readers prefer this is untested.
- Outbound links not followed.
