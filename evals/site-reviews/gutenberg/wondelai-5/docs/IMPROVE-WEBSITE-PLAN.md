# Improve Website Plan

## Context
- Site: Project Gutenberg home page, https://www.gutenberg.org/ (unofficial redesign concept).
- Mode: skills loaded from /home/user/wondelai/skills (rev 436074a). No user present: every "ask the user" answered by me as the owner would, from public material only.
- Evidence: public and qualitative only (the page, About, FAQ, a book page, help pages, one web search). No analytics, no visitor research, no traffic figures.

## Phase Status
| # | Phase | Skill | Status |
|---|---|---|---|
| 1 | Diagnose (GATE) | cro-methodology | done (qualitative evidence only) |
| 2 | Usability friction | ux-heuristics | done |
| 3 | Visual hierarchy | refactoring-ui | done |
| 4 | Readability | web-typography | done |
| - | Visual ambition | top-design (pass 1) | done |
| - | Positioning | obviously-awesome | done |
| 5 | Message | storybrand-messaging | done |
| 6 | Speed | high-perf-browser | done (brief only, no lab trace of live site) |
| 7 | Stickiness | made-to-stick | done |
| 8 | Errors | design-everyday-things | done (home page only; search results page out of scope) |
| - | Review | top-design + steve-jobs-design-review | done |

## Key Decisions
| # | Question (from skill) | Answer as owner | Reason |
|---|---|---|---|
| I1 | What is the ONE action? | **Find a book and open it** (search box, "Find a book"). | The FAQ mission is distribution of eBooks; every book page leads with "Read online now". Donate is the organisation's need, not the visitor's job. |
| I2 | Conversion problem + evidence? | No numbers. The home page leads with a stale outage message and splits attention across ~60 links in 10 boxes. | Captured page + before-text. |
| I3 | Real visitor input? | None private. Public proxies: the book page now carries a long Send-to-Kindle walkthrough; help pages exist for "where did my file go". Treated as evidence that format/device is the top effort objection. | Book page 1342, help/mobile, web search. |
| I4 | Traffic? | Unknown; assume high (P&P alone shows 43,410 downloads in 30 days on its page). A/B tests can reach significance on the home page. | Book page. |
| I5 | Most common complaint? | "Looks dated / I can't tell where to start". | Inferred from the page: no hierarchy below the H1. Flagged as a guess. |
| I6 | Positioning docs? | None; created POSITIONING.md. | |
| P1-1 | Cut competing CTAs? | Yes. Header keeps Donate as a quiet secondary; PayPal badge, duplicate Donate buttons, two social link sets merged into footer. | cro: one action. |
| P1-2 | Blocked artery or missing link first? | Missing link: there is no "how reading works" step between home and the book page; the home page never says "read in your browser, no app". | O/CO Effort row. |
| P1-3 | Accept qualitative evidence? | Yes. | No analytics. |
| P2 | Which severity-3/4 fixed now? | All severity 3: buried search on mobile (icon only), outage notice as lead, no reading path. Fix by severity. | |
| P3 | New tokens or current system? | New tokens. Current CSS has no scale; keep the logo and the teal/gold family as continuity. | |
| P4 | Keep typefaces? | Replace Arial/Helvetica with Newsreader (text + display, one variable family) and IBM Plex Mono for one signature passage only. Budget < 200 KB. | Library = long reading; serif with optical sizes. |
| TD | Signature moment? | The 1971 teletype line: the Declaration of Independence typed in capitals, set in mono, re-set below in book type, linking to eBook #1. | It is true (FAQ), unique to PG, and makes "free forever" concrete. |
| OA | Market category? | Head-to-head in "free ebook library", leaning on being the original (1971) and no-account/no-app. | |
| P5 | Which one-liner? | "Project Gutenberg is a library of 79,824 free eBooks. No account, no app, no fee — read in your browser or on any e-reader." | Uses their own published words. |
| P5b | Internal problem to name? | "Not knowing if it will work on my device / feeling I need an account or app." | Effort objection. |
| P6 | Triage LCP first? | No; page renders. Ship light: system of one serif family, covers lazy below the fold, width/height on every image. | |
| P7 | Commander's Intent? | "Every book here is free to read, now, and always will be." | Their phrase "always will be" (About). |
| P8 | Constraint vs error message? | Search: required field + suggestion chips so an empty search can't happen; label stays visible. | |
| SR | Self-review largest fix | See summary5.json self_review. | |

## Next Actions
- [ ] Owner: web team — run EXP-001 (hero search + reading promise) vs current home. P1.
- [ ] Owner: web team — retire outage banner once newsletter explains it. P1.
- [ ] Owner: volunteers — add a real reader quote only if one is published with permission. P3.

## Self-review (top-design rubric + steve-jobs-design-review)
- Before fix: top-design 6.9/10 (Type 8, Composition 7, Motion 5, Color 7, Details 7; diagnostic 10/12). Steve Jobs 6/10 (4/7: not experienced cold by a real reader, no real-device demo, search-results/empty states not designed).
- Largest problem: the signature 1971 band was undersized (mono line 48px, held to 20ch, in a 9/3 split with the cover) so the one screenshot moment read as a caption, not a moment.
- Fix: mono line full-width up to 76px in two set lines, serif re-set at 84px directly under it, typed reveal on entry (IntersectionObserver, off under reduced motion, visible by default), story and cover moved below. Also removed lazy-loading (blank covers in full-page captures) and cut the phone shelf to 6 books.
- After fix: top-design 7.4/10 (Type 9, Composition 7, Motion 6, Color 7, Details 7). Steve Jobs unchanged at 6/10: the failing rows need real users and the real search page.
