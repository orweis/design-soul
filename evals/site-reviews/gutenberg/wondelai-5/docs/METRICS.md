# Metrics

## Funnel
| Stage | Measure (proposed, not available) | Note |
|---|---|---|
| Land on home | sessions | unknown |
| Search or open a book link | % of home sessions | ONE metric |
| Book page → Read online / download | % of book views | the real outcome |
| Return within 30 days | % | retention proxy |

Blocked artery (suspected, qualitative): home → book. Missing link: "how reading works" between home and book page.

## Stage & One Metric That Matters
OMTM: **share of home-page visits that open a book page within the session.** Guardrail: donations per 1,000 sessions must not fall.

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured | < 2.5 s | preload hero font, inline CSS |
| INP | not measured | < 200 ms | no JS on critical path (concept uses ~20 lines) |
| CLS | not measured | < 0.1 | width/height on every cover |
| Font payload | n/a | < 200 KB | 2 families, subset via Google Fonts `text`/latin |
| Home → book page | unknown | +10% relative | revert, go back to research |
