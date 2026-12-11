# METRICS.md

## Funnel
Home visit → command copied or Docker guide opened (primary) → guide "Secure the first application" reached → downloads/quay pulls (lagging, not attributable).

## Stage & One Metric That Matters
Stage: activation. OMTM: % of home visits that copy the command or open a getting-started guide within the session. Baseline unknown (no analytics).

## Baselines & Targets (Phase 6, brief mode)
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (live page ships Bootstrap + Font Awesome CSS + a large hero SVG) | < 2.0s | drop to system display font |
| CLS | not measured | < 0.05 | width/height on every image (done) |
| INP | not measured | < 200ms | only JS is a copy handler + one observer |
| Page weight (concept) | — | < 600KB incl. fonts and 3 PNGs | convert PNG → WebP |
| Fonts | — | < 200KB, 5 files, swap | |
