# Plan: Keycloak home page

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I, where are the docs? | Keycloak, the usual nav | logo.svg, nav, GitHub stars badge | edge-aligned bar, wordmark left, links right of centre, stars far right | quiet | — |
| 1 | What is this? | Users sign in with Keycloak instead of your apps; here is the page and the command | screen-login.png; docker command from the Docker guide | split: head left (5 cols), facet block with the captured sign-in page right (7 cols); ink command rule across the foot | loud | Is it alive? |
| 2 | Is it maintained? | Three dated notices, newest an end-of-life | news items 08 Dec, 27 Nov, 20 Nov | one line, three dated links, on a pale well | quiet | What does sign-in for all apps mean? |
| 3 | What does Keycloak do for my apps? | Login once to multiple applications, and logout once | SSO text | statement set at section size, two short columns under it | loud (type) | Who manages it? |
| 4 | Who runs it? | Admins, in the admin console | screen-admin.png | picture 7 cols left, list of five tasks right | medium | And the users? |
| 5 | What do users get? | Their own account console | screen-account.png | text over a wide picture (full container) | medium | What about users I already have? |
| 6 | Must I move my users? | No: broker social and OIDC/SAML IdPs; federate LDAP, AD, own stores | dia-identity-brokering.png, dia-user-fed.png | two columns side by side, each a head, text, diagram | medium | What protocols? |
| 7 | Does it speak standards, and can it authorize? | OpenID Connect, OAuth 2.0, SAML 2.0; fine-grained authorization services | protocol names; dia-protocols.png | the three protocol names set in display type as a stacked list, authorization text beside | loud (type) | What else is in it? |
| 8 | What else? | Twelve features, plain | the twelve tiles' text | definition list, 4 columns, hairlines, no icons | quiet | How do I start? |
| 9 | How do I start? | Five routes to a running Keycloak, current release 26.8.2 | commands from the guides; Downloads | facet block again, an ink table of routes on it | loud (the exception) | — |
| 10 | Who stands behind it? | CNCF incubation project; legal | cncf_logo.png, legal text verbatim | footer: CNCF line and logo, nav links, legal | quiet | — |

Adjacent forms differ: split, line, statement, picture+list, text-over-picture, two columns, type list, definition grid, table on field, footer.

## Copy (every changed line is in the review's changed-copy list)

- `<title>`: Keycloak: Open Source Identity and Access Management
- Meta description: Add authentication to applications and secure services with minimum effort.
- H1: Users authenticate with Keycloak
- Lede: No need to deal with storing users or authenticating users.
- Actions: Get Started (→ https://www.keycloak.org/guides) · Download (→ https://www.keycloak.org/downloads)
- Command label (link): Start Keycloak on Docker (→ getting-started-docker)
- News label: News (→ /blog). Items as on site, with dates.
- H2: Login once to multiple applications. Body: "Your applications don't have to deal with login forms, authenticating users, and storing users. Once logged-in to Keycloak, users don't have to login again to access a different application." / "This also applies to logout. With single-sign out, users only have to logout once to be logged-out of all applications that use Keycloak."
- H2: Admin Console. "Administrators centrally manage all aspects of the Keycloak server." List: Enable and disable features · Configure identity brokering and user federation · Create and manage applications and services · Define fine-grained authorization policies · Manage users, including permissions and sessions.
- H2: Account Management Console. "Users manage their own accounts: update the profile, change passwords, set up two-factor authentication, manage sessions and view history. With social login or identity brokering enabled, they can link their accounts with additional providers."
- H2: Identity Brokering and Social Login. "Enable login with social networks through the admin console by selecting the network you want to add. No code or changes to your application is required. Keycloak can also authenticate users with existing OpenID Connect or SAML 2.0 Identity Providers."
- H2: User Federation. "Built-in support to connect to existing LDAP or Active Directory servers. You can also implement your own provider if you have users in other stores, such as a relational database."
- H2: Standard Protocols. List: OpenID Connect / OAuth 2.0 / SAML 2.0. H3 Authorization Services: "If role based authorization doesn't cover your needs, Keycloak provides fine-grained authorization services. Manage permissions for all your services from the admin console and define exactly the policies you need."
- H2: Features. Twelve items verbatim from the tiles.
- H2: Start Keycloak. Rows: OpenJDK `bin/kc.sh start-dev` · Docker `docker run …` · Podman `podman run …` · Kubernetes (guide) · OpenShift (guide). Line: Downloads 26.8.2.
- Footer: "Keycloak is a Cloud Native Computing Foundation incubation project" + legal verbatim.
- 404 (hypothesis line): "This page is not here. The guides and docs are."

Welcome → wait → recovery: the welcome is the lede; there is no wait state (static page, no JS); recovery is the 404 line, which says what happened and where to go.

## Assets

| Asset | Source | Use |
| --- | --- | --- |
| logo.svg, favicon.svg | keycloak.org/resources (downloaded) | nav, footer, favicon; as supplied |
| banner.svg | keycloak.org/resources/images (site's facet banner) | hero block, closing block |
| screen-login.png | keycloak.org | hero (evidence: the real sign-in page) |
| screen-admin.png, screen-account.png | keycloak.org | sections 4, 5 |
| dia-identity-brokering.png, dia-user-fed.png, dia-protocols.png | keycloak.org | sections 6, 7 |
| cncf_logo.png | keycloak.org | footer |
| stars-large.svg | keycloak.org (GitHub stars badge image; snapshot of a live count) | nav |
| Generated | none | — |

## States and ordinary places
- Focus on every link (instant ring), hover underline change, no JS needed.
- Missing image: each `<img>` has alt text with the essential detail; the hero block keeps its facet ground if the screenshot fails.
- 404: `after/404.html` with the recovery line and links to Guides and Docs.
- Favicon: the site's own favicon.svg. Share card: og:title/description; og:image would be the hero capture (not produced: listed as absent).
- Motion: none authored.
