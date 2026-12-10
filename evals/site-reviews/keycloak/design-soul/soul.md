# Soul statement: Keycloak

Entry: current site (headless, inferred) · 10 December 2026 · Confidence overall: medium. Unofficial concept.

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | A developer or platform engineer who has two or more applications that each need a login, and who was about to write (or has written) another login form and users table. Just before, they were reading a framework's auth docs or a hosted IdP's pricing page. Today they use hand-rolled auth per app, or a hosted identity service. | 2 + 5 | inferred-high for the developer/operator; inferred-low for "just before" | Nav (Guides, Docs, Downloads only); Docs vocabulary (realm, KC_BOOTSTRAP_ADMIN_USERNAME, Operator); "your applications don't have to deal with login forms" |
| The job | Put sign-in for all their applications in one place they run themselves, so no application stores passwords. | 2 | inferred-high | "No need to deal with storing users or authenticating users." "Users authenticate with Keycloak rather than individual applications." |
| The belief | "Users authenticate with Keycloak rather than individual applications." Login belongs in one server, not in each app. | 2 | observed (their words) | Home, Single-Sign On section |
| The enemy | Each application dealing with "login forms, authenticating users, and storing users". | 2 | observed (their words) | Home, Single-Sign On section |
| The tension | "Minimum effort" to start, and a real server you then operate for years (sizing, CVEs, end-of-life notices, planned removals). | 2 | inferred-high | Home sub-line; Blog: Java4Shell CVE, Node.js adapter EOL, "Planned Removal … We want your feedback" |
| The one detail | One command, `docker run … quay.io/keycloak/keycloak:26.8.2 start-dev`, ends at a page that says "Sign in to your account" on localhost:8080: the login page your users will see is the first thing the product makes. | 2 | observed | Docker guide; `screen-login.png` |
| Only-ness | "The only identity server in this field that is a CNCF open-source project you start with one command and that gives every one of your apps the same sign-in page, for people who would rather not store users." Substituted: Okta (hosted, sales-led: false). Permit, Cerbos, OpenFGA, OPA, Casbin (authorization, they do not sign users in: false). Ory, Zitadel, Authentik (not seen; may be able to claim part of this: the only-ness is weakest here). | 2 + 3 | inferred-high against the six seen; unknown against unseen | Cohort captures |
| The refusal | No AI, no agents, no logo wall, no metrics band, no demo booking, no shield or padlock. Who misses it: a buyer scanning for social proof and an "AI-ready" signal. | 2 + 3 | inferred-high | Subject has none of these; 4/6 cohort lead with AI |
| The feeling, in order | 5 s: "this is the login server, and here is the page it makes". 30 s: "one command, a realm, my apps send users here; it is maintained (26.8.2, last notice 08 Dec)". Carry away: "I could have this running before lunch, and someone is keeping it honest." | 5 | inferred-low | — |
| Voice | Plain, never salesy. Practical, never terse to the point of rude. Candid about endings ("has now reached end-of-life"), never alarmist. Welcome line (theirs): "Add authentication to applications and secure services with minimum effort." Error line (in that voice, for the 404, hypothesis): "This page is not here. The guides and docs are." | 2 | inferred-high for voice; error line is a hypothesis | Blog, docs, community |
| Equity to keep (proxy) | Hex-chevron mark and wordmark (as supplied); the low-poly facet banner; cyan from the mark; the version number; the dated news strip; real product screenshots; GitHub stars badge; CNCF line. | 2 | proxy for equity, not measured | Equity audit in field.md |
| Absent proof | Customers, logos, case studies, adoption counts, testimonials, performance figures ("High Performance: Lightweight, fast and scalable" is a claim on the site with no number). | 2 | observed absence | — |
| Life of the piece | Years. Seen weekly by returning users heading for Docs/Downloads; seen once by evaluators. News rotates weekly. | 2 + 5 | inferred-high | Nav, news strip |

## Position

- **Codes kept.** The top nav exactly as is (Guides, Docs, Downloads, Community, Blog) with the GitHub stars badge; two actions, Get Started → /guides and Download → /downloads; the dated news strip high on the page; the product screenshots; the CNCF line and legal footer; the mark as supplied. These tell a developer "this is an open-source project, here is where the docs are".
- **The code broken.** The category-label hero: the largest type naming the category ("Identity and Access Management") over a decorative background, with the product four screens down. Replace it with what the product makes first: the command and the sign-in page it produces, at the top. Shows in the first screen.
- **The claim.** Your apps stop holding passwords; one server you run holds them. Said only in Keycloak's own words: "Users authenticate with Keycloak rather than individual applications."
- **The demonstration.** One command (`docker run … 26.8.2 start-dev`) and the "Sign in to your account" page at localhost:8080, side by side.
- **The device.** The sign-in page as the threshold: the real login screen captured from Keycloak, used as the one large object, with every application section pointing back at it. Small form: the version number 26.8.2 set as the page's running reference (in the command, the downloads line, the footer). Survives in monochrome; the favicon stays the mark.

Claim, demonstration and device are one idea: the page your users sign in on is the product.

## Verdicts on the moment

| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| AI / agents in the headline | saturated in this cohort | 4/6 cohort, opened | refuse | first screen headline has no AI; nowhere on the page | the subject says nothing about AI; adding it would be invention |
| Real product in the hero | rising | zeitgeist snapshot; 0/6 cohort show the real product running | ride | the captured sign-in page in the first screen | the product's output is a page, so it can be shown truthfully |
| Dark security page / near-black + neon | saturated | 4/6 dark grounds; snapshot | refuse | light ground | the field reads dark as safety; Keycloak's own site is light and its facet banner is warm |
| Padlocks, shields, navy | fading for identity | snapshot | refuse | no lock icon anywhere, including the 12 feature tiles (icons dropped) | calm specificity: show the login page itself |
| Mono as brand voice, eyebrows, tracked caps | saturated | both builders' lists | refuse | mono only on the command and the dependency snippet | mono is the subject's material only where it is code |
| Logo wall / stats band | habit for vendors | 3/6 | refuse (absent) | no such section | nothing real to show; the CNCF line is the honest proof |
| Bento feature grid | saturated | snapshot, baseline | refuse | the 12 features become a plain two-column list | the twelve features are a reference list, not a showcase |
| Full-strength colour | rising | snapshot | bend | the facet banner kept at full strength as one block, not a whole-page wash | it is the subject's own, and the one thing a returning visitor knows |
| Honour reduced motion, fast first paint | expectation | — | ride | no motion beyond focus; first screen readable without JS | baseline courtesy |

## The three inferences this depends on
1. **The visitor is a developer who will run it.** Overturned by analytics showing most home-page visitors are managers comparing vendors who never open Guides.
2. **The login page is what Keycloak is known by.** Overturned if the owners consider the admin console, not the login page, the product's face (e.g. the docs lead with admin tasks for operators already running it).
3. **The facet banner carries recognition.** Overturned if the project has already decided to retire it (no evidence either way; it survives on three pages).

## Paper pre-check (self-review)
- Only-ness, substituted: Okta fails (hosted, sales-led, no one-command start); Permit/Cerbos/OpenFGA/OPA/Casbin fail (they do not sign users in). Unseen open-source IdPs (Zitadel, Authentik, Ory) might share "one command", so the only-ness rests on the pair "CNCF project + sign-in page for every app", and on Keycloak's own screenshots.
- The refusal: no AI, no logo wall, no metrics. Missed by a buyer looking for social proof.
- The ordinary place named in advance: **the downloads line near the footer** (version 26.8.2 and the same command as the hero). Second: the 404 line.

## Shown to the user (headless: placed at the top of the delivery)
> Keycloak, as read from its site: for a developer who would otherwise write another login form; the job is one sign-in for all their apps, run by themselves; their own words, "Users authenticate with Keycloak rather than individual applications"; the one detail is a single `docker run` that ends at "Sign in to your account". Inferred, awaiting the owner: who visits, that the login page is the product's face, that the facet banner is equity.
