# Metrics

## Funnel
Evidence is public and qualitative; no traffic numbers exist for this exercise.

| Stage | Visitor | What the current page offers | Diagnosis |
|---|---|---|---|
| Arrive | Shareholder, journalist, student of Buffett, scammed-ad victim checking a claim | Name, address, "Official Home Page" | No statement of purpose |
| Orient | "Where do I start?" | 22 equal bullets | **Missing link**: no start point |
| Engage (ONE action) | Open the latest letter | "Greg Abel's Letters..." bullet, 9th of 22 | **Blocked artery** (inferred): the most important document is one bullet among 22 |
| Deepen | Archive, reports, meeting | Separate bullets, unordered | No path |
| Return | Annual meeting in Omaha | "Annual Meeting Information", date not shown | Date hidden one click away |

## Stage & One Metric That Matters
- OMTM: share of home visits that open a shareholder letter (any year) within the session. Primary: clicks on "Read the 2025 letter". Guardrail: clicks on Annual & interim reports and SEC filings must not fall (reference users must still find them).

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (current page is ~6KB HTML + 1 gif, almost certainly fast) | < 1.5s on 4G (headline text is LCP) | Drop display font to `font-display: optional` |
| CLS | not measured | < 0.05 | Size-adjust fallback; reserve shelf height |
| INP | not measured | < 100ms (no JS beyond a few lines) | Remove script |
| Page weight | ~6KB + gif | < 150KB incl. fonts | Cut a font weight |
