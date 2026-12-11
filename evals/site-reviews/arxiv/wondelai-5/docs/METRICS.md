# Metrics

Public, qualitative evidence only. Numbers marked (est.) are not measured.

## Funnel
| Stage | Evidence | Diagnosis |
|---|---|---|
| 1. Arrive at home | 79% of surveyed users reach papers via the home page (2016 survey) | Highest-traffic stage = the blocked artery |
| 2a. Search | 63% use search (survey); >70% want search improved | Search is visually minor on the current page |
| 2b. Browse field -> new/recent | 63% use new/recent listings | Works, but buried in ~300 equal links |
| 3. Open abstract -> PDF/HTML | not measured | out of scope |
| 4. Become author (submit) | "finding submission information" a named complaint | Missing link on home page |
| 5. Support (donate/member) | 7% of contributions from individuals (2025 report) | Keep in header; one quiet section |

## Stage & One Metric That Matters
- OMTM: **search-or-browse success** = share of home-page sessions that reach an abstract page within 2 minutes.
- Guardrails: home page weight (stay < 150KB transfer excl. fonts cached), LCP, Submit clicks, Donate clicks.

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | unknown (page is light; likely < 1.5s) (est.) | < 2.0s | drop web fonts to system serif |
| CLS | unknown | < 0.05 | reserve chart height (done: fixed SVG viewBox) |
| INP | unknown | < 200ms | no JS on critical path |
| Page weight (HTML+CSS+inline SVG) | 37KB HTML | < 120KB | trim sub-category markup |
| Fonts | system | 2 families, 4 files, < 200KB | subset via Google `text=`/unicode-range |
| Home -> abstract success | unknown | +10% vs control | see EXP-001 |
