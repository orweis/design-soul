# Summary: Keycloak home page (round 6, ultimate-design)

Status: draft, critique packet ready. Packet: `ultimate-6/critique/`. Waiting for the outside review; no self-review counted as critique.

**Idea.** Users sign in to Keycloak, not to each app → every app on the page redirects to one sign-in card.

**Signature object.** Keycloak's sign-in card (white, blue top rule, on the brand's low-poly triangle banner), with three example apps (`webshop`, `intranet`, `payroll-api`) wired into it.
- Opening (first screen): apps "redirecting…" on dashed lines into the card; the card's title is the headline; example fields `myuser`; Get started where Sign In sits.
- Decisive (peak, ~60% down): "13k clients. One sign-in page." 13,000 squares (CERN's published client count) funnel into one card holding CERN's own sentence.
- Answered (ending): same composition, same size; apps lit cyan "signed in", the card holds the real docker command and Get started.
Middle states: the redirect drawn in three steps; the card taken apart and annotated (the twelve-feature list); the real sign-in screenshot "as it ships".

**One action.** Get started (getting-started guides). The old first screen had 11 exits (5 nav, stars, Get Started, Download, 3 news). Download and docs are text links; all nav, stars and news kept.

**Objections and proof.** Effort: real docker command + redirect steps (rung 5). Fit: LDAP/AD, OIDC/OAuth/SAML, social, Kerberos, themes, their own diagrams (rung 5). Trust: CERN 300k users/13k clients, BRZ 2M+/130+ services, Hitachi FAPI, 4 more case studies with real logos (rung 1). Price: Apache License 2.0 (rung 3). Control: real admin and account console screenshots (rung 5). Timing: unanswered beyond the news strip.

**Kept / cut / merged.** Kept: logo, icon, triangle banner (amplified: opening, peak, ending), nav, stars badge, Get Started, Download, news strip, three real screenshots, two diagrams, CNCF line and logo, legal text verbatim. Merged: the long feature prose and the twelve-tile grid became six annotations on the card plus six short notes below. Added: case-study proof from keycloak.org/case-studies. Cut: the protocols diagram (dia-protocols.png; its content is annotation 1).

**Pictures.** All real files from keycloak.org (logo, icon, banner, screenshots, diagrams, CNCF and case-study logos). Drawn in code: the sign-in card (labelled "Example"), redirect wires, the 13,000-square field, the funnel. Generated: none.

**Derived figures.** "13k clients" (CERN, published) drawn as 200 × 65 = 13,000 squares; "13k" read as 13,000.

**Skills used.** Design Soul (look.js; material.md Finding/Keep/True; idea.md; score.md 1–4; space.md 1–4, 8; pictures.md; builders.md conflict table); cro-methodology (Quick Diagnostic ONE-action row; O/CO); obviously-awesome (Step 1); storybrand (2. Has a Problem); made-to-stick (3, 4); top-design (Design Process 1–2; Layout); Hallmark (custom route, Floor, lint run twice). Not used: Impeccable (not an app surface); steve-jobs-design-review and ux-heuristics checks done by hand (phone, menu, copy-button failure state, no-JS, reduced motion).

**Overrides.** Hallmark 82 (one mark per thing) waived: the signature rule asks for the count to scale. Hallmark 58 (hero text blocks, words per screen) still FAIL: the hero is the sign-in card and the middle carries the twelve features; its waiver is rejected as Floor. Hallmark 7b pure white: the card is the product's white. Off-scale spacing REFLEXes left. Material.md's "date on a changing number" vs honesty.md's "no 'read on' notes": the 38.3k badge is shown undated, as the site shows it.

**Not checked.** Screen readers; real keyboard pass beyond focus styles; contrast on every pixel of the triangle ground (labels sit on scrims or white); the case-study links on cncf.io were not opened; font loading offline (falls back to system-ui).
