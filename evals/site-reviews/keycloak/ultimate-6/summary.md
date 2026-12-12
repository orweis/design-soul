# Summary: Keycloak home page (round 6, ultimate-design)

Status: final (one revision after the outside critique in `ultimate-6/critique/review.md`). Draft captures are in `ultimate-6/draft/`; the final captures are `after6/after6-*`.

**Idea.** Users sign in to Keycloak, not to each app → every app on the page redirects to one sign-in card.

**Signature object.** Keycloak's sign-in card (white, blue top rule, on the brand's low-poly triangle banner), with three example apps (`webshop`, `intranet`, `payroll-api`) wired into it.
- Opening (first screen): apps "redirecting…" on dashed lines into the card, and the return stub "webshop, back, waiting" on the right. The card's title is the headline. Its fields are blank and its Sign In button is inert. Get started sits directly under the card.
- Decisive (peak, ~60% down): "13k clients. One sign-in page." 13,000 visible squares (CERN's published client count), one of them ringed as "one application", converge on lines into one card that carries CERN's mark and its own sentence.
- Answered (ending): the same composition at the same size. The apps and the return are lit cyan, "signed in" and "back, signed in". The card holds the real docker command, with Get started where Sign In was.
Middle states: the redirect drawn in three steps; the card taken apart and annotated; directories and identity providers wired into a small card; the real sign-in page "as it ships" beside the consoles.

**One action.** Get started (getting-started guides). The old first screen had 11 exits (5 nav, stars, Get Started, Download, 3 news). Download and docs are text links; all nav, stars and news kept.

**Objections and proof.** Effort: real docker command + redirect steps (rung 5). Fit: LDAP/AD, OIDC/OAuth/SAML, social, Kerberos, themes, their own diagrams (rung 5). Trust: CERN 300k users/13k clients, BRZ 2M+/130+ services, Hitachi FAPI, 4 more case studies with real logos (rung 1). Price: Apache License 2.0 (rung 3). Control: real admin and account console screenshots (rung 5). Timing: unanswered beyond the news strip.

**Kept / cut / merged.** Kept: logo, icon, triangle banner (amplified: opening, peak, ending), nav, stars badge, Get Started, Download, news strip, three real screenshots, two diagrams, CNCF line and logo, legal text verbatim. Merged: the long feature prose and the twelve-tile grid became six annotations on the card, then a two-row band of six led by Realms. Retired and replaced: the identity-brokering and user-federation diagrams, which included a stale Google+ button. They were redrawn in code as pills wired into a card, with the same names. Kept: the protocol marks (dia-protocols.png), now under annotation 1. Added: case-study proof from keycloak.org/case-studies.

**Critic.** Word: composed, with a stacked middle (overall 7, "much better" than the old page). The thing to protect was the pairing of the first and last frames; it was kept, and strengthened with the return stub.
1. *Redraw the lower half of the features frame in the hero's language; cut the old diagrams.* Done: the pill-and-wire drawing into a small card, the two-row feature band, and the diagrams retired. The shipped sign-in screenshot was not deleted (it is on the Keep list); it moved beside the consoles.
2. *Make the hero form read as a picture; use the right third; keep "redirecting…" on the phone.* Done: blank fields, an inert Sign In, the action under the card, the card centred, the return stub on the right, and the phone labels kept. Partly declined: the critic asked that only the nav's Get started remain a button. Instead the nav button became an outline and the one primary sits under the card, so the action stays prominent on the first screen.
3. *Make the CERN grid read as apps; give the quote CERN's mark.* Done: larger squares, one ringed as "one application", converging lines, and the CERN logo at the head of the card. The ringed cell was not given our example app names, because that would imply CERN runs them.
Also fixed: one box treatment for the flow, the heading wrap on note 5, the consoles' alignment, the ragged proof row, and the BRZ and Hitachi weight. Declined: rewording the footer line, which the trial brief requires verbatim.

**Pictures.** All real files from keycloak.org (logo, icon, banner, three screenshots, the protocol marks, CNCF and case-study logos). Drawn in code: the sign-in cards, the redirect and return wires, the source pills and wires, the 13,000-square field and its converging lines. Generated: none.

**Derived figures.** CERN's published "13k clients", drawn as 130 × 100 = 13,000 squares ("13k" read as 13,000).

**Skills used.** Design Soul (look.js; material.md Finding/Keep/True; idea.md; score.md 1–4; space.md 1–4, 8; pictures.md; builders.md conflict table); cro-methodology (Quick Diagnostic ONE-action row; O/CO); obviously-awesome (Step 1); storybrand (2. Has a Problem); made-to-stick (3, 4); top-design (Design Process 1–2; Layout); Hallmark (custom route, Floor, lint run twice). Not used: Impeccable (not an app surface); steve-jobs-design-review and ux-heuristics checks done by hand (phone, menu, copy-button failure state, no-JS, reduced motion).

**Motion.** The draft's lighting-on-scroll at the ending was removed: full-page captures could catch it unlit. The one authored moment now runs the opening's redirect dashes toward the card, four times only, and not at all under reduced motion.

**Finish list.** True: every figure and name is on the True list. Kept: the Keep list, with the two diagrams retired for a named replacement. Visitor text: no maker notes except the required footer line. Phone: one-row header, the menu works, the object and the action are on the first screen, no overflow. Reduced motion and no-JS: complete, with the ending lit by default; the copy button appears only with a clipboard and says "Select and copy" if copying fails. Whole: no missing files. Hallmark confirm run: 3 FAILs remain. Two are rule 58 (hero text blocks, words per screen), recorded override. One is the inert Sign In's contrast, raised after that run to ink-2 on grey and not re-linted.

**Overrides.** Hallmark 82 (one mark per thing) waived: the signature rule asks for the count to scale. Hallmark 58 (hero text blocks, words per screen) still FAIL: the hero is the sign-in card and the middle carries the twelve features; its waiver is rejected as Floor. Hallmark 7b pure white: the card is the product's white. Off-scale spacing REFLEXes left. Material.md's "date on a changing number" vs honesty.md's "no 'read on' notes": the 38.3k badge is shown undated, as the site shows it.

**Not checked.** Screen readers; real keyboard pass beyond focus styles; contrast on every pixel of the triangle ground (labels sit on scrims or white); the case-study links on cncf.io were not opened; font loading offline (falls back to system-ui).
