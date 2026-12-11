# Experiments

## Experiment Cards
### EXP-001 — Proof-led home vs current home (the build in after5/)
- Hypothesis: We believe more first-time visitors will reach download.html if the home page answers trust and fit (testing, deployment, when-to-use) before asking, because public threads show "is it production-grade?" is the recurring objection.
- Type: A-B (50/50, whole page).
- Primary metric & threshold (pre-committed): home → download.html click-through, +10% relative at 95% confidence.
- Guardrail metric: clicks into documentation links from home must not fall more than 5%.
- Decision rule: persevere if primary wins and guardrail holds; iterate on docs index placement if guardrail fails.
- Result & verdict: not run (concept).

### EXP-002 — Fit block placement
- Hypothesis: Moving the honest "When to choose client/server" block directly beside the hero CTA raises whentouse.html visits without cutting downloads.
- Primary metric: download CTR; secondary: whentouse.html CTR. Type: A-B. Not run.

### EXP-003 — Headline: tagline vs one-liner
- Hypothesis: "A complete SQL database in one ordinary file." as H1 (tagline demoted) improves 5-second-test recall over "Small. Fast. Reliable. Choose any three." as H1.
- Primary metric: 5-second test recall (n=50, unmoderated), then download CTR. Not run.

## Experiment Backlog
| Idea | ICE (I/C/E) | Avg | Status |
|---|---|---|---|
| Proof-led home redesign (EXP-001) | 8/6/6 | 6.7 | built as test variant |
| Fit block beside CTA (EXP-002) | 6/6/9 | 7.0 | carded |
| H1 tagline vs one-liner (EXP-003) | 6/5/9 | 6.7 | carded |
| 590x grid vs plain stat line | 5/4/8 | 5.7 | backlog |
| Visible header search vs button | 4/6/8 | 6.0 | shipped in variant |
| "What next" quickstart link under CTA | 5/6/10 | 7.0 | shipped in variant |
| Exit poll on download.html | 3/8/8 | 6.3 | research, not a test |
| Button colour / font nudges | 2/2/10 | 4.7 | skipped (meek tweak) |
