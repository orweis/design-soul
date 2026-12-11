# EXPERIMENTS.md

## Experiment Backlog (ICE: Impact, Confidence, Ease; avg)
| # | Hypothesis | Finding | Metric | I | C | E | ICE |
|---|---|---|---|---|---|---|---|
| E1 | If the hero leads with "Stop writing login code." plus the copy-able command and one button, guide opens + copies per visit rise, because newcomers see how small the first step is. | Ph1 blocked artery, Ph2 sev-3 | command copied OR guide opened / visits | 8 | 6 | 8 | 7.3 |
| E2 | If CERN/BRZ figures sit directly below the hero, guide opens rise among first-time visitors, because the production-trust objection is answered at the point it arises. | Ph1 missing proof | same; guardrail: bounce | 6 | 6 | 9 | 7.0 |
| E3 | If 19 feature blocks are merged into 4 groups, scroll depth to the plan section rises and time-to-CTA falls. | Ph2 half the words | % reaching plan section; CTA clicks below fold | 5 | 6 | 8 | 6.3 |
| E4 | "Sign in once" animation vs static diagram — understanding of SSO in a 5-second test. | top-design signature | 5-sec test recall of "single sign-on" | 4 | 4 | 7 | 5.0 |
| E5 | Remove "Download" button from hero (text link only). | Ph1 one action | guide opens; guardrail: downloads page visits | 5 | 5 | 10 | 6.7 |
| E6 | Font/LCP: self-host subset fonts vs Google Fonts. | Ph6 | LCP p75 | 2 | 6 | 7 | 5.0 |

## Experiment Cards
### E1 — Outcome hero with command (the build in after5/ is the variant)
- Control: current hero. Variant: after5 hero.
- Primary: (command copies + getting-started guide opens) / home sessions. Secondary: Docker guide → "Secure the first application" reach. Guardrail: Downloads page visits must not fall >10%.
- Sample: size from baseline once analytics exist (80% power, 95% confidence, MDE 10% relative); run ≥2 full weeks; no peeking.
