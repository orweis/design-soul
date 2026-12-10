# Review: Berkshire Hathaway home page concept (unofficial)

All reader and walker roles were done by the lead in sequence. No Agent or Task tool was available. Every "blind" step below is therefore **self-review and not blind**. The read-back is the step most damaged by this, and its result should be weighed as a design lead's self-check, not as evidence that a stranger can read the page.

## Soul statement, shown once (headless: placed here for the owner to correct)

- **Who and job:** a shareholder, analyst or reporter who knows the company and comes back for one official document (tier 2, inferred-high).
- **One detail:** the dated register: "Updated <date>" beside the owner's own links, newest notice first (tier 2, observed).
- **Refusal:** no photograph, figure, tagline, nav or search (tier 2, observed on the live page).
- **Voice:** plain, candid, old-fashioned; the comment line is the voice (tier 2, observed).

Inferences the direction depends on: (1) the audience is returning owners and press, overturned by traffic data showing first-time search visitors; (2) the plain look is chosen, overturned by the owner; (3) phones matter, overturned by analytics showing desktop-only visits.

## Builder record (Hallmark 2.0.0, custom route)

- Hero stage: `sloplint --render --stage hero`: 0 FAIL, 16 REFLEX (7b pure white, 49b wrapping links), 2 WARN (F1 straight quotes, F23 no description), 1 NOTE (58).
- Hero review: **in-thread** (no subagent; prompt read and run against myself, as Hallmark's § 6 directs when no subagent exists). First word: `fix`. Findings: (1) the navy block's text stops at about half its width at 1280, leaving a band of empty navy: partial, the link was set larger (2rem, 34ch); the right third is still empty, accepted as the cost of one plain block; (2) at 375 the wordmark broke onto two lines: resolved (smaller phone size, one line at 390; two lines remain at 320). Signature on screen: yes. A screen a model would make for this prompt: no; the generated baseline is a photograph hero with a mission line.
- Sweep, final: `sloplint index.html --genre editorial --render`: **0 FAIL, 0 REFLEX open, 0 WARN, 19 WAIVED (7b ×8 for the owner's white, 49b ×11 for the owner's long titles), 2 ANSWERED (F20 the odd last row, F23 no meta description), 1 DISMISSED (77 section count), 1 NOTE (58: 160 words on one screen, `copy: verbatim`).**
- Finish review: **in-thread**. First word: `fix`, then `ship` after the fixes below. What the page is about: an old company's official list of documents with one notice set apart. What a visitor remembers: the navy notice under the small-caps name. Seen before: the page reads as the live Berkshire page, which is the intent, not a template. Clean: one device (the dated line), one exception (the block). Carried: the dated line runs to the last register row; the footer is the owner's. What the old page did better: **on desktop it showed all sixteen links and the GEICO block in one 900-pixel screen; the first build pushed seven links below the fold.** Fixed: on wide screens the rows lost their rules and tightened; all sixteen links are now within 1440 x 900 (`after/after-desktop-fold.png`). Not diluted while fixing: the owner's words and order.
- Picks block, last row: `Floor 0 FAIL · Reflex 0 open (19 waived: 7b, 49b) · hero-review: in-thread, 2 findings, 1 resolved 1 partial · finish-review: in-thread, 2 findings, 2 resolved`.

## Read-back (stage 7)

### Blind reader, first pass (self, NOT blind)

Inputs: `design-soul/masked/masked-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png` (name and every "Berkshire" replaced by "Name Company"). Name list: SQLite, Hacker News, Project Gutenberg, arXiv, LINGsCARS, Okta, Berkshire Hathaway.

1. "An old company's official home page that lists its own documents for shareholders, newest notice first; I would open the announcement or the annual reports."
2. Berkshire Hathaway. What told me: the authors in the link titles (Warren Buffett, Charlie Munger, Greg Abel), the Omaha address, the GEICO block. **The mask cannot hide this: the people's names are the owner's content. And the reader wrote the brief.** The pick is correct and proves nothing about the design.
3. Believes: the documents are the page; no selling. Left out: a photograph, a nav bar, a tagline, any figure, a search box.
4. Eye: the name, then the navy block, then the first rows of the register. Right order for this month.
5. Remember: the navy notice under the old small-caps name.
6. Made by habit or machine: nothing obvious; the navy block is the only element that looks newly added. Doubted fact: "December 1, 2026" above the announcement, which the live home page does not print (it is from the owner's news list).

### Second pass, with `intent.md`

7. The idea in the first screen: the dated lines and the block. In the ordinary place named in advance (the footer): the comment line and "1977-2026" are there verbatim, so the small-office, long-record idea is present without any motif. In a place of my own choosing (the GEICO block): plain, quiet, as the card says.
8. Never list: no photograph (true), no tagline or figure (true), no nav or search (true), no cream or texture (true: white ground), no eyebrow or tracked caps (true: dates are sentence case; the GEICO capitals are the owner's typed text, not tracked).
9. The sanctioned exception is the navy block. No unsanctioned irregularity found. The orphan last row on desktop is the owner's count (15).
10. The old page did better: it emphasised nothing, so no single item could look like editorialising; its dates sat tight under each link. The new page keeps the second and gives up the first, for one item.

### The four checks

- **True: pass.** Every word, date, number and link traces to the live site (`design-soul/captures/raw/home.html`), except "December 1, 2026" in the block, which traces to `captures/subject/news_2026news-text.txt` and is listed for the owner. No image except the captured GEICO gif. No generated images.
- **Particular: pass, not independently verified.** Picked correctly, but by a non-blind reader, from content names the mask cannot remove.
- **Decided: pass (self).** Largest choice: one navy block for the notice of the moment. What a typical page has and this one does not: a photograph hero and a nav bar.
- **Deep: pass (self).** The footer carries the owner's own ending verbatim; no motif pasted on.

## Task walk (scripted Playwright, headless Chromium; no human hands)

Task in the visitor's words (assumed): "Where is the notice about Warren Buffett, and when is the next meeting?"

| Where | What happened | What should have happened | Disposition | Recheck |
| --- | --- | --- | --- | --- |
| 390, register links | 10 single-line links had a 20 px tall hit area; GEICO links 15 px; Legal Disclaimer 16 px | 24 px minimum (WCAG 2.2 2.5.8) | fixed: register links are blocks with padding; GEICO and legal links padded | 0 links under 24 px at 320 and 390 |
| 390, wordmark | wrapped to two lines, pushing the list down | one line | fixed: smaller phone size | one line at 390 (33 px tall); two lines at 320 |
| 390, first screen | announcement plus 5 links before the fix; meeting link at y = 838 | the notice and the most-updated documents visible | after fix: 6 links in the first screen | the meeting link is still at the fold edge |
| 1440, keyboard | Tab order follows reading order: notice, 15 register links, GEICO image link, GEICO text link, Legal Disclaimer; every link shows a 3 px outline (white on navy, purple or navy on white) | same | pass | |
| 320 | no horizontal scroll; none at 200 % text at 320 or 1280; none with a doubled notice title and a 60-character unbroken word | same | pass | |
| Reduced motion | no authored animation; 0 running animations at rest | same | pass | |
| GEICO gif blocked | alt "GEICO logo" holds a 75 px box, the lines below stay | same | pass | `design-soul/walk-noimage.png` |
| Console | one error: googletagmanager.com refused by this network (the kept Analytics tag) | n/a here | not a page defect | |
| Links | all 16 berkshirehathaway.com targets return 200 (curl, 10 Dec 2026). sec.gov and geico.com unreachable from this network: not verified | | | |

## Detail pass (finish.md)

Curly apostrophes in the five possessives (typographic only). No widows in the block title at 1280 or 375. One family, two weights. Visible focus on every link. Title kept as found ("BERKSHIRE HATHAWAY INC."). No favicon exists on the live site; none drawn. No share card, 404 or print page built beyond the print rules in `site.css`; the 404 line is specified in `intent.md` for the owner. Selection colour comes from Hallmark's base (purple at 22 %).

## Misses

- No subagents: the field scout, sketchers, judge, blind reader, task walker and both Hallmark reviews ran in the lead's own context. The judge and reader were not blind.
- No peer conglomerate site could be reached; the cohort is plain-site substitutes only.
- The mask cannot remove the people's names, so even a real blind reader would pick correctly from content alone.
- The task walk is scripted, not a person; touch was simulated by measuring hit areas, not by tapping.
- sec.gov and geico.com links not verified.
- The shared ledger was not written (the brief limits edits to this folder); the log entry is in `design-soul/ledger.json`.
- Real visitors were not tested.
