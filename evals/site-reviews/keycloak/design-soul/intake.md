# Intake: Keycloak

Date: 10 December 2026 (captures of the home page dated 9 December 2026, further captures 10 December 2026)

## Entry and scope
- Entry: **from a current site**, headless. No owner to interview, no source code, only https://www.keycloak.org.
- Medium: public web page. Surface: the home page only.
- Authorised: a bespoke concept (Hallmark `custom`) for the public home page, delivered as an **unofficial concept**. Default depth.
- Work folder: `evals/site-reviews/keycloak/`. Records live in `design-soul/` (not `.design-soul/`).

## Access
- Fetch and render: yes, through `scripts/capture.js` (Playwright, 1440 and 390). Network is allowlisted: keycloak.org, Google Fonts, and a fixed cohort list (okta.com, permit.io, cerbos.dev, openfga.dev, openpolicyagent.org, casbin.apache.org and some off-category sites). ory.sh and zitadel.com refused (ERR_TUNNEL_CONNECTION_FAILED): recorded as unreachable, not described.
- Image generation: `scripts/genimage.py` available. Policy: illustrative only.
- Browser: Playwright headless, scriptable (keyboard, viewport, reduced motion can be emulated).
- Subagents: **none**. This harness has no Agent or Task tool. Every role (scout, three sketchers, blind judge, blind reader, task walker, builder reviewers) is done in sequence by the lead and labelled self-review. The blind read-back is the step most damaged by this.

## Builders detected
- Hallmark 2.0.0 at `.upstream/hallmark` (SKILL.md, references, scripts incl. `sloplint.mjs`). Chosen: a public page rebuild, owner agreed to `custom`.
- Impeccable at `.upstream/impeccable`: installed, not used (wrong surface).
- No `design.md` / `DESIGN.md` for this subject. No locked system.
- Hallmark photo library: not usable (Wikimedia blocked). Not used.

## Material inventory

### Real (tier 2, observed on keycloak.org, captured 9 to 10 Dec 2026)
- Name and mark: `logo.svg` (hexagon with cyan chevrons + KEYCLOAK wordmark), `icon.svg`, `favicon.svg`. Downloaded to `after/assets/`.
- Home copy: "Open Source Identity and Access Management"; "Add authentication to applications and secure services with minimum effort."; "No need to deal with storing users or authenticating users."; actions "Get Started" (→ /guides) and "Download" (→ /downloads).
- Nav: Guides, Docs, Downloads, Community, Blog; GitHub stars badge (38.3k at capture, image served by keycloak.org from GitHub).
- News strip: 08 Dec "Keycloak Node.js Adapter End-of-Life"; 27 Nov "Keycloak Workflows in Practice, Part 1: Automating Identity Lifecycle"; 20 Nov "Meet Keycloak at FOSDEM on Jan 30/31!" with their URLs.
- Seven feature sections (Single-Sign On, Identity Brokering and Social Login, User Federation, Admin Console, Account Management Console, Standard Protocols, Authorization Services) with their full text.
- Twelve feature tiles (title + one line each).
- Product screenshots served by keycloak.org: `screen-login.png` (Sign in to your account at localhost:8080), `screen-admin.png` (admin console, master realm), `screen-account.png` (account console, device activity). Diagrams `dia-identity-brokering.png`, `dia-user-fed.png`, `dia-protocols.png` (OpenID Certified, saml xml.org, OAuth 2 marks).
- CNCF line: "Keycloak is a Cloud Native Computing Foundation incubation project" + `cncf_logo.png`. Legal footer text (not to be reworded).
- From the Docker guide (`/getting-started/getting-started-docker`): the command `docker run -p 127.0.0.1:8080:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin quay.io/keycloak/keycloak:26.8.2 start-dev` and "This command starts Keycloak exposed on the local port 8080 and creates an initial admin user with the username admin and password admin." Realm definition: "A realm in Keycloak is equivalent to a tenant."
- Podman command (same with `podman run`), OpenJDK `bin/kc.sh start-dev`, Kubernetes and OpenShift guides exist (multi-step).
- Current version 26.8.2 (Docs, Downloads, Guides selector).

### Pictures available
- Real product screenshots (above), the site's own diagrams, the site's low-poly banner `banner.svg`. Captures of the live site.

### Absent (never to be invented)
- Customer names or logos (the Community page links "Case Studies" but none are on the home page; not captured).
- Usage metrics, download counts, deployment counts, uptime. The only figure is the GitHub stars badge (live image).
- Testimonials, quotes, awards, certifications beyond the protocol marks shown in the site's own diagram.
- Pricing (none exists on the site; open source).
- Any statement about why people choose Keycloak over others.

## Targets
- Accessibility: WCAG 2.2 AA (contrast 4.5:1 body, visible focus, keyboard reachable, reduced motion honoured).
- First-screen weight budget: under 300 KB transferred for the first screen (fonts + logo + one screenshot), no JS required to read.
- Widths: 320, 390, 1280x800, 1440.
- Life of the piece: a project home page, lives for years with news items rotating weekly; visitors are repeat (developers returning for Docs/Downloads) more than one-off.
