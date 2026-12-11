# Metrics

Evidence note: there is no analytics access. Everything below is public and qualitative, or a lab load from a cloud container.

## Funnel
| Stage | What happens | Evidence | Diagnosis |
|---|---|---|---|
| Land on home | Ads, Google, word of mouth, repeat customers | Repeat customers dominate 5-star reviews ("20 years, 7 cars", "8th car") | Repeaters arrive pre-sold; **first-timers** are the at-risk group |
| Orient (5 s) | Carousel banner + finder + 6 menus | Low-star reviews: "very difficult to navigate", "too much bright colours, gifs" | **Blocked artery**: no headline says what this is, and the deal terms are baked into an image |
| Trust | Decide the site is real | "The website is fake and sketchy", "Don't get fooled by the website design" | **Missing link**: FCA, BVRLA, address, founder and since-2005 are in the footer or absent |
| Choose | Finder or deal card | 12 deal cards, all labelled "Special offer" | Weak: label means nothing when everything has it |
| Deal page / quote | Configure and request quote | Not audited (behind a bot check) | Logged as not checked |
| Apply (LINGO) / delivery | Online documents, delivery | Reviews praise online documents and speed | Strength to show, not fix |

## Stage & One Metric That Matters
- Stage: acquisition-to-intent on the home page.
- OMTM: **% of home sessions that submit the finder or open a deal page** (home → deal-page click-through).
- Guardrails: phone/WhatsApp contacts per session (must not fall), quote requests per deal-page view.

## Baselines & Targets
| Metric | Baseline (lab, 1440px, unthrottled, 2026-12-11) | Target | Miss response |
|---|---|---|---|
| LCP | 1.27 s | < 2.5 s on 4G mobile | Preload hero car image, cut third-party scripts before LCP |
| CLS | 0.006 | < 0.1 | Keep width/height on every image |
| TTFB | 0.52 s | < 0.8 s | CDN cache for HTML |
| Requests | 170 | < 40 on first view | Defer chat, reviews, reCAPTCHA until interaction |
| Transfer | ~6.2 MB (content-length sum) | < 1.5 MB | Drop carousel (4 × 1600px banners), paisley PNG 720 KB → tiled WebP |
| Third-party hosts | 29 | < 8 | Consolidate tags in one GTM container |
| INP | not measured | < 200 ms | — |
