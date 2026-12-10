# Review (round 2): build gates, read-back packet, task walk, finish

No subagent tool. Per SKILL.md "Without subagents": the blind judge, blind reader and character check are **not run, packet ready** (`readback/`). Everything else below was done by the lead and is labelled.

## Five-second read from the screenshot alone (self-review, written before reopening intent.md)
`after2/after2-desktop-fold.png`: "A dense ranked list of tech links under an orange bar, points and comments on a small gray line; you open a title or its comments. It is Hacker News." Beside `before/before-desktop-fold.png`: I cannot tell them apart without zooming; the second gray line is a shade darker. That is the intended result and also the weakness (see the character check, below).

## Which would a stranger remember? (honest answer)
Neither more than the other. The new page is the old page. A stranger would remember the orange bar and how much fits on one screen, from either. The redesign adds nothing to remember and takes nothing away; its gains (contrast, target size, focus, semantics, a mark that cannot fail to load, dark, print) are felt by the readers who were shut out, not seen by the rest. The skill's character check asks the new piece to look *less* like other sites than the old; it cannot, because it looks the same. This is reported as a miss against the check as written, and as the correct outcome for this subject.

## First-screen gate (self-review)
| Check | Result |
| --- | --- |
| Five-second read | pass (self): as above |
| Swap test, name covered | pass (self) on bar, ground, triangle, piped nav; unverified against Lobsters and the other unreachable rivals |
| Idea visible | pass: story 1 looks like story 30; 25 rows visible |
| Rows in first screen equal to before | **pass, measured**: element positions of rank, triangle, title and subtext for all 30 rows match the replica of HN's own markup with 0 px delta at 1440 and ≤1 px (rank box, not glyph) at 390; desktop fold differs from `before-desktop-fold.png` in 0 pixels by more than 40/255, phone fold in 66 pixels (triangle antialiasing under the mask) |
| Not the generated baseline | pass: no cards, images, avatars, pills, web font |
| Remembered beside the old | tie (see above) |

## Builder records (Impeccable 4.13.1)
- Route: refinement of an established world; no `concept-seed`, no direction contract, no DESIGN.md rewrite. `PRODUCT.md` (round 1, inferred and labelled) still applies; not rewritten.
- `craft-floor.md` read immediately before the edit.
- `impeccable detect --json after2/index.html` (`review/impeccable-detect.json`): **217 warnings**: 216 `undersized-ui-text` (HN's 7pt subtext and 8pt domain/footer at desktop), 1 `cramped-padding` (bar and rule flush to the page edge). Identical in kind and count to round 1. Both are the incumbent identity and are **overridden** under `builders.md` ("a brand … face or device the builder lists as spent: kept equity wins"); legibility debt for the owner, as in round 1.
- Craft-floor items checked on the render: contrast (text 4.56:1, triangle 3.02:1, dark 6.52:1/13.5:1); browser surfaces (selection themed, focus themed, numerals Verdana default); copy (HN's own). The floor's "never gray on coloured surfaces" and "system display face" lines are overridden by kept equity (HN's grays are its own; Verdana is its face).
- Finish reviewer: run inline by the lead from `reference/degraded/finish-reviewer.md` terms, against the incumbent captures: disposition **ship** (self-review). Fidelity: bar, mark, nav, row anatomy, ground, row geometry, footer: match; secondary gray and triangle gray: adaptation, cited accessibility; hover/focus orange triangle: the sanctioned exception on the intent card.
- Quirks mode: the page omits `<!doctype html>` on purpose. HN renders in quirks mode; in standards mode an 8pt domain on a wrapped line grows the line by 2 px on phones, which over 30 rows cost 9 px (measured). Recorded as an override of normal practice, reason: S2 density carried exactly.

## Task walk (self-review, real browser: Playwright Chromium; `work/walk.js`, log `review/walk-log.txt`)
Task, in the visitor's words: "See what's new on HN and open the discussion of something interesting."
| Where | Observed | Disposition |
| --- | --- | --- |
| 320, 360, 390, 751, 800, 1280, 1440 | scrollWidth equals viewport at every width | pass |
| 320, longest plausible label (unbroken 46-char username, unbroken title word) | no horizontal scroll (`walk-longlabel-320.png`) | pass |
| Vote hit area | 40×24 at 1440, 44×28 at 390, out of flow; never covers the title's first pixel; never reaches the next row's arrow | pass (WCAG 2.5.8) |
| Keyboard | Skip → mark → Hacker News → nav → login → upvote: <title 1> → title 1 → domain …; skip link lands on the first upvote | pass |
| Focus visible | 2px outline inside the vote cell, triangle orange (`walk-focus-vote.png`); title outline (`walk-focus-title.png`); skip link (`walk-focus-skip.png`) | pass, after one fix: first render had the outline overlapping rank "1." (offset 1px); moved inside (offset -2px), rechecked |
| Hover | triangle turns `#ff6600` (`walk-hover-triangle.png`) | pass |
| Reduced motion | 0 animations | pass |
| 200% zoom with `assets/` blocked (`walk-zoom200.png`) | phone layout; Y mark still drawn (inline); triangles drawn (data URI); no errors | pass; round 1's open broken-image glyph is fixed |
| Dark preference (`walk-dark-1440.png`, `-390.png`) | secondary `#a3a199` 6.52:1, titles 13.5:1, triangle `#7a7a76` 3.9:1, bar unchanged | pass |
| Print (`walk-print.png`) | bar → orange rule, nav/votes/search hidden, list prints | pass |
| Console | no errors, no failed requests | pass |
| Links | 199 hrefs, all absolute https or mailto; 165 to news.ycombinator.com; search posts to hn.algolia.com | form checked only; **not followed** (most outbound hosts are not on the allowlist) |

## Read-back (not run, packet ready)
- Blind reader: **not run, packet ready**: `readback/masked-desktop.png`, `masked-mobile.png`, `masked.html`, `cohort.txt`, `masking-notes.txt`, `questions.txt`.
- Character check: **not run, packet ready**: `readback/pair-P-*`, `pair-Q-*` (unlabelled, order randomised; key in `pair-key.txt`, not for the reader). The lead's prediction is written into `questions.txt` so it can be checked.
- Blind judge for stage 4: **not run, packet ready**: `directions/*/*-fold.png` with `before/` as the fourth option.

## Sorting
1. Broken or invented fact: none. All 30 rows from `before/before-text.txt` via round 1's verified hrefs (`work/stories.json`). Sketch A mixed two captures (622/187 vs 632/211); it was not built.
2. Blocked task: none.
3. Failed read-back: not run.
4. Craft: focus outline over rank (fixed); 1 px footer height difference against before (bottom margin; left).
5. Preference: none acted on.
Send-backs used: 0 of 2.

## Detail pass (lead)
Words: no headings; HN's straight apostrophes kept in submitted titles. Type: one face, HN sizes. Alignment: shared right-aligned rank column with hanging two-digit ranks on phones, as HN. States: listed in `plan.md`. Edges: title, favicon (served y18.svg), RSS link, selection, print. No share card (HN has none).

## Human pass (marks)
1. **Small pleasure in an ordinary place:** the vote triangle takes the bar's orange under the pointer and on keyboard focus. Gray at rest, exactly where HN puts it.
2. **Deliberate imperfection kept:** the hanging ranks (`10.` flush to the phone's left edge, `1.` indented) that a tidy grid would square off; round 1 had squared them off.
3. **One optical decision a grid would not make:** the focus ring drawn inside the 14×19 vote cell (offset −2 px) so it never touches the rank or the title, at the cost of a tighter ring than the rest of the page.
4. **Stillness with a reason:** no transition on the triangle; a page opened thirty times a day should not perform.
Considered and refused: a line of the guidelines in the footer (new visible copy; HN never talks about itself on the front page).
