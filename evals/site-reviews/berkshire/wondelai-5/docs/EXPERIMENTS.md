# Experiments

Written, not run. No traffic data; sample sizes are to be computed by the owner before launch.

## Experiment Cards
### EXP-001 — Letter-first home vs current link list
- Hypothesis: We believe more visitors will open a shareholder letter if the home page leads with the 2025 letter and a 49-spine archive, because the current page gives no starting point (Phase 1 missing link).
- Type: A-B (bold: full home redesign, this build is variant B)
- Primary metric & threshold (pre-committed): sessions opening any letter PDF/HTML; ship if +20% relative at 95% confidence over one full cycle including the late-Feb letter release.
- Guardrail metric: clicks to Annual & interim reports and SEC filings may not fall more than 5%.
- Decision rule: persevere if primary wins and guardrail holds; iterate (move index higher) if guardrail fails.
- Result & verdict: not run.

### EXP-002 — Quote band (candour promise) present vs absent
- Hypothesis: Showing the Owner's Manual candour promise lifts letter opens among first-time visitors because it counters the "spin" objection.
- Type: A-B on variant B. Primary: letter opens, new visitors. Guardrail: scroll depth to index.
- Result & verdict: not run.

### EXP-003 — Shelf as primary archive entry vs plain year list
- Hypothesis: The visual shelf increases archive (pre-2025) letter opens because the run is graspable at a glance.
- Type: A-B. Primary: opens of letters dated before 2025. Guardrail: mobile tap errors (adjacent-year bounces within 5s).
- Result & verdict: not run.

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| EXP-001 letter-first home (Phase 1) | 8/6/6 = 6.7 | card |
| EXP-003 shelf vs list (Phase 3/top-design) | 6/5/8 = 6.3 | card |
| EXP-002 candour quote band (Phase 5/7) | 5/5/9 = 6.3 | card |
| Memorial band placement: top band vs hero (Phase 1) | 3/4/9 = 5.3 | backlog |
| HTML versions of 2004-2025 letters for phones (Phase 2/8) | 6/6/3 = 5.0 | backlog |
| PDF labels on links (Phase 8) | 2/7/10 = 6.3, but not 10x: ship without test | shipped |
| Grouped index with update dates (Phase 2) | 4/6/8 = 6.0 | shipped in B |
| Body 19px / 66ch measure (Phase 4) | 3/7/10 = 6.7, cosmetic: ship without test | shipped |
| Type-only hero, no images (Phase 6) | 2/8/10 | shipped |
| Visible focus states + 44px targets (Phase 8) | 2/9/10 | shipped |
