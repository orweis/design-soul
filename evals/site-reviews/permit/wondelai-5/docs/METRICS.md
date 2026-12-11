# Metrics

## Funnel
Evidence is public and qualitative. No analytics were available.

| Stage | Where | What we can see publicly | Diagnosis |
|---|---|---|---|
| Arrive | Home | Hero is a slogan over a full-bleed photo; category sits in small grey right-aligned text | **Blocked artery**: 5-second clarity fails |
| Understand | Home sections 2-15 | 15 sections, three products (core authz, Software Factory Security, Nexus PDP) each pitched as the headline | Blocked artery: no single story |
| Choose path | Every section | "Start building" + "Book a demo" + "Talk with our engineers" repeated 11 times; nav's loudest button is orange "Book a demo", hero's loudest is purple "Start building" | Competing goals |
| Sign up | app.permit.io | Not observed (outside scope) | Unknown |
| First check | docs quickstart | Quickstart exists and ends with permit.check() | **Missing link** on home: the page never shows the one line of code you end up writing |

## Stage & One Metric That Matters
- Stage: acquisition of developer sign-ups.
- OMTM: home -> "Start building free" click-through rate (proxy for workspace created).
- Guardrail: demo requests from home must not drop more than 10%.

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | Not measured (no field data). Current hero is a full-bleed photographic video/image ~1.5MB+ | < 2.5s | Text-only LCP (the H1) on the concept: no hero image |
| INP | Not measured | < 200ms | One small inline script, no framework |
| CLS | Not measured | < 0.1 | Fixed-width slot for the cycling subject; images carry width/height |
| TTFB | Not measured | < 800ms | Static page |
| Font payload | Not measured | < 200KB | 2 families from Google Fonts, limited weights |
