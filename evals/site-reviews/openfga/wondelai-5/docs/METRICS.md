# Metrics
Evidence is public and qualitative. No analytics, no visitor research.

## Funnel
| Stage | Where | Signal we would track | Notes |
|---|---|---|---|
| Arrive | openfga.dev | sessions | search for "Zanzibar", "ReBAC", "fine grained authorization" |
| Understand | hero, first screen | scroll past fold / time to first click | **missing link**: page never shows a check |
| Act (ONE) | Get started / copy docker cmd | click-through to /docs/getting-started; copy events | primary |
| First value | local server + first Check | docs "Perform a Check" page reached | outside the home page |
| Adopt | SDK install, GitHub star, Slack | | follow-ons |

## Stage & One Metric That Matters
OMTM: % of home sessions that click "Get started" or copy the Docker command.
Guardrail: GitHub/Slack click-through must not drop >20%.

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured | <2.5s | inline CSS, preload display font |
| CLS | not measured | <0.1 | fixed dims on logos, demo box |
| INP | not measured | <200ms | demo JS tiny, no framework |
| Font payload | not measured | <200KB | 2 families + mono, limited weights |
