# Plan

Restraint. The plan is the current page, rebuilt from the 9 Dec capture as clean markup, with the seven changes in `intent.md`. No new rows, sections or claims.

## Storyboard (an app surface: rows are states and regions on the critical path)
| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Am I on HN; where can I go? | The orange bar: Y mark, **Hacker News**, new · past · comments · ask · show · jobs · submit; login | the real nav | one full-width bar | loud (the only loud thing) | what is on today |
| 2 | What has moved since I last looked? | Stories 1–30 in rank order; read ones are gray | 30 real stories with domain, points, user, age, comments | single-column ordered list, two lines per row | quiet, dense | which one to open |
| 3 | Is the discussion worth it? | Comment count on the second line, linked to the thread | real counts; "discuss" where 0 comments (row 24) | inline link | quiet | open thread or article |
| 4 | Is there more? | `More` | link to `?p=2` | one text link | quiet | page 2 |
| 5 | Where are the rules, the API, how to find something? | Orange rule, then Guidelines | FAQ | Lists | API | Security | Legal | Apply to YC | Contact; Search: [ ] | real footer | centred link row and a form | quiet | — |

Ending: the footer is the end, as today; the orange rule above it closes the page with the same colour that opened it.

## Copy
All copy is HN's own, as captured on 9 December 2026. Headings read alone: there are none; the page has no headings beyond the site name, as today.

Added text, all invisible unless needed (listed for the owner):
- Skip link: "Skip to stories" (visible only on keyboard focus).
- Accessible name of each vote link: "upvote" (HN already uses `title='upvote'` on the arrow).
- Search label: the existing "Search:" text becomes the `<label>`.
- `<h1>`: none added; the "Hacker News" link in the bar stays a link inside `<b>`. (The list gets `aria-label="Stories"`, not visible.)

Welcome / wait / recovery: the page has no loading or error state of its own (server-rendered list). The recovery line for an expired `More` link lives on HN's server and is not reproduced.

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `after/assets/y18.svg` | downloaded from news.ycombinator.com as served | bar mark and favicon |
| `after/assets/triangle.svg` | downloaded as served | vote arrow |
| Generated images | none | — |

## States and ordinary places the idea must reach
- Unread vs read title (`a:visited` gray): kept, darker gray.
- Hover: subtext links underline on hover, as HN does.
- Focus: visible ring everywhere (change 3).
- Story with 0 comments: "discuss" (row 24), as captured.
- Ask HN story with no domain (row 15): no parentheses, as captured.
- Long domain (row 24) and long title at 320 px: wraps.
- Dark preference: same page, dark ground.
- Print: list only.
- Favicon: `y18.svg`.
- **Ordinary place for the deep check:** the footer row, and row 24 ("discuss").

## Motion
None.

## Builder route
Impeccable, Operate mode, as a **refinement of an established world** ("Refinement preserves; redesign replaces"; new-work §1 "Established world: inherit it"; §3 "Extend an existing surface … No concept tournament"). So `concept-seed` is not run and no DESIGN.md world is invented; Design Soul's stage 4 already did the widening and chose restraint. Impeccable references used: `craft-floor.md` (read before the edit), `harden.md`/`adapt.md` concerns via the change list, `impeccable detect` once on the built file, and the finish reviewer run from `reference/degraded/finish-reviewer.md` because there is no subagent tool. PRODUCT.md written at folder root from `soul.md` with inferred answers labelled.
