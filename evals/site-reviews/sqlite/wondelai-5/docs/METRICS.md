# Metrics

## Funnel
| Stage | Page | Evidence (public, qualitative) | Diagnosis |
|---|---|---|---|
| Arrive | / | Search + direct; most visitors are returning developers (site is a reference) | — |
| Understand | / fold | One 60-word paragraph, links on every adjective | Blocked artery: value prop is there but buried in link noise |
| Trust / Fit | about, testing, mostdeployed, whentouse, lts | All exist, none summarized on home | **Missing link**: no proof stage on the home page |
| Act | download.html | Grey "Download" button next to equal "Prior Releases" | Weak signifier, competing CTA |
| Succeed | quickstart.html, cintro.html | Not linked near the action | Missing link: no "what next" after download |

## Stage & One Metric That Matters
- OMTM: click-through from / to download.html (Download CTA clicks / home sessions). Secondary: clicks to whentouse.html (fit check). Guardrail: clicks into the docs index must not drop (returning users).

## Baselines & Targets
| Metric | Baseline | Target | Miss response |
|---|---|---|---|
| LCP | not measured (current page is ~10 KB HTML, one SVG) | < 2.5 s on 4G | Drop display font to system serif fallback |
| CLS | not measured | < 0.1 | Fixed sizes on logo/sponsor images |
| INP | not measured | < 200 ms | No JS on the concept except a tiny reveal observer |
| Font payload | 0 (system fonts) | < 200 KB | Cut Plex Mono, then Fraunces italic |
| Total page weight | ~ (fetch) | < 400 KB excluding fonts | Compress sponsor PNGs |
