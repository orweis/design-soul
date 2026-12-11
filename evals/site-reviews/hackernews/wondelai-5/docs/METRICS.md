# Metrics

## Funnel
| Stage | Measure (owner would use) | Diagnosis (public evidence only) |
|---|---|---|
| Arrive at front page | visits | unknown |
| Scan list | scroll depth, time on list | Regulars value density; scanning is the job |
| Open discussion (ONE action) | discussion opens / front-page visit | **Blocked artery on phones**: tiny targets, low-contrast meta |
| Read thread | time on item page | out of scope |
| Vote / comment | votes, first comments | **Missing link for newcomers**: nothing on the page explains norms or ranking |
| Return | weekly return rate | unknown |

## Stage & One Metric That Matters
OMTM: discussion opens per front-page visit (phones reported separately). Guardrails: outbound title clicks per visit, stories viewed per visit (density), mis-votes (unvote within 10s).

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (live site is famously light) | < 1.0s on 4G | drop web fonts, fall back to Verdana |
| CLS | not measured | < 0.05 | font metric overrides (size-adjust) |
| INP | not measured | < 100ms | the only JS is two listeners per row |
| Font payload | 0KB today | < 120KB (Plex Sans 3 weights + Mono 2, Latin subset via Google) | cut to one family |
