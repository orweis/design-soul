# Intake: Okta (www.okta.com)

- **Entry:** from a current site, headless. Live URL only; no source, nobody to interview. Default depth.
- **Medium / surface:** public marketing home page, one HTML file rendered from disk (`after/index.html`, assets in `after/assets/`).
- **Authorised:** the owner agreed to a bespoke page (Hallmark `custom`). Deliver as an **unofficial concept**. Work only inside `evals/site-reviews/okta/`. No commit.
- **Life of the piece:** a home page for an incumbent; the shell lives years, the lead story rotates each quarter (the current hero is a three-slide carousel: "Okta secures AI", "Product innovation", "Oktane 2026"). Seen by one buyer a handful of times during an evaluation; seen far more often by existing admins on their way to Login.

## Material inventory

**Real (tier 2, captured 9 and 10 December 2026 from www.okta.com):**
- Home page copy in full: `../before/before-text.txt`. Headline "Bring agents out of the shadows"; lede "Okta helps you scale securely by shutting down rogue AI and protecting every identity."; actions "Dive deeper", "Contact sales"; carousel tabs; Blueprint Alliance block ("No one can secure the agentic future alone"); three product doors (Agentic, Workforce, Customer identity); customer row (McLaren, PGA of America, Hitachi, Booking.com, Mars, FedEx); McLaren story "100% growth in number of partner users being onboarded"; Gartner 2026 Magic Quadrant for CIAM Leader; Forrester study "can result in 211% ROI"; five blog topics and three posts; closing three doors (30-day free trial, webinars, talk to an expert); the footer disclosure "Some images on this page were generated using the AI tool Midjourney and are used for illustrative purposes."; phone numbers +1 (800) 588-1656 and +1-800-425-1267; footer links.
- Other subject pages captured: about (`captures/subject/about-*`), pricing, blog, customers. The `/products/` URL redirected to the home page.
- **Marks:** Okta wordmark and sunburst, `after/assets/okta-logo.svg`, downloaded from okta.com (white fill, used as captured). Customer logos as shown on the home page: `mclaren.png`, `pga-logo-color-resized.png`, `hitachi.png`, `logo-booking.png`, `mars-logo.png`, `fedex.png`.
- **Pictures:** McLaren Racing story photograph (`mclaren-story.jpg`, real photograph used by Okta for this story). Okta's own product render of the AI-agents console ("AI agents" list, "Register AI agent", "AgentRFP, Background Agent"), `okta-ai-agents-product.jpg`, captured from the home page asset set. This is Okta's marketing render of its product, not a screenshot taken by us.
- **Brand truth** (fetched home CSS, not memory): primary `#0131ff` (233 uses), ink `#1e1e1e`, paper `#fbfbfa` / `#fffefa`, warm grey `#ece8e4`, deep navy `#00033e`, orange `#ff6217`, violet `#9921fe` (both used inside gradients). Faces: Aeonik (body and UI, licensed), SeasonMix (serif display, licensed), Aeonik Mono. Licensed faces cannot be loaded here: free stand-ins will be named as stand-ins.

**Capturable but not reachable:** the product itself (Okta admin console, end-user dashboard, sign-in widget) is behind a login. A built mock would be a fake product (Hallmark 84). Not built.

**Absent:** any product screenshot we took ourselves; any customer quote; any figure beyond those on the page; the hero's Midjourney imagery is generated and is not evidence of anything.

## Builders and locks
- Hallmark 2.0.0 at `.upstream/hallmark` (chosen: a public page, custom route). Impeccable 4.13.1 at `.upstream/impeccable` (not used).
- No `design.md` or `DESIGN.md` in the folder. Real brand: Hallmark brand-truth applied from the fetched CSS above.

## Access
- Fetch and render: yes (Playwright via `capture.js`). Allowlisted cohort only; pingidentity.com and auth0.com refused at the proxy (recorded unreachable). microsoft.com Entra page loaded partially (images blocked).
- Image generation: available (`genimage.py`). Policy: illustrative only. Plan: none needed, because the point of the direction is real material.
- Subagents: **no Agent or Task tool in this session.** Every role (scout, three sketchers, judge, blind reader, task walker, Hallmark reviewers) is done in sequence by the lead and labelled self-review.

## Targets
- WCAG 2.2 AA. First screen under 600 KB excluding web fonts (no hero photograph at the top of the page). Widths 320, 390, 1280, 1440, 1920.
