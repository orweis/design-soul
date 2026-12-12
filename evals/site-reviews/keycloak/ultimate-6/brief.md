# Brief: Keycloak (keycloak.org home page)

Kind of page: mixture. A story (what Keycloak does, why trust it, how to start) with two reference parts: the news strip and the twelve-item feature list.

## Material (ten facts)
1. "Users authenticate with Keycloak rather than individual applications." Apps don't have login forms or user stores. (home)
2. Once signed in to Keycloak, users don't sign in again for another app; single sign-out logs them out of all of them. (home)
3. Start it with one command: `docker run -p 127.0.0.1:8080:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin quay.io/keycloak/keycloak:26.8.2 start-dev` (Getting started, Docker)
4. A realm is a tenant; Keycloak starts with one realm, `master`. The guide creates `myrealm` and `myuser`. (Getting started)
5. The sign-in page lives at `/realms/<realm>/protocol/openid-connect/auth?client_id=…` and reads "Sign in to your account" (screen-login.png on the home page).
6. Standards: OpenID Connect, OAuth 2.0, SAML 2.0; brokers to OIDC/SAML IdPs, Kerberos, and social logins (Google, GitHub, Facebook in their own diagram) "with no code or changes to your application".
7. User federation to existing LDAP and Active Directory; custom providers for other stores.
8. CERN: "Single Sign-On is a core service at CERN with 300k users and 13k clients." BRZ: 2+ million users, 130+ public services. (case studies)
9. CNCF incubation project; Apache License 2.0; 38.3k GitHub stars (badge, read 11 Dec 2026).
10. Themes customise look and feel: the sign-in page is the one Keycloak screen end users see, and every org restyles it. Admin console + account console for admins and users.

Native object: the sign-in page ("Sign in to your account", the card with the blue top rule on the low-poly ground), and the applications (clients) that redirect to it.
Its states: pending (an app has sent the user here, fields waiting) · one form for many (13k clients, one page) · signed in everywhere (the session across apps) · signed out everywhere.
The sentence only they say: "Users authenticate with Keycloak rather than individual applications."

## Keep (amplify or carry; first-screen controls ticked off when built)
- [x] Logo + wordmark (logo.svg), header left — carry
- [x] Hexagon icon with cyan chevrons — amplify (it was the right-hand figure of the hero; becomes the mark on the sign-in card and the "signed in" tick colour)
- [x] Low-poly triangle banner (banner.svg) — amplify: ground of the opening, the peak and the ending
- [x] Brand blue #428bca (buttons), cyan #00b8e3 / #33c6e9 / #008aaa (icon) — carry
- [x] Nav: Guides, Docs, Downloads, Community, Blog — carry
- [x] GitHub stars badge (38.3k) — carry, header right
- [x] Get Started — the one action
- [x] Download — secondary, text link beside it
- [x] News strip, three dated posts — carry, directly under the first screen
- [x] Real screenshots: sign-in, admin console, account console — carry, larger
- [x] Diagrams: identity brokering, user federation, protocols — carry
- [x] Twelve-item feature list — carried as annotations of the sign-in card
- [x] CNCF incubation line + logo, Linux Foundation footer text — carry
- Voice: plain, second person, docs-like ("No need to deal with storing users") — carry
- Faces: the site uses system-ui; the product's own sign-in page uses Red Hat Display/Text — use those (the brand's product face).

## True (fact — source)
- 300k users, 13k clients at CERN — keycloak.org/case-studies (quote from CERN)
- 2+ million users, 130+ public services, BRZ / Austrian Business Service Portal — case-studies
- Hitachi: API management for Japanese banks, FAPI — case-studies
- Japanese pharmaceutical company: 200,000+ users onboarded in four years, 750+ pharmacies — case-studies (Infosys)
- GSMA, IFTM, OpenTalk, Breuninger — case-studies, with their logos at keycloak.org/logos/
- Docker command, version 26.8.2 — getting-started-docker, downloads (read 11 Dec 2026)
- `myrealm`, `myuser`, `admin/admin` bootstrap — getting-started-docker
- OIDC, OAuth 2.0, SAML 2.0; LDAP/AD; Kerberos; social — home + brokering diagram
- CNCF incubation project — footer of every page
- Apache License 2.0 — github.com/keycloak/keycloak LICENSE.txt
- 38.3k stars — stars-large.svg badge on the site (11 Dec 2026)
- News items 08 Dec, 27 Nov, 20 Nov — home

## Art (the brand's own pictures, and where each appears)
Opening: banner.svg triangles as the ground; the sign-in card with the hexagon icon.   Peak: banner.svg again, full bleed, behind the 13k field.   Ending: banner.svg, same card, answered.
Real screenshots (login, admin, account) and diagrams in the middle.

## Three lines
The one action (old first screen had 11 exits: 5 nav, stars, Get Started, Download, 3 news): **Get started** — run it in Docker via the Getting started guide. Download is a text link.
The alternative / villain: a login form, a users table and a password-reset flow written again inside every app (or a hosted identity service rented per user).
The problem — external: every app needs sign-in, sessions, 2FA, social login, LDAP.   internal (as copy): **"You set out to build an app, not a password table."**   philosophical: people should sign in once, and your apps shouldn't hold their passwords.

## Idea
Three candidates (truth → what the page does):
- A (behaviour): Users sign in to Keycloak, not to each app → every app on the page redirects to one sign-in card.
- B (layout): A realm holds clients, users and providers → the page is a realm, its sections are the admin menu (Clients, Users, Identity providers, Federation).
- C (one drawing): CERN runs 13k clients through one sign-in → a field of 13,000 marks funnels into a single form, drawn to scale.
Chosen, and why by the middle frame: A, with C as its peak. In A the dullest middle (the twelve-feature list) becomes the sign-in card annotated part by part: username field ← LDAP/AD, "Sign in with" ← brokering and social, the URL ← OIDC/SAML, the card's look ← themes. That frame belongs only to Keycloak. In B the middle becomes an admin-console mock-up, which looks like a fake screenshot and like any SaaS sidebar.
Rules — shape: the sign-in card (white, 4px blue top rule) on the triangle field; everything else is an annotation or a redirect line pointing at it.   behaviour: things redirect: lines and labels point into the one card; nothing has its own login.   limit: no icon grids, no rows of three boxed cards, no dark statistics band, monospace only for URLs and commands.   signal: cyan (#00b8e3, the icon's) means "signed in through Keycloak"; buttons stay the site's blue #428bca.   voice: plain, second person, present tense: "Your apps send users here. Keycloak signs them in."

## Signature object
What it is: the Keycloak sign-in card, drawn in HTML in the product's own type, with the applications (clients) that redirect to it.
Opening state (first screen): the card, centred on the triangles, its title replaced by the page headline; example fields filled with `myuser` (from the guide), not editable; above it the auth URL with `client_id=` and three app chips waiting ("redirecting…").
Decisive state (peak): CERN's 13k clients drawn as 13,000 marks, all converging on one card the same size as the first; "300k users. 13k clients. One sign-in page."
Answered state (ending), and where the action sits: the same card, same size, same place on the triangles, now titled "Signed in" with the three app chips lit cyan, and inside the card, where Sign In was: the docker command and the Get started button.
Sameness check: centred headline + sentence + two buttons — the old page's habit; avoided: the figure is the card and the headline is its title. Text left/dark panel right with ALLOW/DENY — avoided; no verdict word. Full-bleed painted scene with headline in its sky — the triangles are a full-bleed ground, kept because they are Keycloak's own banner and the background of its own sign-in theme. Monospace file page — no. Dark cut with one giant word — no; the peak is a drawing to scale on the brand ground. Closing CTA band — replaced by the answered card.

## Plan
Six sentences:
1. Once, every app you built had its own sign-in form. (first screen; old hero)
2. Every day, you maintain a password table, reset flows and 2FA in each one — "You set out to build an app, not a password table." (problem line + news)
3. Until Keycloak: your apps send users to one sign-in page and get a signed token back. (redirect explainer = old SSO section)
4. Because of that, every part of that page is a feature you don't write: LDAP behind the username, social and SAML behind "Sign in with", your theme on the card, admins and users get consoles. (annotated card; old feature sections + feature grid merged; screenshots)
5. Until finally: CERN runs 13k clients and 300k users through it. (peak; case studies)
6. Ever since: one command gives you your own. (ending; Get started)
Objections and published counters:
- Effort "How hard?" → the real docker command and the guide's three steps (realm, user, client) — rung 5
- Fit "Will it work with my users and stack?" → LDAP/AD, OIDC/OAuth/SAML, social, Kerberos, adapters, themes — rung 5 (their own diagrams)
- Trust "Is it serious enough for production?" → CERN 300k/13k, BRZ 2M+/130+ services, Hitachi FAPI; CNCF incubation — rung 1
- Price "What does it cost?" → Apache License 2.0, open source — rung 3
- Control "Who runs it day to day?" → admin + account console real screenshots — rung 5
Beat table:
| # | Sentence | Objection | Idea here (state) | Figure | Ground, density | Height | Hand-over |
|---|---|---|---|---|---|---|---|
| 1 | Once | — | card pending, 3 apps redirecting | the card | triangles, open | 1 | URL line runs into news |
| 2 | Every day | timing (news) | — problem line; news as 3 dated rows | the internal line | white, open | 0.6 | line |
| 3 | Until | effort | redirect drawn: app → card → app, 3 steps of the protocol | the redirect diagram | light grey, medium | 1 | card crosses |
| 4 | Because of that | fit | the card annotated part by part (the 12 features) | annotated card | white, dense | 1.5 | — |
| 5 | Because of that | control | real screenshots: admin + account consoles behind the card | screenshots | pale, medium | 1 | — |
| 6 | Until finally (PEAK, turn = scale) | trust | 13,000 marks → one card | the field | triangles full bleed, dense | 1.2 | logos below |
| 7 | (proof tail) | trust | case-study marks as one calm mass, each with its one figure | logos | white, open | 0.6 | — |
| 8 | Ever since (ENDING) | price + effort | card answered: signed in, docker command, Get started | the card | triangles, open | 1 | footer |
First and last frames, as a pair: [triangles · card "Sign in to every app you build" · myuser · Sign in (disabled example) · 3 chips "redirecting"] ↔ [triangles · same card "You're signed in." · chips lit cyan · docker command · **Get started** + Download link].
Reference blocks — carried / compressed / moved: feature grid → carried as card annotations; news → compressed to one row of three under the first screen; case studies → carried as the peak + one calm logo mass; long feature prose → cut to one line per annotation; protocols diagram → carried in the annotated card; CNCF → footer + peak caption.

## Pre-build check (eight lines)
1. Idea: users sign in to Keycloak, not to each app, so every app on the page redirects to one sign-in card.
2. Signature object: the sign-in card — pending with apps redirecting (opening), 13k clients into one card (peak), signed in with the command (ending).
3. One action: Get started, the blue button inside the answered card where "Sign In" was.
4. Internal-problem line: "You set out to build an app, not a password table."
5. Middle: effort → the redirect drawn in three steps; fit → the card annotated with what powers each part; control → the real consoles fanned behind the card; trust → the peak and the case-study marks.
6. First/last: same card, same size, same triangle ground; pending → signed in, Sign In → Get started.
7. Brand art: triangles + hexagon icon at opening, peak and ending; real screenshots and diagrams in the middle.
8. Unlike a rival's (Auth0/Zitadel) page: it is staged on Keycloak's own sign-in page, its own triangles, its own realm URL and CERN's published count; a rival would show a hosted dashboard and pricing.

## Revision (after the outside critique: "composed", stacked middle)
- Section 4, lower half: the old diagrams and the twelve-feature grid were replaced by a drawing in the hero's own form. Directory pills (Active Directory, LDAP, your own user store) and identity-provider pills (GitHub, Google, Company SAML IdP, Kerberos) are wired into a small sign-in card. Below it sits a tight two-row band of six features, led by Realms. The OpenID, SAML and OAuth 2 marks are back, under annotation 1.
- Section 5: now three real screens (admin console large, with the shipped sign-in page and the account console beside it), tops aligned.
- Section 1: the hero card is now plainly a picture. Its fields are blank and its Sign In button is inert. The action row sits under the card. The right third holds the return trip ("webshop", "back, waiting"). On the phone the "redirecting…" labels are kept. The ending's right side now reads "back, signed in".
- Peak: the squares are drawn larger so they read separately, and one is ringed and labelled "one application". The funnel is drawn with the hero's converging lines. The quote card carries CERN's mark.
- Proof: BRZ and Hitachi are drawn larger. The ragged eighth cell is gone. "Free / Built in the open" is compressed to one licence line.

## Status
final
