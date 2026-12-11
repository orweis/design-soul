# Metrics

## Funnel
| Stage | Where | Signal (proposed, none available today) |
|---|---|---|
| Land | casbin.apache.org | sessions (Matomo already on site, cookieless) |
| Understand | hero | scroll past hero / ledger interaction rate |
| Start | click "Get started" | CTR to docs/get-started |
| Install | get-started page | copy-to-clipboard on install command |
| First enforce | — | not observable; proxy: editor "Run" or GitHub star |
Blocked artery (hypothesis): Land → Start. Missing link: nothing between "landing" and "docs" that shows what the code looks like.

## Stage & One Metric That Matters
OMTM: home → docs/get-started click-through rate (primary). Guardrail: home → editor rate must not collapse.

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | unknown (no field data) | < 2.5 s | inline critical CSS, preload display font |
| INP | unknown | < 200 ms | ledger JS is tiny; keep it so |
| CLS | unknown | < 0.1 | width/height on every img; font-display swap with fallbacks |
| TTFB | unknown | < 800 ms | static hosting already |
