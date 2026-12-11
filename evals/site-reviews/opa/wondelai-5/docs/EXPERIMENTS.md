# Experiments

Written, not run. No traffic data; sample sizes must be computed by the owner from real baselines before launch (95% confidence, 80% power, one full weekly cycle minimum, no peeking).

## Experiment Cards
### EXP-001 — New home (after5) vs current home
- Hypothesis: We believe more evaluators will reach the Playground if first-time visitors see a plain statement plus a live decision they can change, because the current hero has no headline, no button, and "Loading..." placeholders.
- Type: A-B (bold, whole-hero change)
- Primary metric & threshold (pre-committed): home → Playground CTR, +20% relative
- Guardrail metric: home → docs CTR and Slack-join clicks must not fall > 5%
- Decision rule: persevere if primary wins at 95% and guardrails hold; iterate on hero copy if flat
- Result & verdict: not run

### EXP-002 — Hero: live console vs static code
- Hypothesis: interacting with the console (≥1 toggle) predicts Playground clicks; a static code block loses that.
- Type: A-B within new design
- Primary metric: Playground CTR; secondary: % sessions with ≥1 console interaction
- Guardrail: LCP < 2.5s on mobile
- Result & verdict: not run

### EXP-003 — Headline: "Take the rules out of your code." vs category line "The general-purpose policy engine."
- Hypothesis: the outcome line out-pulls the category line for newcomers; experts may prefer the category.
- Type: A-B copy
- Primary metric: Playground CTR; secondary: docs CTR
- Guardrail: bounce rate
- Result & verdict: not run

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| EXP-001 new home vs current | 8/6/5 = 6.3 | card written |
| EXP-002 live console vs static code | 7/5/8 = 6.7 | card written |
| EXP-003 outcome vs category headline | 6/5/10 = 7.0 | card written |
| One-question exit survey "What stopped you trying OPA today?" (research, not a test) | 6/8/8 = 7.3 | proposed |
| Order of use-case tabs by visitor segment (K8s first for referrals from CNCF) | 5/4/6 = 5.0 | backlog |
| Restore search in nav (trunk test) | 4/6/9 = 6.3 | backlog |
| Survey/KubeCon banners out of the hero (moved to closing news line) | 5/6/10 = 7.0 | in EXP-001 |
