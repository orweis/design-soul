# Improve Website Plan

## Context
- Started 2026-12-11. Page: https://www.berkshirehathaway.com/ (home). Unofficial redesign concept; no user present, so every intake and decision question is answered here as the site owner would, from public material only.
- Mode: skills loaded from /home/user/wondelai/skills (full mode, not Brief fallback).
- Intake answers (owner role-played):
  1. Page: home. ONE action: open the latest shareholder letter (2025, Greg Abel), then the archive of letters 1977-2025. Everything else is reference.
  2. Conversion problem: there is no stated problem; the page is a 22-link notice board in two equal columns. Nothing tells a first-time visitor what Berkshire is or where to start. Evidence: the page itself (before/ captures) and its link targets. No analytics.
  3. Visitor input: none. Public, qualitative only (the page, the news releases, the Owner's Manual, the 2025 letter, the fraud notice). Said plainly in WEBSITE.md.
  4. Traffic: unknown (no access). Assumed high around letter release (late Feb) and the annual meeting (May); A/B tests would reach significance then, nothing else assumed.
  5. Most-heard complaint (inferred from the page's own fraud notice and endless press commentary on its 1990s look): "looks unchanged since 1996"; the owner treats that plainness as a feature, not a bug. Front-load Phase 3 (hierarchy) and Phase 5 (message) without losing the plainness.
  6. Positioning docs: none; POSITIONING.md created via obviously-awesome before Phase 5.
  7. Assets: live HTML, link targets, PDFs fetched to scratch.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | top-design (after 4, and at build) | done | DESIGN.md Design Direction | 2026-12-11 |
| opt | obviously-awesome (before 5) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | steve-jobs-design-review | done | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = read the latest letter (2025), path into 1977-2025 archive | The letters are the only thing on the page Berkshire writes for owners every year; the Owner's Manual names candid reporting as its duty. Other links are reference, not goals. |
| 12-11 | Intake | Proceed through all 8 phases; none skipped | Body text (16px Times, full-width lines ~180ch) fails Phase 4 targets; messaging has never been stated, so 5 and 7 apply. |
| 12-11 | 1 | Attack the missing link (no "start here", no statement of what Berkshire is) before any blocked artery | No traffic data, so no blocked artery can be measured; the missing link is visible on the page. |
| 12-11 | 1 | Accept qualitative + heuristic evidence | No analytics exist for this exercise. |
| 12-11 | 1 | Cut competing CTAs: 22 equal links become 1 primary, 1 transitional, and a grouped index | A page with 22 equal CTAs has no goal (skill rule). |
| 12-11 | 1 | Keep GEICO line, but demote to footer | Owner has run it for decades; it is a paid-for placement the owner wants. It competes with the ONE action at mid-page. |
| 12-11 | 1 | Keep the Buffett passing notice, but as a quiet top band, not the hero | Owner placed it first; it is current (Dec 1, 2026). A memorial must not be turned into a marketing hook. |
| 12-11 | 2 | Fix sev-3/4 now: no orientation, no grouping, bare "Link to SEC Filings" labels, PDF links without warning | Severity order, not ease. |
| 12-11 | 3 | Introduce new tokens (no existing system: page is unstyled HTML) | Nothing to extend. Keep the site's only brand cue: navy ink. |
| 12-11 | 4 | Repair the pairing: Newsreader (serif, opsz) for reading and display, IBM Plex Mono for dates and labels | Keeps the serif voice of the current Times page; mono echoes ledger tables in the annual report. Two families, budget < 200KB. |
| 12-11 | Pos. | Category: "the owner's record" (letters + reports), not "investor relations" | IR framing makes Berkshire compete with every glossy IR site; the letters are the attribute nobody else has. |
| 12-11 | 5 | One-liner: "Berkshire writes to its owners as partners: one plain-English letter every year since 1977." | Passes repeat-after-one-hearing; all facts on the site. |
| 12-11 | 5 | Internal problem named: feeling talked down to / spun by financial communication | Owner's Manual: "tell you the business facts that we would want to know if our positions were reversed." |
| 12-11 | 5 | No guarantee/offer/urgency added | Berkshire publishes none; brief forbids invented ones. Agreement plan = the Owner's Manual's own candour promise, quoted. |
| 12-11 | 6 | No hero image; type-only LCP; two font families, few weights | Keeps page near the current site's tiny weight. |
| 12-11 | 7 | Commander's Intent: "49 letters, one per year, written to owners as partners." | Concrete count, verified from the letters archive (1977-2024 Buffett, 2025 Abel). |
| 12-11 | 8 | Constraint over warning: PDF links labelled "PDF" up front; external links labelled | Visitors cannot open the wrong format by surprise. No forms exist on the page. |
| 12-11 | top-design | Signature moment = a shelf of 49 letter spines, 1977-2025 | Screenshot-worthy, unmistakably Berkshire, and it IS the ONE action, not decoration. |
| 12-11 | top-design | No smooth-scroll library, no custom cursor | Brief forbids scroll hijacking and custom cursors; top-design's own opt-in rule agrees on cursors. |

## Next Actions
- [ ] Run EXP-001 (letter-first home vs current) across the Feb letter release (owner: web, P1)
- [ ] Add per-year letter titles to the shelf tooltips once owner confirms wording (owner: corporate office, P3)
- [ ] Replace PDF-only 2004-2025 letters with HTML versions for mobile reading (owner: web, P2)
