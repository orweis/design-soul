# Metrics

Evidence note: no analytics or visitor research was available. Everything below is public and qualitative; baselines are "unknown" until the owner measures.

## Funnel
| Stage | Where | Status in current page |
|---|---|---|
| 1 Land | openpolicyagent.org | Two orange banners + code block before any statement (blocked artery suspected) |
| 2 Understand | hero | **Missing link**: no headline, one grey sentence at 20px |
| 3 Try | Playground (play.openpolicyagent.org) | Reachable only via nav "Play", a code comment, and a card at the bottom |
| 4 Learn | /docs introduction | Nav only |
| 5 Adopt | install, integrate (REST API/SDKs/Envoy/Gatekeeper) | Off-page |
| 6 Belong | Slack, GitHub, contributing | Equal-weight cards at bottom |

## Stage & One Metric That Matters
- Stage: activation of evaluators. OMTM: **home → Playground click-through rate** (proxy), secondary: home → docs intro CTR. Guardrail: Slack joins and docs visits must not fall.

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP (mobile) | unknown (no field data) | < 2.5s | Inline critical CSS; drop non-critical font weights |
| INP | unknown | < 200ms | Console JS is a table lookup; keep it that way |
| CLS | unknown (current hero reserves no space for "Loading..." widgets) | < 0.1 | Fixed console height; logo boxes sized |
| TTFB | unknown | < 800ms | Static hosting already (Docusaurus) |
| Page weight (concept) | measured after build | < 400KB | Remove logos row first, then fonts |
