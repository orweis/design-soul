# Improve Website Plan

## Context
- Started 2026-12-11. Page: https://authzed.com/ (home). Unofficial concept; no owner available, so every intake and decision question is answered by me "as the owner would", from public material only.
- Mode: skills loaded from /home/user/wondelai/skills (rev 436074a) and used directly, not the Brief fallbacks.
- Intake answers (as owner):
  1. Page = home. ONE action = **Book a demo** (the only CTA the site repeats in nav, hero, mid-page and final band; Cloud and Dedicated both route to it on /pricing). Transitional = "Run SpiceDB locally" (open source, Apache-2.0).
  2. Conversion problem in owner's words: unknown. Proxy: the page says the same thing four ways (AI, managed cloud, SpiceDB, use cases) and never tells a visitor which they are.
  3. Visitor input: none private. Public, qualitative only: the page, /pricing, /products/authzed-cloud, /spicedb, /about, Hacker News comments mentioning SpiceDB (2024-2026).
  4. Traffic: unknown. Assume B2B infra volume (low-moderate) -> bold tests only, qualitative evidence accepted.
  5. Most-heard complaint (inferred): "what exactly do you sell vs. the open-source thing?" and "is it worth running another stateful service?"
  6. Positioning docs: none public; built POSITIONING.md (obviously-awesome) before Phase 5.
  7. Assets: live copy and captures in ../before/; logos downloaded from authzed.com.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | top-design (optional) | done | DESIGN.md Design Direction | 2026-12-11 |
| — | obviously-awesome (added) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief: budget only, no field data) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home only; demo form lives off-page) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | steve-jobs-design-review (optional) | done | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = Book a demo; transitional = Run SpiceDB locally | Owner's own pattern on every page; open source is the dev on-ramp. "Learn more", podcast bar, newsletter, chat bubble demoted or cut. |
| 12-11 | 1 | Accept qualitative + heuristic evidence; no A/B run | No analytics. Brief forbids invented data. |
| 12-11 | 1 | Attack the "missing link" first (visitor can't tell which offer is for them) over any blocked artery | No funnel numbers exist; the clearest public signal is message sprawl + HN "how is this different" threads. |
| 12-11 | 2 | Fix sev 3 issues now (no single message, 2 equal-weight hero CTAs, 4 repeated case-study blocks), backlog sev 1-2 | Run by severity, not ease. |
| 12-11 | 3 | New tokens rather than current system | Current system is gradient-on-dark with outline-only buttons; nothing reads as primary. Owner keeps dark ink + logo colours. |
| 12-11 | 4 | Replace current UI sans with Geist + Geist Mono (one superfamily) | Two families max (refactoring-ui), code-native voice, top-design bans Inter/system for heroes. |
| 12-11 | top-design | Signature = interactive permission check you can revoke | Screenshot-worthy AND it demonstrates the one differentiator (consistent revocation). |
| 12-11 | pos. | Category = "managed permissions database (SpiceDB)"; head-to-head inside "Zanzibar-style authorization" | Buyers already search "Zanzibar"/ReBAC; new category would pay an education tax. |
| 12-11 | 5 | One-liner chosen: "AuthZed runs SpiceDB for you, so every app and AI agent checks one permission system that's always current." | Passes repeat-after-one-hearing better than "AuthZ infra for the AI era". |
| 12-11 | 5 | Internal problem named: fear that a revoked user or agent still gets through | Site's own copy ("cannot slip through on a cached result") + HN staleness threads. |
| 12-11 | 6 | Budget: 2 font families subset latin, no JS framework, logos as SVG, no hero image | Page has no photographic LCP; text is the LCP. |
| 12-11 | 7 | Commander's Intent: "Revoked means revoked." | Concrete, testable, the one thing to remember. |
| 12-11 | 8 | Signature demo uses undo (restore) instead of confirm; button states disabled/pressed explicit | Norman: undo over are-you-sure; visible state. |
| 12-11 | all | Price "$2/hr" omitted | Published with an asterisk whose terms I could not read; leaving it out is safer than misquoting. |
| 12-11 | all | No Lenis/smooth scroll | Brief forbids scroll hijacking; top-design asks for it. Brief wins. |

## Next Actions
- [ ] Owner: replace qualitative proxies with real funnel numbers (home -> demo form -> booked) (Marketing, before EXP-001)
- [ ] Run EXP-001 hero message test (Marketing + Web, 2 full business cycles)
- [ ] Ask sales for top 5 objections from demo calls; update O/CO table (Sales)
