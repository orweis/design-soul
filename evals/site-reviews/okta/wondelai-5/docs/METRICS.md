# Metrics

Evidence note: no analytics were available. Everything below is a proposed instrument, not a measurement.

## Funnel
| Stage | Page | Action | Status |
|---|---|---|---|
| Arrive | / (home) | Reads hero, scrolls | unknown volume |
| Qualify | / product sections, /products/govern-ai-agent-identity/ | Picks a route | before page: 3 routes + carousel + 5-tab blog grid compete |
| Convert (direct) | /contact-sales/ | Submits form | ONE action |
| Convert (transitional) | /assessments/ai-readiness/ | Completes 8 questions | nurture |
| Self-serve side door | /start-a-free-trial/ | Starts 30-day trial | Workforce Starter only |

Missing link found: nothing between "interested" and "talk to sales" on the home page answers price, effort or "does this fit my agents". Blocked artery: cannot be identified without traffic data.

## Stage & One Metric That Matters
- OMTM: home -> /contact-sales/ click-through rate (sessions with a click on any "Talk to an expert" / sessions).
- Secondary: assessment starts; Guardrail: free-trial starts must not fall.

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (before hero = large photo in carousel) | < 2.5 s | Drop hero animation, inline critical CSS |
| CLS | not measured | < 0.1 | Fixed sizes on logos and register |
| INP | not measured | < 200 ms | Register script is ~1 KB; no framework |
| Font payload | n/a | < 200 KB | Fewer weights |
