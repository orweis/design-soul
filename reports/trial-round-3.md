# Round 3: the rebuilt skill on eighteen sites

10 December 2026

## What was run

The skill was rebuilt from scratch after the research in `reports/soul-v2-research.md`. Round 3 tested that version on eighteen home pages: the fourteen from rounds 1 and 2, plus the Internet Archive, craigslist, AuthZed and Descope.

Each site went through the same four stages.

1. One lead followed the skill and built a draft. Leads were told not to open any earlier attempt.
2. A critic who had only screenshots reviewed the draft and named three changes.
3. The lead revised once.
4. A second critic, new to the page, reviewed the revision and scored it.

All leads and critics were separate agents. Scores are from the critics, out of 10. They are one reader's judgment per page, so treat a one-point difference between two pages as noise.

## Results

| | Draft | After one revision |
|---|---|---|
| Overall, mean of 18 | 6.1 | 6.9 |
| Lowest and highest | 4 to 7 | 5 to 8 |

Against the page it replaces, the final critics called eleven of the new pages "much better" and seven "better". None was called the same or worse. Sixteen were described as composed and two (Berkshire Hathaway and craigslist) as restrained, which was the intent for those two.

Mean score for each thing the critics were asked about, final pages:

| Idea | Ending | Reach of the idea | Tempo | Finish | Grouping | Empty space | Pictures |
|---|---|---|---|---|---|---|---|
| 7.6 | 7.4 | 6.7 | 6.7 | 6.4 | 6.2 | 6.1 | 5.6 |

Per-site scores are in `evals/site-reviews/scores-round-3.json`. The reviews are in each site's `design-soul-3/critique/round-1.md` (draft) and `design-soul-3/final/review.md` (final).

## What the rebuild fixed

- **Every page has an idea a stranger could state.** The critics were not told the idea and named it correctly on all eighteen pages. In round 2 most pages had a strong first screen and a generic body.
- **The ideas come from the subject.** SQLite's page is laid out as a SQLite file, with byte offsets in the margin. OpenFGA's is one permission check walked across a lattice of real relationships. Gutenberg's counts down from book No. 80,012 to No. 1. Ling's Cars sets the legal small print as the largest type on the page.
- **Endings answer openings.** This was the second-highest score. OPA opens on `default allow := false` and closes on `allow if { … }`. Cerbos opens with every request denied and closes with the same table answered.
- **The independent critique and one revision are worth about a point.** The clearest gains were Hacker News (4 to 7), OpenFGA (7 to 8) and OPA (6 to 8).

## What is still wrong

These are the reasons no page scored above 8.

- **Pictures are the weakest part.** Most pages have none. Critics missed the product screenshot, the customers' logos and the old page's photographs more than anything else. At least four of eighteen leads wrote that they never opened the pictures guide, because they had decided the page needed no pictures; the transcripts suggest the true number is higher, up to nine.
- **Empty space is still scattered.** The first screen often has a headline on the left and nothing planned on the right. Lower down, gaps of 300 to 400 pixels frame nothing, and critics read them as sections that failed to load.
- **The middle goes generic.** Feature tables, language lists, customer walls and quotation rows are where the idea stops.
- **Phone headers are broken on most pages.** Links are dropped with no menu, or the header runs to 120 pixels or more.
- **Notes to self leak onto the page.** "Not a real log." "Read 10 December 2026." "A drawing, not a screenshot." The skill requires honest labelling, and leads wrote it as sourcing notes.
- **The pages look related.** Six authorization sites arrived at nearly the same page: decision rows in monospace, a cut to a dark ground at the turn, and one giant verdict word at the peak. Four pages hang every section from a line down the left edge. That shape came from the skill's recipe, not from the subjects. Hallmark's own list of worn-out defaults already names most of it.

## What the leads said about the skill

Collected from the `skill_notes` in each `summary3.json`.

- The score template assumes a story. List pages (arXiv, craigslist, Hacker News, Berkshire) had to write filler for the story and the turn.
- Real pages are mixtures the skill did not name: a tool-first screen followed by a story (SQLite, Internet Archive), or a list that is also a restraint job (Hacker News).
- Two examples in the idea guide matched arXiv and Gutenberg almost exactly, which gave those leads their answer. A third matched the authorization sites.
- The skill did not say whether the turn and the peak may share a screen on a short page.
- "Build from the native object" and "avoid yesterday's allow/deny panel" pull against each other for authorization products.
- Hallmark's lint took several passes per page for little visible gain, and some of its gates cannot be waived for things the subject requires (craigslist's emoji, AuthZed's button style).
- `look.js` crashed on a page built from shadow DOM (archive.org), reads a dim background drawing as clutter, and stops capturing at 12,000 pixels.
- The readings were calibrated on story pages and mislead on list pages.

## What changed in the skill for round 4

| Problem | Change |
|---|---|
| No pictures, lost proof | A fourth thing is checked at every step: the visitor is shown the thing itself. The pictures guide is read for every page. Product views, customers' marks and working controls are kept by default, as the real files. |
| One page shape | The idea guide lists the skill's own habits and asks for the subject's reason for each. The score offers eight kinds of turn and five kinds of peak. Monospace is for what a machine prints. |
| Scattered space, dead gaps | Three studies of the first screen before building. A rough pass of the whole page, read as a strip, before the detail. `look.js` lists dead gaps and the frame with the most left edges. |
| Generic middle | Each reference block is carried in the idea's shape, compressed, or moved below the ending. |
| Phone | A section on the phone header and first screen. `look.js` measures header height and whether links can be reached. |
| Leaked notes | A new rule: write for the visitor. The finish list searches for the usual phrases. |
| List pages and mixtures | The score starts by naming how the page opens, what its body is, and how much may change. List pages have their own block and no turn. |
| Leaking examples | Replaced with subjects that are not in the trial. |
| Lint cost | One pass to fix real faults, overrides recorded, one more run. |
| Critic saw the revising notes | The critic's questions are now their own file. They add questions on the phone, on leaked notes and on whether the page's shape has been seen before. |

## Limits of this round

- Scores come from one critic per page, and the critics are the same kind of model as the leads. No person has rated these pages.
- The draft and final critics used slightly different question sets, so the one-point gain from revision is approximate.
- The eighteen pages are unofficial concepts built from public captures. Facts were carried from the live sites as found on 10 December 2026; link targets beyond the home page were mostly not checked.
- No generated pictures were used in round 3, so the picture-making rules were not tested.
