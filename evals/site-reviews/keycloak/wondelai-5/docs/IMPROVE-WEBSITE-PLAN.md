# Improve Website Plan — keycloak.org home page (unofficial concept, round 5)

Mode: skills loaded from /home/user/wondelai/skills (rev 436074a). No live user; I answered every question as the site owner would, from public material only. Evidence is public and qualitative.

## Intake (answered as owner)
| Q | Answer | Reason |
|---|---|---|
| Page / ONE action | Home page. ONE action: **start Keycloak locally** (copy the `docker run` command / open the Docker getting-started guide). | The project has no sign-up or sales funnel; adoption starts when a developer runs the server. Everything else (docs, download, community) follows that. |
| Conversion problem + evidence | Visitors are told *what category* Keycloak is, not *what it removes from their work*. No analytics available; evidence = the page, guides, case-studies page. | Public only. |
| Visitor input | None first-hand. GitHub search and Discussions could not be reached from this session (403). Case studies on keycloak.org stand in for customer language. | Honest gap. |
| Traffic | Unknown; assume high (38.3k GitHub stars shown in header). Tests could reach significance on the hero. | Badge on live site. |
| Most-heard complaint | Assumed: "it's big and complicated to start" (feature-list page reinforces it). | Inferred from page structure, flagged as assumption. |
| Positioning docs | None published. Built POSITIONING.md with obviously-awesome. | |
| Assets | Live copy, logo.svg, three real UI screenshots, case studies page. | |

## Phases
| # | Phase | Skill | Status |
|---|---|---|---|
| 1 | Diagnose | cro-methodology | done (public, qualitative evidence) |
| 2 | Usability | ux-heuristics | done |
| 3 | Visual hierarchy | refactoring-ui | done |
| 4 | Typography | web-typography | done |
| — | Visual ambition | top-design (optional phase, after 4) | done |
| — | Positioning | obviously-awesome (before 5) | done |
| 5 | Message | storybrand-messaging | done |
| 6 | Speed | high-perf-browser | done (brief mode: budget only, no field data) |
| 7 | Stickiness | made-to-stick | done |
| 8 | Errors | design-everyday-things | done |
| — | Review | steve-jobs-design-review + top-design rubric | done (see WEBSITE.md Final review) |

## Key Decisions
| # | Phase | Question | Decision | Reason |
|---|---|---|---|---|
| 1 | 1 | ONE action? | Start Keycloak locally (command + Docker guide). "Download" demoted to a text link and nav. | Two equal buttons (Get Started / Download) split intent; Download leads to a page of ZIPs, Maven coords and operators — the wrong first step for a newcomer. |
| 2 | 1 | Blocked artery or missing link first? | Missing link: the page never shows *how small the first step is* and never shows proof. | Before page has zero proof except a CNCF logo at the bottom, while keycloak.org/case-studies has CERN (300k users) and BRZ (2M+ users). |
| 3 | 1 | Accept qualitative evidence? | Yes. | No analytics. |
| 4 | 2 | Fix order | By severity: sev-3 (no clear first step; 19 equal-weight feature blocks) before sev-2 (news bar above content, long paragraphs). | Rule says severity, not ease. |
| 5 | 3 | Existing tokens or new? | New tokens. Brand anchors kept: logo greys and logo cyan #00b8e3. | Bootstrap defaults + polygon gradient hero carry no system. |
| 6 | 4 | Keep typeface? | Replace. Display: Bricolage Grotesque; body: IBM Plex Sans; code: IBM Plex Mono. | Live page is Inter-like sans in one size band; top-design bans Inter for hero type; Plex has a matching mono for the command. |
| 7 | 4 | Font budget | <200KB, 5 files max, display=swap, text subset for display face. | web-typography + Phase 6. |
| 8 | OA | Category | Subcategory: **self-hosted, open-source identity and access management**. | Head-to-head "IAM" lets SaaS vendors set the criteria; "self-hosted open source" is what every published case study emphasises (gov, research, banks, health). |
| 9 | 5 | One-liner | "Keycloak gives every app you run sign-in and single sign-on — on your own servers, over open standards — so you never write login code again." | Passes repeat test better than the category label. |
| 10 | 5 | Internal problem to name | "Login is the code you're most afraid of getting wrong." | Developers' fear is owning security-critical code, not lacking features. |
| 11 | 7 | Commander's Intent | **Stop writing login code. Run one server; every app signs in through it.** | Concrete, actionable, true. |
| 12 | 7 | Human-scale stat | CERN: "300,000 people, 13,000 applications, one sign-in" (from Keycloak's case-studies page). | Sinatra test: if CERN runs on it, it scales for you. |
| 13 | 8 | Constraint vs error message | Copy button copies the exact command (no retyping); visible "Copied" feedback within 0.1s; command wraps, never truncates. | The one error a visitor can make on this page is mistyping the command. |
| 14 | TD | Signature moment | "Sign in once" cascade: the real Keycloak login screen, then six app tiles light up in turn. | Shows SSO instead of describing it. |
| 15 | Cut | What goes | Polygon hero, giant logo graphic, news bar above the fold, 7 prose feature sections + 12-icon grid (merged into 4 groups). | Steve Jobs "say no"; ux-heuristics "half the words". |

## Next Actions
- [ ] Owner: web team — validate the hero with a 5-second test (P1)
- [ ] Owner: web team — run E1 from EXPERIMENTS.md (P1)
- [ ] Owner: maintainers — gather 5 short quotes from case-study teams for proof at the plan step (P2)
