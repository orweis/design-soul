# WEBSITE.md — keycloak.org home

**Evidence note:** all evidence below is public and qualitative: the live home page (captured Dec 2026), keycloak.org/guides, /getting-started/getting-started-docker, /downloads, /community, /case-studies. No analytics, heatmaps, surveys or visitor research. GitHub Issues/Discussions could not be fetched from this session. Objections marked *(assumed)* are my inference, not visitor words.

## Funnel
Land on home → understand what it is → run it locally (Docker/Podman/OpenJDK guide) → create realm + user → secure first app → production (TLS, DB, hostname guides) → contribute / case study.
- Blocked artery: home → run it. The hero offers two equal buttons; "Get Started" goes to a 40-link guides index, not to a first command.
- Missing link: proof. Case studies exist (CERN, BRZ, Hitachi, GSMA, Breuninger…) but are not linked from home or nav.

## Conversion Elements
| Element | Before | After |
|---|---|---|
| Value prop | "Open Source Identity and Access Management" (category label) | "Stop writing login code." + one-sentence what/how |
| Direct CTA | Get Started + Download, equal weight | Copy-able `docker run` command + "Open the Docker guide" |
| Transitional CTA | none | "Read how CERN runs it" / case studies |
| Proof | CNCF logo at footer | CERN, BRZ, Hitachi figures from keycloak.org/case-studies, CNCF incubating, Apache 2.0 |
| Plan | none on home | 3 steps lifted from the real Docker guide |

## O/CO table (Big 5)
| Objection | Source | Counter on page | Where |
|---|---|---|---|
| Trust: "Is this serious enough for production?" | case-studies page exists, but not on home | CERN 300k users / 13k clients; BRZ 2M+ users, 130+ services; CNCF incubating | right under hero |
| Price: "What's the catch?" *(assumed)* | | Apache 2.0, self-hosted; no price claims | hero eyebrow + open section |
| Fit: "Will it work with our LDAP/AD and existing apps?" | feature text | "Connect what you already have" group: LDAP/AD, OIDC/SAML brokering, custom user stores | capabilities |
| Timing: "Why not later?" | | Failure stakes: each new app adds another login to maintain | problem section |
| Effort: "Too big / too hard to start" *(assumed)* | 19-block feature page | one command, 3-step plan from the guide | hero + plan |

## Audit Findings
| Issue | Severity 0-4 | Fix | Status |
|---|---|---|---|
| No single first action; Get Started vs Download equal | 3 | One command + one button; Download as text link | done in concept |
| Hero states a category, not an outcome | 3 | Outcome headline + one-liner | done |
| No proof on home | 3 | Proof band with published case-study figures | done |
| 7 prose sections + 12-tile grid repeat the same features | 2 | Merge into 4 groups, ~40% of the words | done |
| News bar takes the second screen band | 2 | Move news to bottom, 3 links | done |
| Font Awesome + Bootstrap CSS for a static page | 2 | Hand CSS, no icon font | done |
| Polygon gradient background competes with type | 1 | Flat graphite | done |

## Final review (top-design rubric + steve-jobs-design-review)
Top-design before fix: Typography 7, Composition 7, Motion 6, Color 6, Details 7 → **6.65**. Quick Diagnostic yes: hero type, screenshot-worthy section, blur read, custom easing, asymmetry, load choreography, CLS/LCP plausible, motion has a reason, focus states = 9/12 → band 7-8. No: invented colours (logo cyan is inherited), weighted scroll (refused: brief bans scroll hijacking), custom cursor (opt-in only).

# Design Review: keycloak.org home (concept)
**Verdict:** NOT DONE (score 7/10) → after fix 9/10
**The One Thing:** get a developer to run Keycloak locally.
**Keeps its promise?** Desktop yes. Phone no: the `docker run` block wrapped mid-flag into 8 ragged lines; the object of the ONE action was unreadable.
**Cut list:** polygon hero, giant logo graphic, news bar above fold, 7 prose sections + 12-tile grid, Download as a peer button, Font Awesome.
**Fix list:** 1) phone command block: 11.6px mono, line-per-flag, no wrapping, short label, "Copy" button (FIXED). 2) H1 tracking -0.045em made letters touch (FIXED, -0.032em). 3) "13,000 applications." broke across two lines in the proof (FIXED). 4) Plan section leaves empty space under the screenshot (logged). 5) No search on home (logged).
**Back of the fence:** copy failure path says "Select and copy"; reduced motion shows final state; no-JS shows all apps signed in.
After fix: top-design Typography 7.5 → total **6.8**.
