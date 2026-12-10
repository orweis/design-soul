# Review: Keycloak home page (unofficial concept)

All roles below were done by the lead in one context. This harness has no Agent or Task tool. Every "blind" step is **self-review**, and the blind read-back is compromised (see below).

## Soul statement, four lines (tiers)
- **Who:** a developer or platform engineer about to write another login form for another app (tier 2+5, inferred-high / inferred-low for the moment).
- **Job:** one sign-in for all their apps, on a server they run, so no app stores passwords (tier 2, inferred-high).
- **Their words:** "Users authenticate with Keycloak rather than individual applications." (tier 2, observed).
- **One detail:** one `docker run … keycloak:26.8.2 start-dev` ends at "Sign in to your account" on localhost:8080 (tier 2, observed).

## Picks block (Hallmark, custom route)
**Hallmark · v2.0.0**
- **Idea** · The page your users sign in on is the product: show the command and the sign-in page it starts, first.
- **Look** · paper near-white tinted cool (from the site's white); ink blue-grey (from the mark's dark grey); accent the mark's cyan, only on ink; links deep cyan-blue; the site's own facet banner as the one saturated block. Antonio 700 (display, condensed), Red Hat Text (body: the face the product's own screens render in), Red Hat Mono (commands only).
- **Chrome** · nav: edge-aligned bar, the mark as supplied, five links, GitHub stars badge · footer: a plain colophon, CNCF line and mark, the five links, legal verbatim.
- **Hero** · split: head on paper (5 cols, anchored to the foot), the captured sign-in page on the facet block (7 cols), the docker command rule across the foot.
- **Signature** · the real Keycloak sign-in page at localhost:8080 above the one command that starts it.
- **Sections** · Hero · News · Login once to multiple applications · Admin Console · Account Management Console · Identity Brokering and Social Login with User Federation · Standard Protocols with Authorization Services · Features · Start Keycloak (routes) · Footer.
- **Material** · real: every fact, link and screenshot from keycloak.org and its Docker, Podman, OpenJDK, Kubernetes, OpenShift guides · pictures: captures served by keycloak.org (screen-login, screen-admin, screen-account, three diagrams, CNCF logo) · absent: customers, logos, testimonials, metrics.
- **Sweep** · Floor 0 FAIL · Reflex 0 open, 4 waived (59, 77, 79, 49b) · 1 dismissed (19, legal text) · 1 WARN open (58: 84 words in the protocols screen, confirmed, left) · hero-review: in-thread, fix, 2 findings, 2 resolved · finish-review: in-thread, fix, 4 findings, 3 resolved 1 unresolved.

Stamp, waivers and critique are at the top of `after/styles.css`. Hallmark log: `after/.hallmark/log.json`. Brand spec: `after/.hallmark/brand-spec.md`. Render-tier shots: `after/.hallmark/shots/`.

## First-screen gate (stage 6), self-review
- Five-second read: "an open-source login server; you run a command and get a sign-in page; Get Started." Pass (self).
- Swap test: the sign-in screenshot, the facets and the Keycloak image tag make it unusable by Okta, OpenFGA, Cerbos, OPA, Casbin, Permit. Pass.
- Idea visible, leads on: the command rule leads to the dated news. Pass.
- Headline, sentence, main action visible at 1280x800 and at 390: pass (render tier 44b; `after-mobile-fold.png`).
- Generated baseline: no dark ground, no orb, no padlock, no bento, no fake terminal (the window is a real capture). Pass. **But** the split hero (head left, picture right) is the commonest hero shape and is on Hallmark's "page you would make anyway" list. Kept, because the product's own page beside its sentence is the demonstration; recorded as the weakest structural choice.

### Hero review (in-thread, Hallmark `review-hero.md` run against myself)
`fix`. 1) the headline broke mid-word at 1280 and 375 ("authentica/te") → display clamp reduced so "authenticate" fits: resolved. 2) 187px dead band under the hero copy at 1440 → copy anchored to the foot so the headline sits on the command rule: resolved on the eye, gate 79 still measures 174px and is waived on the record.

## Read-back (stage 7)

### Blind reader: compromised, self-review
- Masked render made (`scratchpad/masked`, wordmark → "PRODUCT", name → "Product"). **The mask leaks**: the captured sign-in screenshot's browser tab says "Sign in to Keycloak", and the command carries `KC_BOOTSTRAP_…`. Any reader would name Keycloak from those. And the reader is the lead, who wrote the brief. The result below is not evidence.
- 1. "An open-source sign-in server for developers: you run one container and your apps send users to its login page. Next: Get Started." 2. Keycloak (the tab title, the KC_ variables, the facet banner). 3. Believes apps should not hold login; left out logos, metrics, AI, pricing. 4. Eye: headline → sign-in window → command → buttons; the buttons come last, acceptable. 5. Remember: the login window on the red-blue facets. 6. Habit: the split hero; doubted facts: none.
- Second pass with intent card: idea found in the first screen and in the ordinary place named in advance (the closing routes table with 26.8.2 and the same command); own choice, the 404 ("This page is not here. The guides and docs are."): present but plain. Never list: no AI anywhere (found); no logo wall (news strip in its place, found); no padlock icons (feature index has none, found); mono only on commands (found); light ground (found). Irregularity: the facets returning at the close are the sanctioned exception.
- Compared with the current site, the old one did better: it said "Open Source" in the largest type; this concept says it only in the title tag, the GitHub badge and the CNCF line. It also had icons that made the 12 features scannable.

### Blind judge on the sketches: self-review (see intent.md).

### Task walk: Playwright, run by the lead (a Playwright script in the session scratchpad)
Task, in the visitor's words: "I want to try Keycloak on my machine."
| Where | What happened | What should have happened | Disposition |
| --- | --- | --- | --- |
| Desktop, keyboard only | 29 stops in DOM order: mark, five nav links, stars, Get Started, Download, Start Keycloak on Docker, news, … footer. Every stop has a 2px solid ring. | same | pass |
| 320 and 390 | No horizontal scroll (scrollWidth 320 / 390). The full command wraps and stays readable. | same | pass |
| 390, touch targets | Nav, news, routes and footer links were 18 to 22px tall (under WCAG 2.2 24px). | at least 24px | fixed: padding on standalone links; re-measured at 320 and 390: no standalone link under 24px |
| Hero image blocked | Alt text prints on the facet block; headline, actions and command intact. | same | pass (alt text sits on the facets, legible but crude) |
| Text at 200% (390) | No horizontal scroll; "authenticate" breaks mid-word (overflow-wrap is required by the Floor). | whole word | recorded, not fixed |
| Long news title | No overflow at 320. | same | pass |
| Reduced motion | No authored motion; base honours it. | same | pass |
| Console / requests | 0 errors, 0 failed requests from file:// (Google Fonts reachable). | same | pass |
| Links | All hrefs absolute to keycloak.org, github.com, linuxfoundation.org, as on the live site. Not clicked through (would leave the file). | — | not followed |
| Copy the command | No copy button (none on the live site's home either). | — | preference, not added |

### Finish review (in-thread, `review-finish.md` against myself)
`fix`. About: an open-source login server shown through its own screens. Remember: the sign-in window on the facets. 1) Seen before: the split hero; unresolved by choice. 2) The "Start Keycloak" head in near-white on the light facets risked contrast: changed to ink: resolved. 3) Close buttons on the facets: put on an ink plate: resolved. 4) Feature index read as a template grid of 12 with hairlines: cut to the six features no section covers, set in the display face, no rules: resolved. Carried: the idea is in the hero and the close; the middle sections are the product's other two screens, so it carries, though quieter. Copy check: "Features" and "Admin Console" are heads a competitor could set unchanged; they are the subject's own nouns.

## The four checks
- **True:** pass, with notes. Every fact, link and image traces to keycloak.org (home, Docker/Podman/OpenJDK/Kubernetes/OpenShift guides, Downloads). The GitHub stars badge is a snapshot of a live image (38.3k on 10 Dec 2026). Protocol marks are the site's own diagram, carried as found. No generated images.
- **Particular:** not validly tested. Self-read named Keycloak, but the mask leaks and the reader is the lead.
- **Decided:** self-review only. Largest choice: the sign-in page replaces the category label as the hero. Absent typical element: logo wall / figures band.
- **Deep:** self-review. Ordinary place named in advance (the closing routes table): idea present. The 404: present in voice, no motif.

## Targets
- WCAG 2.2 AA: contrast passes the render tier (gate 40); focus visible; target size fixed and re-measured; 200% text OK except a mid-word break in the display head.
- First-screen weight: raw files ~340 KB (screenshot 131 KB, banner.svg 124 KB, logo, badge, CSS) plus Google Fonts; banner gzips to 12 KB, so the transferred first screen is estimated ~230 KB. Not measured over a real server.

## Changed copy (before → after)
| Before | After |
| --- | --- |
| H1 "Open Source Identity and Access Management" | `<title>` "Keycloak: Open Source Identity and Access Management"; H1 "Users authenticate with Keycloak" (cut from "Users authenticate with Keycloak rather than individual applications.") |
| "Add authentication to applications and secure services with minimum effort. No need to deal with storing users or authenticating users." | Lede keeps only the second sentence; the first moves to the meta description |
| — | Command (from the Docker guide) and link "Start Keycloak on Docker" in the hero |
| H2 "Single-Sign On" + "Users authenticate with Keycloak rather than individual applications. This means that your applications don't have to deal with login forms, authenticating users, and storing users. Once logged-in to Keycloak, users don't have to login again to access a different application." | H2 "Login once to multiple applications" (the tile's own line) + "Your applications don't have to deal with login forms, authenticating users, and storing users." |
| "This also applies to logout. Keycloak provides single-sign out, which means users only have to logout once to be logged-out of all applications that use Keycloak." | "This also applies to logout. With single-sign out, users only have to logout once to be logged-out of all applications that use Keycloak." |
| "Enabling login with social networks is easy to add through the admin console. It's just a matter of selecting the social network you want to add." | "Enable login with social networks through the admin console by selecting the network you want to add." |
| "Again, this is just a matter of configuring the Identity Provider through the admin console." | removed |
| "Keycloak has built-in support to connect to existing LDAP or Active Directory servers." | "Built-in support to connect to existing LDAP or Active Directory servers." |
| Admin Console: four paragraphs | "Administrators centrally manage all aspects of the Keycloak server." + list: Enable and disable features; Configure identity brokering and user federation; Create and manage applications and services; Define fine-grained authorization policies; Manage users, including permissions and sessions |
| Account Management Console: three paragraphs | "Users manage their own accounts: update the profile, change passwords, set up two-factor authentication, manage sessions and view history. With social login or identity brokering enabled, they can link their accounts with additional providers." |
| "If role based authorization doesn't cover your needs, Keycloak provides fine-grained authorization services as well. This allows you to manage permissions for all your services from the Keycloak admin console and gives you the power to define exactly the policies you need." | "If role based authorization doesn't cover your needs, Keycloak provides fine-grained authorization services. Manage permissions for all your services from the admin console and define exactly the policies you need." |
| Twelve feature tiles with icons, no heading | H2 "Features" + six tiles (Adapters, High Performance, Clustering, Themes, Extensible, Password Policies); the other six are covered by sections; icons dropped |
| — | Close: H2 "Start Keycloak" (the guide's heading), routes OpenJDK / Docker / Podman / Kubernetes / OpenShift with their commands or "Kubernetes guide", "OpenShift guide"; buttons "Guides", "Downloads 26.8.2" |
| Legal footer | verbatim |

## Absent, and the one piece of material that would help most
Absent: customers and case studies (the Community page links "Case Studies"; none captured), adoption figures, testimonials, a number behind "High Performance". Most useful real material: a fresh, clean capture of the sign-in page **without** the browser chrome's dark OS theme, at 2x, plus one real deployment the project may name.

## Misses
- No subagents: scout, sketchers, judge, reader, walker and both Hallmark reviews ran in the lead's own context. The blind read is invalid (self, and the mask leaks through the screenshot's tab title and KC_ variables).
- Split hero is the commonest shape; kept knowingly.
- "Open Source" no longer appears in visible body copy.
- 404 line is a hypothesis in an inferred voice.
- 200% text breaks the display word mid-word.
- The task-walk script lived in the shared scratchpad and was overwritten by another trial before it could be archived; results above are from its run, the target re-check from `scratchpad/kc/targets.js`.
- Gate 58 WARN (84 words in one screen) left open; page total ~445 words after trims.
- Share card image not produced.
- Hallmark photo library not used (blocked); not needed.
