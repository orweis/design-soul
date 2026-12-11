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
