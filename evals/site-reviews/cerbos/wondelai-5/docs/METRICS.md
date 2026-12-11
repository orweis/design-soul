# Metrics

## Funnel
(Inferred from public site structure; no traffic numbers available.)
| Stage | Where | Evidence | Diagnosis |
|---|---|---|---|
| Arrive | home (organic search for "authorization", "OPA alternative", GitHub referral) | blog ranks for OPA comparisons | - |
| Understand | hero | abstract headline, category label | likely blocked artery (5-second test fails on headline alone) |
| Believe | logos, quotes, awards | strong assets but placed low and duplicated | proof not at friction point |
| Act (direct) | Book a demo -> calendar form | not inspected | unknown |
| Act (transitional) | Try Cerbos -> Hub sign-up | PoC $0 | exists |
| Missing link | "how it works" plan + price reassurance on home | absent | missing link |

## Stage & One Metric That Matters
Stage: acquisition-to-pipeline for enterprise. OMTM: **home -> demo booked rate** (completed bookings / home sessions). Guardrail: home -> Hub sign-up rate must not fall.

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (live page ~400KB HTML before assets) | < 2.5s p75 mobile | hero is text; ensure display font swap and no image LCP |
| INP | not measured | < 200ms | verdict animation is CSS + tiny timer; no framework |
| CLS | not measured | < 0.1 | fixed heights on verdict panel; width/height on all logos |
| TTFB | not measured | < 800ms | static/CDN |
| Concept page weight | measured locally after build | < 300KB excl. fonts; fonts < 200KB | cut logos/weights |
