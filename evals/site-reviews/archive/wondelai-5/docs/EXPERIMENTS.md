# Experiments

## Experiment Cards
### EXP-001 — One box + 30-year ruler hero (the build in after5/)
- Hypothesis: We believe search-start rate will rise if home visitors see one search box that accepts both words and web addresses, because the current fold makes them choose between two systems and a donation banner (Phase 1/2 sev-4).
- Type: A/B (50/50), home page only.
- Primary metric & threshold (pre-committed): search-start rate, +5% relative at 95% confidence, 80% power; at least 14 days (full weekly cycle x2).
- Guardrail metric: donate clicks from home (no drop > 5%); Wayback lookups (no drop).
- Decision rule: ship if primary wins and guardrails hold; iterate on donate placement if donate guardrail fails.
- Result & verdict: not run (concept).

### EXP-002 — Donation ask after value vs banner first
- Hypothesis: Donation completions per home session will not fall (and may rise) if the ask moves from a top banner to a section after the visitor sees the collections, because reciprocity follows value.
- Primary: donations completed per 1,000 home sessions. Guardrail: search-start rate. 2 business cycles.

### EXP-003 — Concrete human-scale copy vs category list
- Hypothesis: 5-second-test recall of "what this is" rises with "The internet forgets. The Archive keeps a copy." vs the current category-list sentence.
- Primary: % of 5-second-test participants who can say what the site does (n ≥ 50 per arm). Secondary: search-start rate.

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| One box with URL routing + ruler hero (EXP-001) | 8/7/7 = 7.3 | card |
| Donation after value (EXP-002) | 7/5/8 = 6.7 | card |
| Human-scale one-liner (EXP-003) | 6/6/9 = 7.0 | card |
| 6 shelves instead of 24 tiles | 5/6/8 = 6.3 | backlog |
| Example chips under search | 4/5/9 = 6.0 | backlog (in build) |
| Single nav bar | 3/6/8 = 5.7 | backlog (in build) |
| Self-hosted subset fonts | 3/7/6 = 5.3 | backlog |
