# Improve Website Plan

## Context
- Site: Internet Archive home page, https://archive.org/ (unofficial redesign concept, round 5). Started 2026-12-11.
- No owner present: every intake and phase question answered by me as the owner would, from public material only (live home page, /about/, help.archive.org, blog donation FAQ, banner copy).
- Intake answers:
  1. Page: home (`/`). ONE action: **search the Archive from one box** (a web address goes to the Wayback Machine, words go to collection search).
  2. Conversion problem (owner's words, inferred): the home page splits visitors across two search boxes, a full-width donation appeal, 2 nav bars and 24 collection tiles; the Archive itself publishes a help article "New to Archive.org? Here is an overview of the Homepage" and puts "How do I find old web pages?" in its home carousel. No analytics.
  3. Visitor input: none private. Public, qualitative only (help-centre topics, banner copy, about page, search results). Stated plainly in WEBSITE.md.
  4. Traffic: very high (about page: "serves millions of people each day"). A/B tests would reach significance fast; none run here.
  5. Most-heard complaint (inferred): "I don't know where to start / which search box to use".
  6. Positioning docs: none public beyond mission "Universal Access to All Knowledge". Built in POSITIONING.md.
  7. Assets: live copy, about page facts, real logo SVGs (extracted from the live header).

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| - | top-design (optional, signature) | done | DESIGN.md Design Direction | 2026-12-11 |
| - | obviously-awesome (pre-5) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief mode) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| - | steve-jobs-design-review (self-review) | done | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = search from one box | A library's value is reached by finding something; the live page already leads with search twice. Donation is the money metric but only follows value received; asking first (current banner) taxes every visit. |
| 12-11 | 1 | Accept qualitative + heuristic evidence | No analytics available; traffic is high so the first test can settle it quickly. |
| 12-11 | 1 | Attack the blocked artery (fold) first, not a missing link | Fold carries 100% of traffic and is split three ways (banner, Wayback box, site box). |
| 12-11 | 1 | Cut competing CTAs: merge two search boxes; demote donation from top modal banner to a page section + header link | "A page with three CTAs has no goal." Donation stays visible, not removed. |
| 12-11 | 2 | Fix sev-4/3 now (two search boxes, mystery-meat number icons, donation banner pushing search below fold on mobile); backlog the 24-tile collection wall (sev 2) as a 6-item shelf | Severity order, not ease. |
| 12-11 | 3 | New tokens rather than current system | Current page mixes 3 greys, Bootstrap blue links, Wayback red, banner yellow; no scale to fix within. |
| 12-11 | 4 | Replace system/Helvetica stack with Instrument Serif (display) + Instrument Sans (text); 2 families, <200KB, swap | Library voice: serif for the moment, sans to live with. |
| 12-11 | pos | Category = free public library (not "search engine", not "web archive tool") | Library frame makes "free", "borrow", "privacy" and "non-profit" obvious; the about page uses it. |
| 12-11 | 5 | One-liner chosen: "The internet forgets. The Archive keeps a copy." | Passes repeat-after-one-hearing; true per about page ("at least 2 copies of everything"). |
| 12-11 | 5 | Internal problem to name: the small panic of a dead link / a thing you can't find again | Only internal problem visible in public material (help topics on finding old pages). |
| 12-11 | 5 | Direct CTA = "Search"; Transitional CTA = "Save a page now" (Save Page Now) ; Donate as tertiary | Transitional keeps people who arrived without a target; donate keeps funding visible. |
| 12-11 | 7 | Commander's Intent: "If it was on the web, look here first." Human-scale stat: 3,700 books scanned a day = about one every 23 seconds | Derived arithmetic from the about page; labelled as average. |
| 12-11 | 8 | Constraint over error message: one box detects a URL and routes it; no "which box?" choice | Makes the wrong-box slip impossible. |
| 12-11 | top-design | Signature moment = the 30-year ruler under the search: 1996 to today, one tick per year, the field reads as a time machine | Screenshot-worthy, true (30 years of web history), and it IS the ONE action, not decoration. |
| 12-11 | top-design | No custom cursor, no smooth-scroll library | Brief forbids cursor/scroll hijack; perf brief. |

## Next Actions
- [ ] Run EXP-001 (single box + ruler hero vs current fold) (web team, first)
- [ ] Verify all collection figures with the data team before launch (owner: comms)
- [ ] Field CWV measurement on the build (owner: web team)
