# Round 4: skill v2.1 on the same eighteen sites

10 December 2026

## The short answer

Round 4 did not beat round 3. The mean overall score after one revision is 6.7, against 6.9 in round 3. The difference is inside the noise of one critic per page, so the honest reading is "no improvement", not "worse".

Two things did change, in opposite directions:

- **Pictures improved**, which was the main aim of v2.1 (5.6 to 6.3). Rebuilt pages now show a real product view, a real record or the subject's own object before the midpoint.
- **List and utility pages got worse** (mean 6.4 to 5.8). v2.1 told leads to treat these as restraint jobs, and the critics scored the restrained pages below the round-3 rebuilds of the same sites.

The pages are competent and each has an idea a stranger can name. They are still not the "screams quality" result the skill is meant to produce: no page scored 9, and fourteen of eighteen sit at exactly 7.

## What was run

The same eighteen home pages as round 3, through the same four stages: a lead builds a draft with the skill, a critic who sees only screenshots reviews it, the lead revises once, and a second critic who has never seen the page scores the revision. Leads were told not to open earlier attempts. The skill was v2.1 (`skills/design-soul/`), which is v2 plus the fixes listed at the end of `reports/trial-round-3.md`.

## Results

| | Round 3 | Round 4 |
|---|---|---|
| Overall after the draft, mean of 18 | 6.1 | 6.3 |
| Overall after one revision, mean of 18 | 6.9 | 6.7 |
| Lowest and highest final | 5 to 8 | 5 to 8 |
| Called "much better" than the live page | 11 | 4 |
| Called "better" | 7 | 13 |
| Called "the same" | 0 | 1 (craigslist) |

Mean final score for each thing the critics were asked about:

| | Idea | Reach | Empty space | Grouping | Tempo | Ending | Pictures | Finish | Overall |
|---|---|---|---|---|---|---|---|---|---|
| Round 3 | 7.6 | 6.7 | 6.1 | 6.2 | 6.7 | 7.4 | 5.6 | 6.4 | 6.9 |
| Round 4 | 7.2 | 6.4 | 5.7 | 6.0 | 6.3 | 6.9 | 6.3 | 6.1 | 6.7 |

The same means, split by the kind of job:

| | Idea | Reach | Empty space | Grouping | Tempo | Ending | Pictures | Finish | Overall |
|---|---|---|---|---|---|---|---|---|---|
| Thirteen rebuilds, round 3 | 8.0 | 7.2 | 6.0 | 6.2 | 7.1 | 7.9 | 5.7 | 6.3 | 7.2 |
| Thirteen rebuilds, round 4 | 7.9 | 6.9 | 6.0 | 6.2 | 6.7 | 7.6 | 6.6 | 6.0 | 7.1 |
| Five list pages, round 3 | 6.6 | 5.4 | 6.2 | 6.2 | 5.6 | 6.0 | 5.4 | 6.8 | 6.4 |
| Five list pages, round 4 | 5.4 | 5.2 | 5.0 | 5.6 | 5.2 | 5.0 | 5.4 | 6.4 | 5.8 |

The five list pages are SQLite, arXiv, Hacker News, Berkshire Hathaway and craigslist.

Per site, overall score out of 10:

| Site | Round 3 final | Round 4 draft | Round 4 final | Against the live page |
|---|---|---|---|---|
| Internet Archive | 7 | 6 | 8 | much better |
| OpenFGA | 8 | 8 | 7 | much better |
| Open Policy Agent | 8 | 6 | 7 | much better |
| Apache Casbin | 7 | 7 | 7 | much better |
| Permit.io | 7 | 6 | 7 | better |
| Phean | 7 | 7 | 7 | better |
| Cerbos | 7 | 7 | 7 | better |
| Okta | 7 | 7 | 7 | better |
| Keycloak | 7 | 6.5 | 7 | better |
| AuthZed | 7 | 7 | 7 | better |
| Descope | 7 | 6 | 7 | better |
| LINGsCARS | 7 | 5 | 7 | better |
| Project Gutenberg | 7 | 7 | 7 | better |
| arXiv | 7 | 6 | 6 | better |
| Hacker News | 7 | 6 | 6 | better |
| SQLite | 7 | 5 | 6 | better |
| Berkshire Hathaway | 6 | 6 | 6 | better |
| craigslist | 5 | 4 | 5 | the same |

Scores are in `evals/site-reviews/scores-round-4.json`. Reviews are in each site's `design-soul-4/critique/round-1.md` (draft) and `design-soul-4/final/review.md` (final).

## What v2.1 fixed

- **Pictures and proof.** In round 3 at least four leads never opened the pictures guide and many pages had no real view of the product. In round 4 every rebuild shows one: Okta's own console images, a frame of Permit's policy editor from its docs video, Keycloak's real sign-in page, a real Cerbos playground screenshot, a real arXiv paper with its margin stamp, a scanned title page on Project Gutenberg, real Archive records. No lead generated a picture; each found a real one instead.
- **Answers are run, not written.** Casbin's four Enforce results were run in PyCasbin. Every policy on the OPA page was evaluated through the project's Playground and the page's Evaluate buttons work.
- **Batch sameness is lower.** In round 3 six pages used the same mono "decision row". In round 4 the ideas differ in kind: a model file edited down the page (Casbin), server addresses (Keycloak), dark to daylight (Okta), a run of book numbers read backwards (Gutenberg), years of saving (Archive), a flow of typed blocks (Descope).
- **Dead gaps.** The measuring script reported no dead gaps on most final pages. Critics still found some (OpenFGA, OPA).
- **The critique step still works.** The draft mean rose from 6.3 to 6.7 after one revision, and LINGsCARS went from "stack" at 5 to "composed" at 7.

## What it did not fix

- **Empty space, grouping and finish are still the low scores**, at 5.7, 6.0 and 6.1. The final critics' requested changes are mostly the same three kinds on every page: fill or close an empty column, merge two sections that have the same shape, and fix small finish faults (wrapped code, clipped labels, an overflowing card).
- **The middle of the page is still generic.** The critics used almost the same sentence for Cerbos, Permit, Phean and OPA: the idea carries the first screen and the ending, and two or three frames in the middle are stacked sections.
- **Two samenesses remain across the batch.** Three authorization pages (OpenFGA, AuthZed, Descope) open with a node graph on a dark ground. About two thirds of all first screens are text on the left and a figure on the right.
- **The ceiling has not moved.** Fourteen of eighteen pages scored exactly 7. Nothing in v2.1 produced a page a critic called more than composed.

## The restraint finding

v2.1 added a rule: when a page's plainness is its character, change little and say so. Five leads took that route. The result was lower scores on four of the five and no change on the fifth.

- Critics scored the idea on Hacker News and SQLite at 4, because a page that changes almost nothing shows no idea to a reader who was not told the intent.
- The endings on SQLite and craigslist scored 3.
- The round-3 versions of the same sites, which rebuilt more, scored 7.

Two readings are possible, and this trial cannot separate them. Either restraint is the wrong call for these pages, or it is the right call and a screenshot critic who is asked to score "idea" and "ending" will always mark it down. A human rating would settle it.

Leads also reported that for a restraint job most of the skill's steps (three candidate ideas, a story, a turn, a peak, three first-screen studies) are ceremony, and the skill does not say which to skip.

## Contradictions the leads found in the skill

Each was reported by at least one lead in its `summary4.json`.

- The material guide says a changing number must carry its date on the page. The pictures guide bans sourcing notes on the page.
- "A restraint job adds no device" conflicts with "show the thing itself".
- The phone rules ask for a one-row header and 44 px targets. The Keep list says to keep dense lists and announcement banners. The measuring script counts a kept banner as part of the header.
- The score guide forbids putting the peak in the closing frame. A critic asked for exactly that on LINGsCARS and the lead followed the critic.
- A long page needs a "where you are" marker, and every obvious marker is on the skill's own list of spent habits.
- There is no guidance for a brand that is dark throughout, or for one whose face is a system font.
- The measuring script misreads some pages: a page inside one `<main>` counts as one section, each gradient stop counts as a ground change, fonts are sometimes measured before they load, and the phone capture is the first screen only.
- Hallmark's lint cost the most effort for the least gain. Spacing-token findings and gates that cannot be waived (emoji on craigslist, verbatim owner text) left several pages with failures the lead could not honestly clear.

## What I would change next

1. **Design the middle first.** Both rounds lose points in the same place. The skill should make the lead build and critique the two dullest sections before the first screen, and should reject a middle frame that has the same shape as its neighbour.
2. **Give list pages their own short route**, and decide what restraint should look like to a stranger. If a restrained page must still show one visible idea, the skill should say so; at present it permits a page that reads as unchanged.
3. **Add a composition pass for empty space on the built page**, done from the screenshot with a required fix for each empty column. Measuring it has not been enough.
4. **Add a finish pass at the end** for wrapped code, clipped labels and overflow, checked at both widths.
5. **Resolve the contradictions above** and fix the measuring script.
6. **Use a second critic or a person.** With one critic per page, a one-point change cannot be told from noise, and that is now the size of the differences that matter.

## Limits of this trial

- No person rated any page. All scores come from critics of the same model family as the leads.
- One critic per page per stage. A one-point difference between two pages, or between two rounds on one page, is noise.
- Partway through round 4 new agents were switched to a lower effort setting at the owner's request. Leads kept their original setting; most round-4 critics and all later final reviewers ran at the lower one. Round 3 critics did not. That may account for part of the difference between rounds.
- The round was interrupted twice by a usage limit and the agents were resumed.
- Critics see static screenshots. Working parts (OPA's Evaluate, AuthZed's revoke, Casbin's edits) were not judged as working.
- Each page carries a required "unofficial design concept" footer line. Several critics marked it down as a leaked maker's note.
- Lint results and "answers were run" claims are the leads' own reports. I viewed the pages but did not re-run those checks.
- Keyboard, screen-reader and non-Chromium checks were not done on any page.
