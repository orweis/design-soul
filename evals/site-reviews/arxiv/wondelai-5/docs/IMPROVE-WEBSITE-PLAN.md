# Improve Website Plan

## Context
- Site: arXiv home page, https://arxiv.org/ (captured 2026-12-09, live text re-fetched 2026-12-11).
- Mode: skills loaded from `/home/user/wondelai/skills/` (rev 436074a) and run as written; no user present, so every "decide with the user" question is answered as the site owner would, from public material only.
- Evidence: public and qualitative. No analytics, no visitor research of our own. Sources: the page itself, the About and Availability pages, the 2025 Annual Report (PDF), the 2016 User Survey Report (PDF), the public monthly-submissions CSV.
- Deliverable: one concept page (`after5/index.html`) = the variant we would ship as EXP-001.

## Phase Status
| # | Phase | Skill | Status |
|---|---|---|---|
| 1 | Diagnose (GATE) | cro-methodology | done (public evidence only) |
| 2 | Usability | ux-heuristics | done |
| 3 | Visual hierarchy | refactoring-ui | done |
| 4 | Typography | web-typography | done |
| - | Positioning (inserted before 5) | obviously-awesome | done |
| - | Visual ambition (after 4, again at build) | top-design | done |
| 5 | Message | storybrand-messaging | done |
| 6 | Speed | high-perf-browser | done (brief only, per round brief) |
| 7 | Stickiness | made-to-stick | done |
| 8 | Error design | design-everyday-things | done (home page search only) |
| opt | Final verdict | steve-jobs-design-review | done (self-review) |

## Key Decisions
| # | Question (from skill) | Answer as owner | Reason |
|---|---|---|---|
| D1 | Intake 1: ONE action? | **Find and open a paper**, with the search box as the Direct CTA and "today's new papers in your field" as the Transitional path. Submit and Donate demoted to the header. | 2016 survey: 79% reach papers from the home page; 63% use new/recent listings, 63% use search. Both end in "open a paper". |
| D2 | Intake 2: conversion problem? | Not a sales problem. The home page is a 300-link wall with no hierarchy; the eye has nowhere to start. | Survey: complaints are "the number of links, layout and finding submission information... lack of hierarchy". Only 32% rated it easy. |
| D3 | Intake 3: visitor input? | Yes, but old: 2016 survey open text + 2025 report. Used verbatim where possible. | Only public evidence allowed. |
| D4 | Intake 4: traffic? | High (5M+ monthly active users, 2025 report). A/B tests would reach significance fast; still, tests are written, not run. | Brief. |
| D5 | Intake 5: most common complaint? | "Outdated style, too many links" AND a loud minority that values the plain, fast page. Front-load Phase 2 and 3; protect speed. | Survey. |
| D6 | Phase 1 Q2: blocked artery or missing link? | Blocked artery: the home page itself (highest traffic stage). Missing link: nothing on the page says what arXiv is for a newcomer, or how to post. | Funnel map in METRICS.md. |
| D7 | Phase 1 Q3: accept qualitative evidence? | Yes. | No analytics available. |
| D8 | Phase 2: which sev 3-4 now? | All sev 3-4 fixed in the concept; fixes ordered by severity, not ease. | |
| D9 | Phase 3: current tokens or new? | New tokens, but keep arXiv's own logo red (#aa142d from the logo file) and logo grey (#7c7469). | Owned colours already exist; no reason to invent. |
| D10 | Phase 4: keep typefaces? | Repair. Current page is browser-default Arial-like sans at 14-16px with ~200ch lines. New: Newsreader (serif, display and body) + IBM Plex Mono (identifiers, labels, numbers). Two families, under 200KB. | Scholarly tone; mono suits arXiv IDs (2612.xxxxx) which are the site's real vocabulary. |
| D11 | Positioning: category? | Existing category, stated plainly: "open preprint archive". No new category. | Everyone already knows the word "preprint"; education tax is zero. |
| D12 | Phase 5: which one-liner? | "Read the research before it's published." | Passes repeat-after-one-hearing; true for preprints. |
| D13 | Phase 5: internal problem to name? | Falling behind your own field. | Survey: "enabling them to quickly access the latest research in their field". |
| D14 | Phase 6: LCP triage first? | No; current page is already light. Keep it that way: no images except the logo SVG, chart drawn inline, two font families. | |
| D15 | Phase 7: Commander's Intent? | "New research is here first, and it's free." Human-scale stat: "nearly one new paper a minute" (41,912 submissions in Nov 2026 / 43,200 minutes). | Computed from arXiv's public CSV. |
| D16 | Phase 8: constraint vs message? | Search box: field selector is a constrained `<select>`; empty submit is prevented (required); arXiv-ID hint in placeholder. | |
| D17 | top-design: smooth-scroll library? | **Refused.** No Lenis, no custom cursor. One choreographed reveal on load (chart bars), off under reduced motion. | Round brief bans scroll hijacking; users value the fast plain page. |
| D18 | Claims | Only arXiv's own numbers, each with year. "Not peer-reviewed by arXiv" kept on the page. | Brief: nothing false. |

## Next Actions
- [ ] Run EXP-001 (new home vs current) — owner: arXiv product, P1
- [ ] Re-field a 2-question user survey (the 2016 one is old) — owner: arXiv user research, P1
- [ ] Measure search success rate (query -> abstract click) as primary metric — owner: arXiv dev, P1
