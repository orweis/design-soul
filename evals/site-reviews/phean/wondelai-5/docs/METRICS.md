# Metrics

> No analytics are available. Baselines below are unknown and marked so; targets are what the owner should instrument.

## Funnel
| Stage | Event | Baseline | Diagnosis |
|---|---|---|---|
| 1 Land | home view | unknown | — |
| 2 Understand | scroll past hero / click Transitional | unknown | Blocked-artery suspect: invented category + 7 exits |
| 3 Commit | click "Connect your first agent" or copy command | unknown | Missing link: no proof at the CTA |
| 4 Sign up | /sign-up account created | unknown | Price objection unanswered anywhere |
| 5 Workspace | workspace created | unknown | — |
| 6 Activate | first agent approved in browser | unknown | — |
| 7 Aha | first decision answered on the Decisions page | unknown | The founder's stated aha moment |

## Stage & One Metric That Matters
- Stage: early, post-launch (≈3 weeks). OMTM: **% of home visitors who get an agent approved within 24 h** (stage 6 / stage 1). Secondary: home → /sign-up click-through. Guardrail: sign-up → workspace completion must not drop.

## Baselines & Targets
| CWV metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (live hero is a 2400w WebP + animated DOM) | < 2.0 s on 4G | Preload hero WebP; drop to 1600w on mobile |
| CLS | not measured | < 0.05 | width/height on every image, font fallbacks with size-adjust |
| INP | not measured | < 150 ms | Only one inline script; no framework |
| Page weight (concept) | live HTML alone 644 KB | < 450 KB total incl. images and fonts | Cut an image |
