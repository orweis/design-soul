# Metrics

## Funnel
Evidence is public and qualitative; no analytics were available. Stages inferred from the site's structure.

| Stage | What happens | Diagnosis |
|---|---|---|
| Land on sfbay home | ~300 links, no focal point | **Blocked artery**: first move unclear; search box is small, top-left, grey |
| Choose category or search | category click or query | works for regulars; strangers must read 9 columns |
| Results list | browse | out of scope |
| Contact poster | reply via ad | out of scope |
| Meet / transact offline | in person | trust risk (scams) — safety advice exists but sits as 2 small links |
| Post an ad (supply) | post.craigslist.org | present as small green link; fine as secondary |

Missing link: nothing on the home page bridges "found it" to "meet safely" (the stage where public criticism concentrates).

## Stage & One Metric That Matters
Stage: acquisition-to-intent. OMTM: **share of home-page visits that start a search or open a category within 10 s** (proxy for "knew what to do").
Guardrails: category click-through for regulars must not fall; page weight must not grow past budget.

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (current page is text-only, very light) | < 1.5 s on 4G | drop web fonts to system serif |
| CLS | not measured | < 0.05 | reserve input/heading sizes, font-display swap + size-adjusted fallbacks |
| INP | not measured | < 100 ms | one tiny inline script only |
| Page weight | current ~60KB HTML + 1 JS | concept < 200KB incl. fonts | subset fonts |
