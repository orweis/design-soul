# Improve Website Plan

## Context
Unofficial redesign concept of the craigslist SF bay area home page (https://sfbay.craigslist.org/), run 2026-12-11.
No owner is available: every intake and in-phase question is answered by me "as the owner would", using only public material.
Intake answers:
1. Page: the SF bay area home. ONE action: **start a search of SF bay area listings** (type what you want, press search). Posting is the secondary (transitional) action.
2. Conversion problem (owner's words, inferred): none admitted; craigslist deliberately keeps the page plain (Fast Company, The Ringer, Smashing Magazine). Public critique: no focal point, dated, safety/scams, account friction.
3. Visitor input: no surveys, tickets or recordings. Public evidence only (press, design critiques, craigslist's own help/safety pages). **Evidence is public and qualitative.**
4. Traffic: unknown; assumed very high, so A/B tests could reach significance fast, but nothing is run here.
5. Most-heard complaint (public): "looks dated / ugly" — but users still get results. Front-load hierarchy (Phase 3) without losing density or speed.
6. Positioning docs: none published. Built in POSITIONING.md (obviously-awesome, before Phase 5).
7. Assets: live HTML, before captures, help and safety pages, real favicon (logo mark).

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence only) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| opt | obviously-awesome | done | POSITIONING.md | 2026-12-11 |
| opt | top-design | done (direction + signature) | DESIGN.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief mode: budget only, no field data) | METRICS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page only; post/reply flows out of scope) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | steve-jobs-design-review | done (self-review) | WEBSITE.md | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = search SF bay area listings; "post an ad" stays as the single transitional CTA | Most visits are buyers/seekers; search is the only box on the page and the fastest route to a listing. Posting is supply, important but rarer. |
| 12-11 | 1 | Accept qualitative + heuristic evidence (option 3) | No analytics exist for this exercise. |
| 12-11 | 1 | Attack the "no focal point" blocked artery first, not a missing link | The page has every link it needs; it lacks a first move. |
| 12-11 | 1 | Keep the full category directory on the home page | Owner stance (public interviews): density and speed are the product. Cutting categories would break regulars' habits. |
| 12-11 | 2 | Fix severity 3s now (no focal point, tiny search, mobile tabs hide categories, emoji-as-icons); backlog 1-2s | Severity order, not ease. |
| 12-11 | 3 | Introduce new tokens (no design system exists) ; colour waits for grayscale pass | Site has browser defaults only. |
| 12-11 | 4 | Repair typefaces: Instrument Serif (display) + Instrument Sans (UI), 2 families, 3 files, budget <120KB | Keeps craigslist's serif heritage (Times wordmark) but at display quality; sans for dense link lists. |
| 12-11 | pos | Category: "local classifieds" (head-to-head, existing category) | Everyone already knows the category; craigslist is the original, no education tax. |
| 12-11 | 5 | One-liner: "Find what's for sale, for rent and for hire near you, posted by your neighbours, and meet them in person." | Passes repeat-after-one-hearing in my judgement. Internal problem named: not knowing whom to trust. |
| 12-11 | 5 | No testimonials, stats or "trusted by" | craigslist publishes none I could verify; brief forbids invention. Authority = its own safety advice and age (since 1995). |
| 12-11 | 7 | Commander's Intent: "It's all here, it's local, and you meet in person." | The thing a visitor must remember. |
| 12-11 | 8 | Constraint over error: area picker is a select (no free text), empty search goes to all listings instead of an error | Make the wrong action impossible. |
| 12-11 | top-design | No emoji icons; no smooth-scroll library; no custom cursor | Emoji banned by top-design; brief forbids scroll hijacking; cursor opt-in only. |

## Next Actions
- [ ] Run EXP-001 (sentence search hero vs. current) — owner: product, P1
- [ ] Interview 10 regulars on what they search first — owner: research, P1
- [ ] Measure LCP/CLS on real devices after build — owner: eng, P2
