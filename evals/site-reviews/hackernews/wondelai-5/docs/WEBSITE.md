# Website

**Evidence note:** everything below is public and qualitative — the page itself, HN's FAQ, guidelines and welcome page, and public HN threads. No analytics, recordings, surveys or traffic data were available. Treat every finding as a hypothesis.

## Sitemap
/ (front page, 30 stories) · /newest · /front (past) · /newcomments · /ask · /show · /jobs · /submit · /item?id= (discussion) · footer: guidelines, FAQ, lists, API, security, legal, Apply to YC, contact. Search lives off-site at hn.algolia.com, linked from a footer form.

## Page Briefs
### / (home)
- ONE action: open a discussion.
- Visitors: mostly returning regulars who scan (assumption from the culture; unverified), plus newcomers arriving from shared links.
- Must keep: 30 ranked stories, density, orange bar, plainness, no personalisation.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Trust: "Is ranking gamed / YC-biased?" | "Points ÷ time" + FAQ text on flags, anti-abuse, moderators; link to FAQ | Rail, beside the list | built |
| Fit: "Is this only startups?" | "Links that gratify intellectual curiosity" (guidelines' own words) | Lede line above list | built |
| Effort: "Too small to read or tap; where's search?" | 16.5px titles, 44px phone targets, search in header | Every row, header | built |
| Timing: "What changed since I last looked?" | Ages on every row, visited titles greyed, snapshot timestamp | Rows, list foot | built |
| Price | Free; nothing to counter | — | n/a |
Missing persuasion assets: HN publishes no usage numbers or testimonials, so none are shown. Deliberately left out.

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Meta text #828282 on #f6f6ef = 3.5:1 (fails AA) at ~7pt | 3 | #4d4b43 (8:1) at 12.5px | built |
| Vote arrow ~10px, next to the title; comments link ~7pt; phone misclicks reported | 3 | 44px vote and 52px comments targets on phone | built |
| Search is a footer form below 30 stories (Trunk Test fail) | 3 | Header search to hn.algolia.com | built |
| No "you are here" on the front page | 2 | "top" tab marked current | built |
| Newcomer gets no line on what HN is or how ranking works | 2 | One-line lede + ranking rail | built |
| No dark mode (repeated Show HN extensions) | 2 | prefers-color-scheme tokens | built |
| "More" link small, bottom-left, hard one-handed | 1 | Full-width 48px button on phone, right on desktop | built |
| Jobs review: concept first cut showed 12 stories in desktop fold vs ~25 | 3 | Rows tightened to 15 in fold; still fewer than today — test it | built / EXP-001 guardrail |
| Speed: page is already light (one HTML, one CSS, tiny JS) | 0 | Keep it so; fonts are the only addition | noted |

## Lead Capture
None. HN asks no one to sign up from the front page, and the concept keeps it that way.
