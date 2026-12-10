# Intake: Hacker News

## Entry
- **From a current site**, headless. Only the live URL; no owner to interview, no source code. Content inventory = the 9 December 2026 capture in `../before/`.
- The trial brief says the owner agreed to a bespoke (Hallmark "custom") concept for a public page. The commissioning lead added: this is an interface people use daily, not a marketing page; choose builder and entry accordingly. That note wins over the Hallmark default: see Builder.
- Depth: default. Unofficial concept.

## Medium and surface
- Web. One surface: the front page (`/news`), the ranked list of 30 stories. It is a working screen (Impeccable "Operate" mode, with "Read" qualities), opened many times a day by the same people. Not a landing page.
- Wiring that exists and must stay: story links, `from?site=` links, `user?id=` links, `item?id=` links, vote links (`vote?id=…&how=up&goto=news`), top nav (`news`, `newest`, `front`, `newcomments`, `ask`, `show`, `jobs`, `submit`), `login?goto=news`, `More` (`?p=2`), footer links (Guidelines, FAQ, Lists, API, Security, Legal, Apply to YC, Contact), search form (posts to `hn.algolia.com`), RSS `<link rel=alternate>`.

## What the user authorised
- A concept page in `after/`, built from scratch from the captured inventory (no source). Every fact as found. Nothing invented. Work only inside `evals/site-reviews/hackernews/`.

## Material inventory
| Material | Status | Source |
| --- | --- | --- |
| 30 stories: rank, title, site, points, user, age, comment count | Real, captured 9 Dec 2026 | `before/before-text.txt` |
| Story hrefs and item ids for those 30 | Real, read from live HTML 9 Dec (matched by title, all 30 matched, users agree) | scratch `stories.json`, carried into `after/index.html` |
| Y mark (`y18.svg`), vote triangle (`triangle.svg`) | Real, downloaded as served | `after/assets/` |
| Site stylesheet (`news.css`): Verdana 10pt, subtext 7pt `#828282`, header `#ff6600`, ground `#f6f6ef`, visited `#828282`, mobile query at 300–750px | Real, read | scratch copy |
| Guidelines and FAQ text | Real, captured | `captures/subject/guidelines-text.txt`, `faq-text.txt` |
| A thread page, Ask, Show, login | Captured | `captures/subject/` |
| Photographs, illustrations, customers, metrics about the site itself | Absent. HN shows none. | — |

## Builders and locked files
- Installed: Hallmark (`.upstream/hallmark`), Impeccable 4.13.1 (`.upstream/impeccable`).
- **Chosen: Impeccable.** `builders.md`: "An interface people work in … a bounded change to an existing interface → Impeccable." The front page is an Operate surface. Hallmark is for public persuasion pages and its first-screen budget (headline of seven words, one sentence, one or two actions) does not describe a 30-row list.
- No `DESIGN.md` or `PRODUCT.md` existed. `impeccable context` reported `NO_PRODUCT_MD` and `PRODUCT_INIT_REQUIRED` for new builds, and that scoped work against existing code proceeds without. A labelled-inference `PRODUCT.md` is written at the folder root for Impeccable (answers marked inferred, per `builders.md` "Answering the builder's questions").

## Access
- Fetch and render: yes for `news.ycombinator.com` and the allowlisted hosts. Refused: lobste.rs, reddit.com, slashdot.org, techmeme.com, tildes.net (proxy refusal, recorded, not retried elsewhere).
- Image generation: available; not needed (the subject has no imagery and anything generated would be decoration on a text index).
- Browser: Playwright via `capture.js`, plus ad hoc Playwright scripts for the task walk.
- **No Agent/Task tool in this context.** Every role (scout, three sketchers, judge, blind reader, task walker, Impeccable's finish reviewer) is done in sequence by the lead and labelled self-review. This most damages the blind read-back.

## Targets
- Accessibility: WCAG 2.2 AA. Known current failure: subtext `#828282` on `#f6f6ef` is 3.54:1 at 7pt (needs 4.5:1).
- First-screen weight: under 25 KB transferred excluding nothing (current HN front page HTML is ~33 KB with 30 rows; CSS 7 KB). No web fonts.
- Widths: 320, 390, 1280×800, 1440.
- Life of the piece: years. Seen by one person several times a day. Only slow currents apply.
