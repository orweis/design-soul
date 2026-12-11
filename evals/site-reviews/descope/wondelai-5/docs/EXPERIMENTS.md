# Experiments

All experiments are written, not run. Sample size to be sized from real baseline traffic before launch; run at least two full weeks; 95% confidence; no peeking.

## Experiment Cards
### EXP-001 — Hero: "Redraw your login" + flow editor + single CTA (this build)
- Hypothesis: We believe home -> sign-up start rate rises if developer visitors can touch the flow model and see the free plan in the hero, because public reviews say the flows-to-OIDC mental model is hard and the live hero shows neither the product nor a price.
- Type: A/B (control = live page).
- Primary metric & threshold (pre-committed): Start-free click rate, +15% relative.
- Guardrail metric: demo requests/week (no drop > 10%); sign-up completion rate.
- Decision rule: persevere if primary wins at 95%; iterate on copy if flow-editor engagement > 30% but CTA flat; pivot if both flat.
- Result & verdict: not run.
### EXP-002 — Lead proof with the 15-minute SSO story vs. logo wall only
- Hypothesis: Visitors from B2B SaaS start more often when the first proof is a specific outcome, because "SSO complexity" is a recurring review complaint.
- Type: A/B within EXP-001 winner. Primary: scroll-to-CTA + Start free rate. Guardrail: bounce.
### EXP-003 — Price microcopy under CTA vs. none
- Hypothesis: Naming "Free Forever: 7,500 MAUs, no overages" lifts Start free because price is otherwise hidden behind a nav item.
- Type: A/B. Primary: Start free rate. Guardrail: pricing-page visits -> sales contact.

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| EXP-001 hero rewrite + flow editor + one CTA | 9/6/6 = 7.0 | card, built |
| EXP-003 price microcopy in hero | 6/7/10 = 7.7 | card |
| EXP-002 15-minute SSO story as lead proof | 7/6/9 = 7.3 | card |
| Exit survey "What's stopping you from starting free today?" | 6/9/9 = 8.0 | research, not a test |
| Cut post-quantum announcement bar | 3/5/10 = 6.0 | built |
| Replace testimonial carousel with static quotes | 4/6/9 = 6.3 | built |
| Merge use-case cards + identity cards + tabs into one list | 5/5/7 = 5.7 | built |
| Delay chat widget on mobile | 4/5/8 = 5.7 | backlog |
| Typography: 62ch measure, 18px body | 3/7/9 = 6.3 | built |
| Header site search | 2/4/5 = 3.7 | backlog |
| Performance budget (<600KB, text LCP) | 5/6/6 = 5.7 | built |
