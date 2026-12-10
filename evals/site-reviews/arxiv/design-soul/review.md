# Review: arXiv home page concept

**Unofficial concept.** Built from the live page without source. Every fact is carried as found on 9 and 10 Dec 2026. The hypotheses in `soul.md` need the owner's confirmation.

## Roles and their limits

There was no Agent or Task tool in this context, so the lead (the same context that wrote the brief and the sketches) did the scout, all three sketchers, the judge, the blind reader, the task walker and Hallmark's hero and finish reviewers, one after another. Each of these is **self-review**. The blind read-back, the step this method relies on most, **did not run blind**. Masked renders are ready for a real blind reader: `captures/masked/masked-desktop-fold.png`, `masked-mobile-fold.png`, `masked-desktop-full.png` (every "arXiv" replaced with "[name]", logo replaced with "[logo]"). Shuffled name list for that reader: Hacker News, SQLite, bioRxiv, Project Gutenberg, arXiv, SSRN, OpenReview.

## Check 1: true (done first)

Pass, by lead inspection. Every fact on the page comes from the current home page: "more than 3.2 million scholarly articles", the eight fields, the disclaimer, 8 groups, 20 archives, 146 categories (counted from `captures/subject/source/home.html` by `tax.py`; the page's anchors match), the About list, the acknowledgement and the footer. No number, quote, logo or claim was added. No pictures. The page states no count except the 3.2 million. 262 anchors (the original's 255 include a duplicate mobile copy; the concept adds the 8 field jump links, and "Search" in the bar).

## Hallmark sweep (builder record, as given)

- `sloplint index.html --genre editorial --render`, final run: **0 FAIL, 0 WARN, 1 WAIVED (77), 1 DISMISSED (77, section count), 2 NOTE (58: 665 visible words; 217 words on one 1440 screen)**. 58 reports as a note because the stamp says `copy: verbatim`: the taxonomy is the owner's content and every word is kept. Waiver 59 (section gaps) is on the record; the linter did not report 59 on the final run.
- Fixed during the sweep: 49a (field links wrapping at 320, 375 and 1024: rail widened to 5/12, field jump list hidden under 40rem); 25 (category line measure capped at 62ch); F19 (fourth weight from `<strong>`); 41 (accent-ink token now means ink on accent; hover moved to its own token); two malformed waivers rewritten.
- Hero review and finish review: Hallmark requires them in a fresh context. **Not run as specified**; the lead walked the hero gate list and § 5 J-gates as self-review. Finish verdict, self-assessed: `fix` → fixed (above) → `ship`. This is not Hallmark's reviewer verdict.
- Hallmark log: `../after/.hallmark/log.json`. Picks block below.

```
Hallmark · v2.0.0
- Idea · The archive code is the door: every field set as one aligned column of its own codes, each one step from new, recent and search.
- Look · paper white tinted to Repository Brown, ink Repository Brown #1c1a17, accent Link Blue #1565c0, all from arXiv's design-system CSS; IBM Plex Sans, IBM Plex Mono on codes only (arXiv's own faces)
- Chrome · nav: the Repository Brown bar, logo, search field, Submit, Donate, Log in · footer: acknowledgement over one row of links
- Hero · subject form and field list in a held rail at 5/12; the Physics board begins beside it
- Signature · the column of archive codes
- Sections · bar, rail, eight field boards, About arXiv, footer
- Material · real: the whole home page · pictures: none · absent: counts per class, today's listings, funder names
- Sweep · Floor 0 FAIL · Reflex 1 waived (77), 59 waived pre-emptively · finish review: self, not fresh context
```

## First-screen gate (self-review on the render)

- Five-second read: what it is (arXiv's index), for whom (researchers by field), next step (pick your code). Self-judged pass.
- Swap test: with the name covered, the codes (astro-ph, cond-mat, hep-th) make it arXiv's. Pass.
- Headline, sentence and main action visible at 1280×800 and in the 390 first screen: pass (`.hallmark/shots/index-1280x800.png`, `../after/after-mobile-fold.png`). The first code, astro-ph, sits at y≈593 on a 390×844 phone.
- Does not match the generated baseline: no pill hero, no cards, no trending, no stats strip. Pass.

## Read-back (self, not blind; labelled)

1. What and for whom: "The subject index of a preprint archive, for researchers who go straight to their field's new or recent list."
2. Whose: arXiv. Told by the codes and the disclaimer. **Not a valid test**: the reader knew the answer.
3. Belief and what is left out: it distributes and does not rank; no featured papers, no images, no counts.
4. Eye order: headline, the Physics head, the code column. Right order for a returning visitor; a newcomer may want the sentence first.
5. Remember tomorrow: the column of mono codes.
6. Habit or machine: the two-column rail-plus-content layout is a common docs pattern; the empty left column below the rail on a static full-page render looks like dead space (on a live page the rail is sticky, so this is only a full-page artefact).
7. Idea in the ordinary place named in advance (the Economics row): `econ` sits in the same column, same size and weight as `hep-th`. Found.
8. Never list: no ranked papers (board only); no hero pill or icon cards; mono only on codes (checked in CSS: `--font-outlier` used by `.code` only); white paper, sans heads; only "3.2 million". All found.
9. Sanctioned exception: the sticky rail. No unsanctioned irregularity found.
10. What the old page did better: the whole taxonomy started 230px down on desktop with no rail, so more of it was visible at once; the field names in the current page's form were the only navigation and were enough.

## Task walk (Playwright, scripted; not a person)

Task: "Show me today's new hep-th papers", then "search for a paper".

- 320, 390, 1440: no horizontal scroll (scrollWidth equals viewport). 200% root font size at 1440: no horizontal scroll.
- Console: no errors at any width.
- Keyboard at 1440: skip link first, then logo, header search, Submit, Donate, Log in, select, Search, Form Interface, Catchup, field links, then the board. Every stop shows a 2px solid ring. hep-th "new" is reached after about 40 tabs; the skip link and the field jump links shorten it. No focus loss observed.
- 390 touch targets: new / recent / search links are 41px tall; the target size of category links inside a running line is about 22px (WCAG 2.2 2.5.8 inline exception applies).
- Logo blocked: the alt text read "archive" (carried from the live page). **Fixed** to "arXiv"; `aria-label` "archive home" changed to "arXiv home". Listed under changed copy.
- Longest plausible label (an injected 70-character archive name and 17-character code at 390): no overflow.
- Reduced motion: no motion exists. Scripting off: all 262 links work; the subject form's "Search" button is `type="button"` and does nothing without script, exactly as on the live page (carried, not fixed; flagged for the owner).
- Links not followed live (file render); hrefs are absolute arxiv.org and info.arxiv.org URLs copied from the page. info.arxiv.org was unreachable from this environment, so those links are unverified.

## Sorting and dispositions

1. Broken fact: none.
2. Blocked task: subject-form Search needs JS (carried from the original; owner decision). Logo alt "archive": fixed.
3. Failed read-back: cannot be established; reader not blind.
4. Craft: full-page dead space under the rail (artefact of a static capture; sticky on a live page at ≥760px tall viewports). At viewports under 760px tall on desktop, the rail does not stick and the space is real. Recorded, not fixed.
5. Preference: none acted on.

## Changed copy

| Before | After |
| --- | --- |
| "Subject search and browse:" (form label) | "Subject search and browse" (page heading, h1) |
| select had no visible label (`title="Search in"`) | visible label "Search in" |
| logo `alt="archive"`, link `aria-label="archive home"` | `alt="arXiv"`, `aria-label="arXiv home"` |
| "Astrophysics (astro-ph new, recent, search)" | "astro-ph Astrophysics new recent search" in columns (same words, parentheses and commas dropped) |
| footer links joined with "·" | same links, separated by space |
| (none) | field jump list: the eight group names as in-page links (words already on the page) |
| header search icon "Search" | header search field on wide screens with the site's own placeholder "Search papers by title, author, abstract, or ID..."; "Search" link on narrow screens |

## Checks that did not run

Blind judge, blind reader, Hallmark's fresh-context hero and finish reviews (all self-review instead). Real visitors (never tested; the readers would have been the same model anyway). Cohort substitution for bioRxiv, SSRN and OpenReview (not reachable). Live link following.

## What would most improve it

arXiv's own referrer and exit data from the home page: it would confirm or overturn the first inference (people come to read one archive's new listing) and decide between this concept and restraint.
