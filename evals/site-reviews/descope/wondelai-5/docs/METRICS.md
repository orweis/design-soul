# Metrics

## Funnel
Visitor (home) -> engages with proof/product (scroll past fold, flow editor use) -> clicks Start free -> completes sign-up -> first flow published -> production MAUs -> paid plan.
- Blocked artery (suspected, unmeasured): home -> Start free. The hero carries no product experience and no price signal.
- Missing link: nothing between "curious" and "sign up" lets a developer feel Flows. Added: hero flow editor + quick start as transitional step.
- Sales branch: Enterprise visitors -> Talk to sales (kept, demoted).

## Stage & One Metric That Matters
Stage: acquisition/activation of self-serve developers. OMTM: **home -> sign-up start rate** (clicks on Start free / unique home visitors). Guardrail: demo requests per week must not fall > 10%.

## Baselines & Targets
| CWV metric | Baseline (live) | Target (concept) | Miss response |
|---|---|---|---|
| LCP | not measured (no trace from this session; live HTML is 1.1MB uncompressed) | < 2.5s; LCP is text (headline) | Inline critical CSS, preload display font |
| CLS | not measured; lazy sections render as blank bands in capture | < 0.05 | width/height on every logo, fixed flow canvas size |
| INP | not measured; third-party chat + cookie widgets | < 200ms | One small inline script, no framework |
| TTFB | not measured | < 800ms | CDN (unchanged) |
| Page weight | live HTML alone ~1.1MB | < 600KB total incl. fonts | Drop carousel, video embed, 60+ icon SVGs |
