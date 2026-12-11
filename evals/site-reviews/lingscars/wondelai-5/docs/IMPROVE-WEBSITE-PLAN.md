# Improve Website Plan

## Context
- Site: https://www.lingscars.com/ (home page only). Started 2026-12-11. Unofficial concept, no owner present.
- Mode: every skill loaded from `/home/user/wondelai/skills/` (rev 436074a) and used directly, not from the Brief fallback.
- Intake answers (given by me, acting as the owner, from public material only):
  1. Page: home. ONE action: **start a deal search (Find my deal)**, which leads to a published deal and its quote. Transitional: WhatsApp / phone a real person.
  2. Conversion problem: no analytics available. Public evidence: Trustpilot 1-2 star reviews complain about the *website*, not the service ("fake and sketchy", "very difficult to navigate", "too much bright colours, gifs"); 4-5 star reviews say "don't get fooled by the website design".
  3. Visitor input: public Trustpilot reviews (456 reviews, read the first pages, low-star filter and page 2). Feefo page blocked by a bot check. Evidence is **public and qualitative**.
  4. Traffic: unknown. Assume low-to-moderate for a single broker; lean on bold tests and qualitative evidence.
  5. Most-heard complaint: "looks unprofessional / looks fake" and "hard to navigate". Front-load Phases 1-3.
  6. Positioning docs: none public. Built POSITIONING.md (obviously-awesome) before Phase 5.
  7. Assets: live home page text and HTML, the classic-site museum page, FAQ answers, logo, BVRLA badge, Feefo badge, paisley background, deal photos.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | top-design | done (direction + signature moment) | DESIGN.md | 2026-12-11 |
| pre-5 | obviously-awesome | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief: lab load only) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page finder only; quote/checkout flow not reachable) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | steve-jobs-design-review + top-design score | done (self-review) | WEBSITE.md | 2026-12-11 |
Statuses: pending · in-progress · awaiting-evidence · done · deferred: <reason> · skipped: <reason>

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = "Find my deal" (finder submit). Phone/WhatsApp kept as the single transitional CTA. Carousel arrows, 3 category tiles, 12 card links and 53 brand logos stop competing at the top. | The live fold has a 4-slide carousel, a 6-control finder, 6 nav menus, phone and WhatsApp: no single goal. The deal page is where quotes start. |
| 12-11 | 1 | Attack the missing link first: **trust proof at the fold**. | The loudest public objection is Trust caused by the site itself ("fake", "sketchy"). The FCA number, BVRLA membership, address and founder exist but sit in the footer or not at all. |
| 12-11 | 1 | Accept qualitative + heuristic evidence; no A/B data. | No analytics. Brief forbids inventing numbers. |
| 12-11 | 2 | Fix by severity: sev-4 none; sev-3 = no hierarchy in hero, carousel hides the deal terms in an image, finder labels say "All makes"/"Any budget" with no prompt, broken Feefo image at fold. | Severity, not ease. |
| 12-11 | 3 | New tokens (not the current system). Keep the brand's magenta, yellow, deep paisley blue; drop pure #0000ff body text and cyan/teal second tab. | Current page uses ~7 saturated hues at equal weight; nothing dominates. |
| 12-11 | 3 | Keep the paisley, but as a framed stage for one deal, not as wallpaper behind everything. | It is the most recognisable asset of the brand (the "museum" proves the owner values the loud heritage). Removing it would erase the brand; using it everywhere is the complaint. |
| 12-11 | 4 | Replace sofia-pro (Adobe kit) + banner display face with Bricolage Grotesque (display) + Figtree (body), Google Fonts, 5 weights total. | Figtree is a close geometric relative of sofia-pro, so the voice survives; Bricolage gives a chunky, cheeky display face for the price numerals. Budget < 200KB. |
| 12-11 | top-design | Signature moment = the **Price Tag**: one real deal set as a giant yellow monthly price on the paisley stage, the car breaking out of the frame, and a tear-off stub listing every term. | Turns the brand's loudness into proof of honesty ("loud brand, quiet numbers"). Screenshot-able and unmistakably Ling. |
| 12-11 | top-design | No smooth-scroll library, no custom cursor. | Brief forbids scroll hijacking and custom cursors; high-perf-browser says keep it light. |
| 12-11 | pre-5 | Category: head-to-head "car leasing broker", sub-framed by their own tagline "no-nonsense car leasing". | Prospects already know the category; the difference is who you deal with, not what you buy. |
| 12-11 | 5 | One-liner chosen: "We help UK drivers who are tired of pushy car sales get a new car on a fixed monthly price, quoted in full by real people." | Passes repeat-after-one-hearing; every claim is on the live site. |
| 12-11 | 5 | Internal problem named: "worried you're being sold to". | Site's own copy: "life's too short for pushy salespeople"; reviews from first-time leasers say "apprehensive". |
| 12-11 | 6 | No LCP triage needed (lab LCP 1.3s unthrottled). Ship light: no carousel, 1 hero image eager, others lazy, 2 font families. | Live page: 170 requests, ~6.2MB, 29 hosts, 39 scripts. |
| 12-11 | 7 | Commander's Intent: "Every price shows the whole deal, and a real person answers." | Counters the #1 objection and is concrete. |
| 12-11 | 8 | Constraint over error message: finder never returns "no results" for a budget+make clash; budget is a band list, make list only shows makes; submit always valid. | Concept cannot reach the real search; documented. |
| 12-11 | build | Deals shown are the live page's published deals on 2026-12-11, with their own photos; dated on the page. No numbers invented. | Brief: nothing false. |
| 12-11 | build | Trustpilot score not shown on the page; Feefo badge (the owner's own embed) and links to both review sites only. | The owner does not publish its Trustpilot score on its page. |

## Next Actions
- [ ] Owner: add an exit survey on deal pages ("What's stopping you from getting a quote today?") to replace public-review evidence (owner, P1)
- [ ] Owner: run EXP-001 (trust-first hero) as the first A/B test (owner, P1)
- [ ] Owner: audit the quote form and LINGO onboarding with design-everyday-things (not reachable here) (owner, P2)
