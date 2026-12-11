# Experiments

Written, not run. Traffic (5M+ monthly users) is ample; size each test before launch, run one full weekly cycle minimum (announcements are Sun-Thu), 95% confidence, no peeking.

## Experiment Cards
### EXP-001 — New home page (this concept) vs current
- Hypothesis: We believe more home-page visitors will reach an abstract page if the page leads with one search box and a grouped field index, because surveyed users named "the number of links, layout... lack of hierarchy" as the problem and 63% start from search.
- Type: A-B (bold: full redesign).
- Primary metric & threshold: home -> abstract page within 2 min, +5% relative.
- Guardrails: Submit clicks, Donate clicks, new/recent listing clicks must not fall >2%; LCP must not rise >200ms.
- Decision rule: persevere if primary wins and guardrails hold; iterate if listing clicks fall (index too hidden).
- Result & verdict: not run.

### EXP-002 — Sub-categories collapsed vs always open
- Hypothesis: Collapsed sub-categories speed scanning without hurting expert browse.
- Primary metric: clicks on sub-category listings per session; guardrail: time to first listing click.
- Result: not run.

### EXP-003 — Signature stat band present vs absent
- Hypothesis: The "nearly one a minute" chart raises first-visit comprehension (5-second test: "what is this site?") and Submit clicks from new visitors, without lowering search use.
- Primary metric: 5-second-test correct answers (n=50 per arm); secondary: Submit clicks from first-time sessions.
- Result: not run.

## Experiment Backlog
| Idea | ICE (I/C/E = avg) | Status |
|---|---|---|
| EXP-001 full redesign, search-first | 8/7/5 = 6.7 | card |
| EXP-003 signature stat band | 5/5/9 = 6.3 | card |
| EXP-002 collapsed sub-categories | 5/6/9 = 6.7 | card |
| Search field defaults to "All fields" vs category | 6/6/9 = 7.0 | backlog |
| "Post your paper" plan step with free-to-post line | 5/5/9 = 6.3 | backlog |
| Remember last-used field on return (local, no account) | 6/5/6 = 5.7 | backlog |
| Button colour / font nudges | 1/2/10 = 4.3 | rejected (meek tweak) |
