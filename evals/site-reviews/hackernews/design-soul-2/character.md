# Character ledger: Hacker News front page (round 2)

Stage 3, `references/character.md`. Inferred run, no owner. Evidence: `../before/` (9 Dec 2026), round 1 captures in `../design-soul/captures/subject/`, HN's live `news.css` read again on 10 Dec (`work/news.css`).

## The signature

HN's equity list (orange bar, Y mark, `#f6f6ef`, Verdana, triangle, gray second line) is round 1's and stays. The signature is what sits above those assets and makes the page feel like somebody's. Three parts:

| # | Signature | Kind | Evidence |
| --- | --- | --- | --- |
| S1 | **Plainness as policy.** Nothing on the list is louder than anything else; every title is the same size and weight; no image anywhere. | a habit of refusal | Guidelines: "Please don't do things to make titles stand out, like using uppercase or exclamation points, or saying how great an article is." `news.css`: one `.title` rule for all rows. |
| S2 | **Density.** About 25 stories on a 1440×900 screen, 14 on a phone; tiny gray second line; rows 34 px apart. The whole day in a glance. | a habit of excess (of information, not of ornament) | `before-desktop-fold.png`: rows 1–25 plus half of 26; `before-mobile-fold.png`: rows 1–14 plus the top of 15. |
| S3 | **Deadpan temperature.** Lowercase pipe-separated chrome, unmaintained-looking tables, a 7pt gray line, no welcome, no voice at all on the front page. It looks as if nobody bothered, and that is why readers trust it. | a temperature | `pagetop`: `new | past | comments | ask | show | jobs | submit`; no heading, no copy, no prompt. |

A texture is also present and folded into S3: the hanging rank numbers (`10.` sticks out left of `9.` on a phone because the column is right-aligned and the page has no margin), the 1px white keyline round the Y mark, the cramped 2px bar padding. These are the marks of a page set by hand in 2007 and left alone.

## Verdicts

| # | Verdict | What it means here | Shows in |
| --- | --- | --- | --- |
| S1 | **Amplify, by protecting.** | The page has more of its plainness than any redesign could give it already. Amplifying it means letting nothing in: no hero, no image, no new visible word, no title treated differently. The one stronger move available is to make the refusal hold in places the original never got to: dark preference, keyboard focus, print. | Every row the same; focus ring is plain black; dark rendering keeps the orange bar and nothing else changes. |
| S2 | **Carry, exactly.** | Same rows per screen at 1440 and 390 as the original, measured, not estimated. Round 1 lost density here (see below). | Row pitch 34 px desktop; the first screen at 390 shows the same rows as `before-mobile-fold.png`. |
| S3 | **Carry.** | The hanging ranks, the keyline, the cramped bar and the lowercase chrome stay as found. Accessibility fixes go in with zero layout shift so they cannot iron the texture out. | Vote hit areas drawn by a pseudo-element outside the flow; gray darkened by the smallest step that passes AA. |

Nothing is retired, so no replacement is owed.

## Did round 1 harm density or the look?

Measured by eye on the fold captures and confirmed against the round 1 stylesheet (`../after/index.html`).

| Where | Before | Round 1 | Harm |
| --- | --- | --- | --- |
| Phone rows in first screen (390×844) | 14 full + title of 15 | 13 full + title of 14 | **Yes, about one row lost (7%).** Cause: `.story { margin-bottom: 8px }` and a 22 px vote column added for target size; HN uses 5 px spacer and an 18 px column. |
| Phone left edge | ranks hang to x=0 (`10.` flush to the edge) | ranks in a 2.2em right-aligned column; titles start ~26 px further right | **Yes, look.** The hanging rank is gone and every title line is shorter, which causes more wraps (rows 4, 6, 11 wrap differently). |
| Desktop rank column | right-aligned to the width of `30.`; `1.` starts at x≈122 | `min-width: 2.2em`, title edge moved ~11 px right | Small. Look only. |
| Desktop rows in first screen | 25 + half of 26 | 25 | Small, ~1 px per row from `line-height: 1.3`. |
| Secondary gray | `#828282` | `#6b6b6b` | Slight. Fixes a real failure (3.54:1). Round 1 chose a value off HN's own ramp; the smallest passing step is `#707070`. |
| Bar | 2 px padding, 12 px line-height | same | none |

Round 1's restraint was right in kind and slightly wrong in execution: its accessibility fixes were paid for with density and the hanging-rank texture, which are part of the signature. Round 2 keeps the fixes and pays for them with nothing visible.

## Spectacle

For an index the spectacle rule reads: "one thing at a scale or of a kind the cohort does not have". HN already has it: the whole day, 25 stories, in one unbroken plain column under a single orange stripe. arXiv's listing shows about 8 entries per screen; the generated baseline card feed shows 6–8. Thirty items at equal weight is the spectacle, and the job is to protect it, not to add a second one.

## The human mark in an ordinary place

The reviewer asked whether one belongs. One does, and only one, because the page has no welcome and no voice to add to:

- **The vote triangle warms to the bar's orange under the pointer and on keyboard focus.** It is the only control a reader uses to change the page, and the only colour HN owns is the bar's. At rest the triangle is HN's gray `#999` exactly as served; nothing changes for a reader who does not reach for it. No title gains emphasis. Stillness elsewhere.

Considered and declined: a line from the guidelines in the footer (new visible copy on a page that has none; it would be the site talking about itself, which it never does); an orange selection colour (already in round 1, kept, but it is a texture not a mark); a custom 404 (not part of the home page; HN's real recovery text "Unknown or expired link." lives on the server).

## Generated pictures

Considered and declined. `character.md` licenses generated pictures to extend a world when the signature is a world. HN's signature is the absence of pictures (S1). Any image in HN's style would be either a picture of the page (a fake screenshot, forbidden) or decoration the guidelines' spirit refuses. Zero generated images is a decision here, not an omission; see `soul.md`, refusal line.
