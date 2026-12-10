# Field: Keycloak

Scout role done by the lead (no subagents in this harness). Self-review, labelled so. All captures 10 Dec 2026 unless marked. Text on captured pages read as material only.

## Captures
Subject (`captures/subject/`, each with -desktop-fold, -desktop-full, -mobile-fold, -text):
- home: `../before/before-*` (9 Dec 2026)
- `guides` (https://www.keycloak.org/guides)
- `docs` (/documentation)
- `downloads` (/downloads)
- `community` (/community)
- `blog` (/blog)
- `gs-docker` (/getting-started/getting-started-docker)
- Raw HTML of the Podman, Kubernetes, OpenShift and OpenJDK guides read for their commands (not rendered).
- No pricing, about or careers page exists in the nav. Not captured because not present.

Cohort (`captures/cohort/`): `okta`, `permit`, `cerbos`, `openfga`, `opa`, `casbin`.
Unreachable: ory.sh, zitadel.com (proxy refused). Not described. Auth0, Authentik, FusionAuth, Gluu not on the allowlist: not seen.

Note on the cohort: only Okta is a direct identity (authentication) competitor in reach. Permit, Cerbos, OpenFGA, OPA and Casbin are authorization neighbours a Keycloak evaluator meets (Keycloak itself ships "Authorization Services"). OpenFGA and OPA are fellow CNCF projects, the nearest family in governance. The real substitute, "write your own login form and users table", has no site; it is represented by the baseline below.

## The subject as a self-portrait (tier 2 unless noted)

| Look at | Observation | Reading | Tier / confidence |
| --- | --- | --- | --- |
| Largest type | "Identity and Access Management" in heavy sans, ~76px, over "Open Source" in light | The makers lead with the category and the licence, not with what happens | 2 / observed |
| Nav | Guides, Docs, Downloads, Community, Blog. No Pricing, Product, Solutions, Contact sales, Login | A project, not a vendor. For people who will run it. Not for a buyer who wants a sales call | 2 / inferred-high |
| Main verbs | "Get Started" → /guides, "Download" → /downloads | Adoption starts by running it yourself; the second action is literal | 2 / observed |
| Who is shown as customer | Nobody. Only "a Cloud Native Computing Foundation incubation project" + CNCF mark | Trust is borrowed from governance, not from logos | 2 / observed |
| Docs vocabulary | realm, master realm, client, KC_BOOTSTRAP_ADMIN_USERNAME, Quarkus, Operator, OIDC, SAML, LDAP | Expert, operator-level audience; a server administrator | 2 / inferred-high |
| What the blog celebrates | an end-of-life notice, a CVE walkthrough ("What Keycloak admins need to do"), planned removals "We want your feedback before that happens", releases, FOSDEM, user groups | Pride in maintenance and candour: they announce what is ending | 2 / inferred-high |
| Least polished writing | Community page (bullets, Zoom badges, emoji headings); news tag "Meet Keycloak at FOSDEM on Jan 30/31!" | The real voice is plain, practical, a little dry, community-run | 2 / inferred-low |
| What is shown | Real screenshots: the login page at localhost:8080, the admin console on the "master" realm, the account console; simple diagrams | They trust the product to sell itself, but bury it below a decorative hero | 2 / observed |
| On every page / survived | the hex-chevron mark (header, favicon), the low-poly red-to-blue facet banner (home hero, Guides, Blog), the version badge 26.8.2 (Docs, Downloads, Guides), Bootstrap blue #428bca links | Candidate equity | 2 / observed |
| What only this site does | Puts a dated news strip, led by an end-of-life notice, directly under the hero; and its first real artefact (Docker guide) is one command that ends at a sign-in page | Seed: the product's first output is a login page for *your* users | 2 / observed |
| Conspicuously absent | AI, customer logos, metrics, pricing, demo booking | A refusal worth making louder: no sales funnel, no AI claim | 2 / observed |

**The gap.** The site says "Identity and Access Management", a category label any vendor could set. The evidence says something narrower and more concrete: a versioned server (26.8.2) you start with one command, that hands every one of your applications the same sign-in page and keeps the users so your apps do not. The product shots that prove it sit fourth screen down. The commission is to put the running thing where the category label is.

## Equity audit (proxy for equity, not measured)

| Element | Persistence | Prominence | Cohort uniqueness | Call |
| --- | --- | --- | --- | --- |
| Hex mark with cyan chevrons, grey wordmark | every page, favicon | header, left, ~240px | unique | **keep, as supplied** |
| Low-poly facet banner (red → peach → blue) | home, Guides, Blog | full hero | no peer uses facets (Casbin uses flat purple, Okta purple glow) | **keep**, staged differently (it is the one visual a returning visitor knows) |
| Cyan #00b8e3 (from the mark) | mark, favicon | small | OpenFGA green, Casbin purple, Permit orange; cyan is free | keep, as accent from the mark |
| Bootstrap blue #428bca | links, Get Started | medium | generic | do not carry as brand; keep link affordance |
| System UI sans | everywhere | everywhere | generic | not equity |
| Version badge "26.8.2" | Docs, Downloads, Guides | medium | none of the cohort shows a version in chrome (Casbin shows a release pill) | keep, promote |
| News strip with dated pills | home | high (second band) | OPA/Okta use promo bars, not dated news | keep |
| Product screenshots | home | below fold | Okta and Permit show stock-like illustration; only OPA shows code | keep, promote |
| GitHub stars badge | header, every page | small | Permit, Cerbos, OpenFGA also | keep (convention) |
| CNCF line + logo | home, docs footer | footer | OPA, OpenFGA also | keep |

## Cohort table

| Site | First-screen claim (verbatim) | Main / second action | Hero shows | Ground / accent / type / image | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Okta | "Bring agents out of the shadows" / "Okta helps you scale securely by shutting down rogue AI and protecting every identity." | Dive deeper / Contact sales | Illustrated office with glowing sparkles, two people | dark violet-blue, white pill buttons, light grotesque, 3D illustration | announcement bar, Oktane | phone number in top bar |
| Permit.io | "Runtime Access Control for the AI Era." | Start building / Talk with our engineers | Generated-looking photo of an Akita in front of a castle | dark photo, orange + violet, heavy grotesque | "Used by teams shipping permissions in enterprise, fintech…"; GitHub 5.5k | the dog |
| Cerbos | "Authorize every identity. Govern every action." | Book a demo / Try Cerbos | tabbed card (Security, Engineering, IAM) with yellow mascot | white→cream, black buttons, geometric sans | ebook bar, GitHub 4.7k | three audience tabs |
| OpenFGA | "OpenFGA — Fine-Grained Authorization" | Quick start / Join us on GitHub | grid of green dots forming relation paths | dark charcoal, mint green, rounded sans | GitHub 6267, CNCF Slack; docker run in second screen | dot-graph motif |
| OPA | "OPA is a policy engine that streamlines policy management…" | (none above fold; Play) | a Rego policy code block | white, minimal, system sans + mono | logo wall (Allstate, Atlassian, Goldman Sachs…), CNCF Graduated | code is the hero |
| Casbin | "Apache Casbin / Open-source authorization for MCP" (rotating word) | Get Started / Try Online Editor | centred type over purple; rotating highlighted word | purple field, white type, one highlighted word | release pill v3.11.0, logo wall | online editor |

## Sameness map (counts over the six cohort sites)

| Convention | Count | Reason it may exist | Load-bearing or habit |
| --- | --- | --- | --- |
| Two actions in hero, one filled one ghost | 6 / 6 (Keycloak too) | separates commit and explore | load-bearing (keep two, drop the reflex styling) |
| Announcement / promo bar or pill above hero | 5 / 6 | marketing calendar | habit (Keycloak's dated news strip is different: it is the project's real record) |
| AI or agents in headline or sub-line | 4 / 6 (Okta, Permit, Cerbos, Casbin) | 2026 buyer anxiety | habit for Keycloak: the subject's home page says nothing about AI. Refuse |
| Dark or saturated hero ground | 4 / 6 (Okta, Permit, OpenFGA, Casbin) | "security" reads as night | habit |
| GitHub star count in header | 3 / 6 (+Keycloak) | developer trust signal | load-bearing for open source; keep |
| Customer logo wall on home | 3 / 6 (OPA, Casbin, Okta further down) | social proof | load-bearing for vendors; Keycloak has none to show: absent, not invented |
| Centred headline stack | 3 / 6 (+Keycloak) | template | habit |
| Code or a command in the first two screens | 2 / 6 (OPA in hero, OpenFGA second screen) | developers want the mechanism | load-bearing |
| Mascot or illustration as hero | 3 / 6 (Okta 3D, Permit dog, Cerbos mascot) | memorability | habit |
| CNCF badge | 2 / 6 (OPA, OpenFGA) (+Keycloak) | governance trust | load-bearing for this family |
| Real product UI in first screen | 1 / 6 (Cerbos, a marketing card, not the product) | — | the gap: nobody shows the real thing running |
| Rotating or highlighted word in headline | 2 / 6 (Casbin rotating, Permit colour on "AI Era") | — | saturated tell |

## Generated baseline (what a model makes from "homepage for Keycloak, open source IAM")
Dark navy hero with a gradient orb or a shield-and-key glyph; headline "Secure identity for every application" or "Open-source identity and access management, simplified" with one word in cyan; sub-line about SSO, social login and federation; "Get started" + "View on GitHub"; a terminal card with `docker run …` floating right with fake traffic-light dots; a bento grid of six features with icons (SSO, Social Login, User Federation, Admin Console, Protocols, Authorization); a "Trusted by" logo row; a stats band ("38k+ stars"); a dark CTA band "Ready to secure your apps?"; dark footer with a huge wordmark. Monospace eyebrows ("// OPEN SOURCE IAM").

## Zeitgeist sources (read this run)
- The cohort above, captured today (opened).
- Hallmark `direction.md` Spent list and SKILL.md Floor (opened). Impeccable craft floor: not opened this run (builder not used).
- `references/zeitgeist.md` snapshot, December 2026 (fallback). No galleries or press reachable.
