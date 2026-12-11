# Experiments
Written, not run. No traffic data, so sample sizes are formulas, not numbers.

## Experiment Cards
### EXP-001 — Comments as the row's primary target
- Hypothesis: If the comments link becomes a 30-52px filled pill and meta text passes AA, discussion opens per front-page visit rise on phones, because users report tiny targets and grey text (Ask HN 37192945).
- Primary: discussion opens / visit (phone). Secondary: same on desktop. Guardrails: stories seen per visit (density), outbound clicks, unvote-within-10s rate.
- Size: baseline rate × MDE 10% relative, 80% power, 95% two-sided; at least one full week incl. weekend; no peeking.
### EXP-002 — Search in the header
- Hypothesis: If search moves from the footer to the header, searches per visit rise without lowering discussion opens, because the Trunk Test fails today.
- Primary: hn.algolia.com searches referred per 1,000 visits. Guardrail: discussion opens / visit.
### EXP-003 — Orientation for logged-out first visits (lede + ranking rail)
- Hypothesis: If first-time visitors see one line of purpose and the "Points ÷ time" rail, more of them read the guidelines and their first comments are less often flagged, because nothing on the page now explains norms.
- Primary: share of new accounts whose first comment is not flagged/dead within 30 days. Secondary: guidelines views from front page. Guardrail: regulars' discussion opens (rail must not distract).

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| EXP-001 comments pill + contrast | 7/7/8 = 7.3 | card |
| EXP-003 newcomer lede + ranking rail | 6/5/8 = 6.3 | card |
| EXP-002 header search | 5/7/9 = 7.0 | card |
| Dark mode via prefers-color-scheme | 4/8/9 = 7.0 | ship, no test needed (opt-in by OS) |
| Vote feedback + inline unvote | 3/6/9 = 6.0 | backlog |
| Full-width "More" on phone | 3/6/10 = 6.3 | backlog |
| Web font vs Verdana | 2/3/9 = 4.7 | skipped: meek tweak |
