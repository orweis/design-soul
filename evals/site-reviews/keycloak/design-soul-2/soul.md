# Soul statement and position: Keycloak (round 2)

Entry: current site, headless, inferred · 10 December 2026 · confidence overall: medium · unofficial concept.

The evidence base is round 1's `design-soul/intake.md` and `design-soul/field.md` (captures 9 and 10 December 2026, reused, not re-fetched). The statement below keeps round 1's lines where the evidence has not changed and rewrites the ones round 1 got wrong. Changed lines are marked **(r2)**.

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | A developer or platform engineer with two or more applications that each need a login, about to write another login form and users table; also the returning operator heading for Docs or Downloads. | 2 + 5 | inferred-high (developer/operator); inferred-low ("just before") | Nav is Guides, Docs, Downloads, Community, Blog; docs vocabulary (realm, KC_BOOTSTRAP_ADMIN_USERNAME) |
| The job | Put sign-in for all their applications in one server they run themselves, so no application stores users. | 2 | inferred-high | "No need to deal with storing users or authenticating users." |
| The belief | "Users authenticate with Keycloak rather than individual applications." | 2 | observed (their words) | Single-Sign On section |
| The enemy | Each application dealing with "login forms, authenticating users, and storing users". | 2 | observed | same |
| The tension | "Minimum effort" to start, and a server you then keep for years (end-of-life notices, CVE notes, planned removals). | 2 | inferred-high | home sub-line; blog |
| The one detail **(r2)** | The faceted field. The site's banner and the product's own sign-in page stand on the same low-poly ground: the users of every application that uses Keycloak meet it at the moment they sign in. | 2 | observed (both captures); the reading that they are "the same ground" is inferred-high | `banner.svg`; `screen-login.png` |
| Only-ness | The only identity server in this field that is an open-source CNCF project, started with one command, whose own sign-in page every one of your applications sends users to. Substituted: Okta (hosted, sales-led: false); Permit, Cerbos, OpenFGA, OPA, Casbin (authorization, they do not sign users in: false); Ory, Zitadel, Authentik (not seen: may share parts). | 2 + 3 | inferred-high against those seen; unknown against unseen | cohort captures (round 1) |
| The refusal | No AI, no agents, no logo wall, no figures band, no demo booking, no shield or padlock. Missed by a buyer scanning for social proof. | 2 + 3 | inferred-high | subject has none; 4/6 cohort lead with AI |
| The feeling, in order **(r2)** | 5 s: "an open-source project with a world of its own, and it is about identity". 30 s: "this is the page my users will sign in on, and one command starts it". Carry away: the faceted country, and the hexagon standing in it. | 5 | inferred-low | |
| Voice | Plain, never salesy. Practical, never curt. Candid about endings, never alarmist. Welcome (theirs): "Add authentication to applications and secure services with minimum effort." Error (hypothesis): "This page is not here. The guides and docs are." | 2 | inferred-high (voice); error line is a hypothesis | blog, docs |
| Equity to keep (proxy) **(r2)** | The hexagon mark and wordmark as supplied; the facet field at full strength and first-screen prominence; "Open Source" in the headline; the two-weight headline stack; the dated news strip under the hero; the GitHub stars badge; the real screenshots and diagrams; the CNCF line. | 2 | proxy for equity, not measured | round 1 equity audit, revised by `character.md` |
| Absent proof | Customers, logos, case studies, adoption counts, testimonials, any number behind "High Performance". | 2 | observed absence | |
| Life of the piece | Years; news rotates weekly; most visits are repeat visits to Docs and Downloads. | 2 + 5 | inferred-high | |

## Position (r2)

- **Codes kept.** Nav (Guides, Docs, Downloads, Community, Blog) and the GitHub stars badge; Get Started → /guides and Download → /downloads; the news strip directly under the hero; every section the owner has, in the owner's order (Single-Sign On, Identity Brokering and Social Login, User Federation, Admin Console, Account Management Console, Standard Protocols, Authorization Services, the twelve features, the CNCF line, the legal footer).
- **The code broken.** The facet field used as a background texture behind content. It becomes a place: the first screen is the faceted country itself, with the headline in its sky and the mark standing in it. The category label stays as the headline because it is the owner's sentence and carries "Open Source"; what changes is that it is no longer set over wallpaper.
- **The claim.** Only the owner's: "Users authenticate with Keycloak rather than individual applications."
- **The demonstration.** Second screen, not first: the captured sign-in page at legible scale on its own dark facets, with the one command that starts it.
- **The device.** The facet: one triangle of the field, used at three sizes. Large: the landscape. Medium: the dark facet ground under the sign-in page and at the close. Small: none pasted on; the 404 stands in the same country. It survives in monochrome because it is geometry, not colour.

## Verdicts on the moment

Unchanged from round 1 (`design-soul/soul.md`) except:

| Current | Verdict | Shows in | Because |
| --- | --- | --- | --- |
| Real product in the hero (the category's sign-in-screen panel) | **refuse in the hero; ride lower** | the sign-in page is the second screen, full width | round 1 and the batch spent it in the hero |
| Illustrated scene as hero (Okta, Permit) | **bend** | a scene with no figures, made only from the subject's facets | the subject's own world, extended; not a character illustration |
| Full-strength colour | **ride** | the facet field edge to edge | it is the subject's own palette, not a category hue |

## The three inferences this depends on

1. **The facet field carries recognition with returning visitors.** Overturned if the project is retiring the banner (no evidence; it is on three pages and in the product's sign-in theme).
2. **Extending the facets into a landscape reads as theirs, not as stock.** Overturned if a fresh reader calls the hero a generic low-poly wallpaper or names a competitor. The character check tests this.
3. **The visitor is a developer who will run it.** Overturned by analytics showing most visitors are buyers who never open Guides.

## Paper pre-check (self-review)

- Only-ness substituted: as above.
- The refusal: no AI, no logos, no figures; missed by a buyer.
- The ordinary place named in advance: **the 404** (stands in the same faceted country, with the error line) and **the closing downloads line** (version 26.8.2 and the same command as the sign-in section).
