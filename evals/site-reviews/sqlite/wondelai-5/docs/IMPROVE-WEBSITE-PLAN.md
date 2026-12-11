# Improve Website Plan

## Context
- Page: https://sqlite.org/ home page (unofficial concept). Started 2026-12-11. Mode: skills loaded from local copies (wondelai rev 436074a); no user present, so every intake and in-phase question is answered as the owner would, from public material only.
- Intake answers (owner's voice, inferred):
  1. Page and ONE action: home page; ONE action = **download the current release (3.55.0)**. Transitional = "When to use SQLite" (fit check). Reason: Download is the only button the current page shows above the fold besides Prior Releases, and the page's job for a newcomer is "get it".
  2. Conversion problem: no analytics. Public, qualitative evidence only: the page explains *what* SQLite is in one dense paragraph but not *why to trust it in production*; developer threads keep repeating the "not for production / single writer" objection.
  3. Visitor input: none first-hand. Used sqlite.org's own pages (about, mostdeployed, testing, whentouse, lts, footprint, download), the SQLite forum and HN/DEV threads on SQLite-in-production.
  4. Traffic: unknown; assume high (the site is a top developer reference). Most visits are returning developers heading to docs, which shapes Phase 2.
  5. Most-heard complaint (from public commentary): "the site looks dated / hard to navigate", and "is it OK for production?".
  6. Positioning docs: none beyond the tagline "Small. Fast. Reliable. Choose any three." and "SQLite competes with fopen()". Built POSITIONING.md with obviously-awesome first.
  7. Assets: live copy, logo SVG and four sponsor logos downloaded from sqlite.org.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| - | top-design (optional) | done | DESIGN.md `## Design Direction` | 2026-12-11 |
| - | obviously-awesome (added before 5) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief mode) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = Download 3.55.0 | The only primary action on today's page; the outcome every later doc page assumes. "Buy support" is real revenue but serves a tiny segment; kept as a quiet secondary link. |
| 12-11 | 1 | Accept qualitative + heuristic evidence (low-evidence mode) | No analytics exist for this exercise; skill allows it. |
| 12-11 | 1 | Attack the "missing link" first: no trust/fit stage between "what it is" and "Download" | Biggest gap: proof (testing, deployment, 2050 support) lives on 3 interior pages, none linked from the fold except "most used". |
| 12-11 | 1 | Keep "Prior Releases" but demote to text link | Competing button for the ONE action. |
| 12-11 | 2 | Fix sev-3 issues now (no fold hierarchy; 28-item link list competes with the action), keep the link index for returning users | Returning developers are the majority; the Common Links box is their navigation. Cutting it would fail them. Progressive disclosure: move it below the fold as a structured index. |
| 12-11 | 2 | Search stays visible in header as a real input | Krug: goal-driven users look for search top-right. Today it's a button that opens a hidden box. |
| 12-11 | 3 | Introduce new tokens rather than reuse current CSS | Current CSS has no scale; only the brand navy #044a64 and the logo blues are worth keeping. |
| 12-11 | 4 | New pairing: Fraunces (display, serif echoes the logo's serif wordmark) + IBM Plex Sans (body) + IBM Plex Mono (code) | Logo wordmark is a serif; Plex has a mono sibling for code. Three families is over refactoring-ui's "two max" — mono is for code only, accepted. |
| 12-11 | 4 | Font budget <200 KB: 2 weights Fraunces, 3 Plex Sans, 1 Plex Mono, latin subset via Google Fonts | Phase 6 budget. |
| 12-11 | POS | Category: embedded SQL database / "replacement for fopen()", not head-to-head with client/server | The owner's own framing (whentouse.html); it makes single-file + zero-config obviously valuable. |
| 12-11 | 5 | One-liner chosen: "A complete SQL database in one ordinary file." | Passes repeat-after-one-hearing; true; concrete. |
| 12-11 | 5 | Internal problem named: "worrying whether your hand-rolled file format survives a crash" | The data-loss fear is what the testing/ACID proof answers. |
| 12-11 | 5 | No guarantees, no "join N customers" | Limits: nothing the owner doesn't publish. StoryBrand's Agreement Plan uses the owner's real commitments instead: public domain, support to 2050, backward-compatible file format. |
| 12-11 | 7 | Commander's Intent: "Your database is just a file — and it's the most tested file format code you'll ever ship." Human-scale stat: 590x more test code than library code. | Unexpected + concrete + credible, all from testing.html. |
| 12-11 | 8 | Constraint over error: search input has a label and a submit; download CTA states version, date and size | No forms besides search; the "error" risk is downloading the wrong package — CTA goes to the download page, which lists packages, rather than a direct file. |
| 12-11 | build | Signature moment = 591-cell grid (1 library cell, 590 test-code cells) | top-design: screenshot-worthy, and it is the proof, not decoration. |

## Next Actions
- [ ] Run EXP-001 (new home vs current) — owner: site maintainers, P1
- [ ] Add a one-question exit poll on download.html ("What almost stopped you?") to replace public-evidence objections with first-hand ones — P2
- [ ] Re-verify the 590x figure against the next testing.html revision before each release — P2
