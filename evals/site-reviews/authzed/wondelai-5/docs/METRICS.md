# Metrics

> Evidence note: there is no analytics and no visitor research here. Every number below is a target or a placeholder, not a measurement.

## Funnel
| Stage | Page | Exists? | Notes |
|---|---|---|---|
| Arrive | / (from search "zanzibar", "spicedb", GitHub, podcast) | yes | 7,270-star GitHub repo is a big referrer (inferred, not measured) |
| Understand | / hero + first scroll | weak | four parallel stories (AI, Cloud, SpiceDB, use cases) |
| Self-select offer | / -> /pricing | **missing link** | home never says OSS vs Cloud vs Dedicated vs Self-hosted; only /pricing does |
| Act | Book a demo form | yes | 3 identical "Book a demo" buttons, but "Learn more" equal weight in hero |
| Dev on-ramp | Run locally / docs | buried | "Run locally" is a small secondary link deep in SpiceDB section |

## Stage & One Metric That Matters
- Stage: acquisition -> sales conversation. OMTM: **home -> demo-form submit rate** (per unique visitor, 30 days).
- Guardrail: home -> "run SpiceDB locally"/docs click rate must not fall (don't trade the dev funnel for demos).

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| Home -> demo submit | unknown (owner to pull) | +20% relative | Re-run Phase 1 with sales-call objections |
| Home -> run-locally/docs | unknown | no drop | Restore OSS block higher |
| LCP (mobile, p75) | not measured | < 2.5 s | Drop to one font weight set; inline critical CSS |
| CLS | not measured | < 0.1 | Fixed dimensions on logos and demo panel (done in concept) |
| INP | not measured | < 200 ms | Demo panel JS is < 2 KB, no framework |
| Font payload | current: not measured | < 200 KB total | Geist + Geist Mono, latin subset, 5 weights max |
