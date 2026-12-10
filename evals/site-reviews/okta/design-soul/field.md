# Field: Okta

Scout role done by the lead in sequence (no subagent tool). Self-review. Every capture listed was looked at as an image, not only as text.

## Captures (10 December 2026)

Subject (`captures/subject/`): `about-*`, `pricing-*`, `blog-*`, `customers-*`, `products-*` (the products URL redirected to the home page). Home page as supplied: `../before/before-*` (9 December 2026).
Cohort (`captures/cohort/`): `permit-*`, `cerbos-*`, `keycloak-*`, `openfga-*`, `opa-*`, `casbin-*`, `entra-*` (microsoft.com, page loaded, most images blocked).
Unreachable, refused at the proxy, not described: `ping` (pingidentity.com), `auth0` (auth0.com, which is Okta's own sister platform; tier 4, not seen).
Brand CSS fetched from www.okta.com (four same-origin stylesheets) for colour and type facts.

## The subject as a self-portrait (tier 2 unless marked)

| Looked at | Observed | Reading | Confidence |
| --- | --- | --- | --- |
| Largest type | "Bring agents out of the shadows" in the serif display, over a Midjourney office scene with two generated people and neon four-point sparkles | The makers think AI agents are the story this quarter | observed |
| Navigation | Products, Solutions, Learning & Support, Developers, Partners, Company; utility bar with phone, search, locale, Login; Free trial and Contact us | Enterprise buyer first; Login in the top bar means existing admins pass through daily | inferred-high |
| Main verb | "Dive deeper" (to a campaign) and "Contact sales"; nav repeats "Contact us"; closing band "Start a free trial" | The sale starts with a person; the trial is secondary | inferred-high |
| Who is shown | McLaren, PGA of America, Hitachi, Booking.com, Mars, FedEx; McLaren story; Gartner and Forrester | Large global brands; analyst proof matters to this buyer | observed |
| Docs vocabulary | not captured (developer.okta.com not on the allowlist) | unknown | unknown |
| What the blog celebrates | Cross App Access, governance "for every agent handoff, action, and tool", 216% ROI study, "Beyond SSO and MFA" | Agents and governance are where the pride is | inferred-high |
| Least polished voice | About page: "To get security right, you have to get identity right." and "It began with a benchmark... In 2009... created a new category with Identity-as-a-Service" | The plain voice is better than the campaign voice | inferred-low |
| What is shown | Generated people and sparkles (hero), a glass-tile 3D render (product doors), a real McLaren photograph, logos, a glowing padlock render | Little trust in the product to sell itself; the one real photograph is the strongest thing on the page | inferred-high |
| On every page | The sunburst wordmark; the dark pill nav; the blue `#0131ff`; a blue-violet-orange gradient wash; serif display over Aeonik | Candidate equity | observed |
| Only this site | The footer line "Some images on this page were generated using the AI tool Midjourney and are used for illustrative purposes." No peer captured discloses this | An honest disclosure that also exposes the gap | observed |
| Conspicuously absent | The product. No sign-in, no console, no directory on the home page, though Okta's product is something millions of people sign in through | A weakness, not a refusal | inferred-high |

**The gap.** The site says Okta is the company that tells real identities from fake ones ("shutting down rogue AI and protecting every identity"). Its own hero shows two people who do not exist, made by an AI tool, and says so in the footer. The evidence suggests Okta is a records-and-access company: a directory of who and what may get in (Universal Directory is the first line of its Starter plan). The page shows atmosphere where a record belongs. That gap is the commission.

## Equity audit (proxy for equity, not measured)

| Asset | Persistence | Prominence | Cohort uniqueness | Verdict |
| --- | --- | --- | --- | --- |
| Sunburst mark + lowercase "okta" wordmark | every page, favicon | top left, large | unique | keep as captured |
| Okta blue `#0131ff` | primary on buttons and links, 233 CSS uses | Contact us button, tabs, gradients | casbin purple, keycloak blue are near but different | keep, raise its role |
| Serif display (SeasonMix) over Aeonik | every page head | largest type | no peer uses a serif display | keep the relationship; licensed face cannot load here, stand-in named |
| Blue-violet-orange gradient wash | every hero | full bleed | permit/casbin use colour fields; the purple-blue is on both builders' spent lists | bend: keep the colours as flat roles, drop the wash |
| Neon sparkle and Midjourney scenes | hero, about | full bleed | sparkle is a saturated AI tell | drop, with reason: generated people on an identity company's page |
| Three-door product split (Agentic, Workforce, Customer) | home, pricing tabs, nav | section 3 | Entra uses the same three kinds | keep the structure, it is how buyers self-sort |
| Dark pill nav | every page | top | unique in cohort | keep its order and contents; shape may change |

## Cohort table (home pages, first screen)

| Site | First-screen claim (verbatim) | Actions | Hero shows | Ground / accent / type / image | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Okta | Bring agents out of the shadows | Dive deeper; Contact sales | generated office scene, two generated people, neon sparkles | dark blue-violet gradient / blue / serif display + grotesk / generated | carousel tabs; later logos, McLaren, Gartner | discloses Midjourney use |
| Permit.io | Runtime Access Control for the AI Era. | Start building; Talk with our engineers | a painted harbour scene with a dog | dark photo / orange / grotesk / painterly picture | SOC 2 Type II, four facts under the hero, logos | lists deployment facts in the hero |
| Cerbos | Authorize every identity. Govern every action. | Book a demo; Try Cerbos | tabs and a product-ish panel, a mascot | white / black / grotesk / UI fragments + mascot | GitHub stars 4.7k | audience tabs (Security, Engineering, IAM) |
| Keycloak | Open Source Identity and Access Management | Get Started; Download | low-poly red field, logo cube | red illustrated / blue / sans / illustration | news strip with dates | dated news in the first screen |
| OpenFGA | OpenFGA Fine-Grained Authorization | Quick start; Join us on GitHub | green dot-graph illustration | near-black / green / grotesk / generative graphic | GitHub count | docker run in the second screen |
| OPA | OPA is a policy engine that streamlines policy management... | (playground link) | a Rego policy | white / grey / sans + mono / code | logo wall, CNCF graduated | the policy itself is the hero |
| Casbin | Apache Casbin Open-source authorization for clouds | Get Started; Try Online Editor | typed word animation, logos | purple field / pink / bold sans / none | logo strip, OpenSSF badge | online editor |
| Microsoft Entra | Microsoft Entra / Secure access for workforce, customer, and agent identities... | See plans and pricing; Contact sales | a photograph (blocked here, alt "A women holding a tab") | warm off-white / navy / sans / photograph | (below fold) | pricing as the first action |

## Sameness map (8 sites)

| Convention | Count | Reason it exists | Load-bearing or habit |
| --- | --- | --- | --- |
| Two actions in the hero, one self-serve and one human | 8 of 8 | buyers split into tryers and talkers | load-bearing |
| AI agents named in the first screen | 4 of 8 (Okta, Permit, Cerbos, Entra) | the season's buying question | load-bearing this year |
| "Every identity" or the three identity kinds as the claim | 3 of 8 (Okta, Cerbos, Entra) | category description | habit: any of them can say it |
| Atmosphere instead of the product in the hero (illustration, painting, generated scene, colour field) | 5 of 8 (Okta, Permit, Keycloak, OpenFGA, Casbin) | identity is invisible, so it gets a mood | habit |
| Dark or saturated field behind the hero | 5 of 8 | reads as security, reads as serious | habit |
| Logo wall before the first fold or just under it | 5 of 8 | proof for risk-averse buyers | load-bearing (as long as the logos are real) |
| Three equal cards for audiences or features | 4 of 8 | buyers self-sort | load-bearing as a split, habit as equal cards |
| Real thing (code, policy, product) in the first screen | 2 of 8 (OPA code, Cerbos panel) | developers trust what they can read | load-bearing where shown |

The subject on the map last: Okta sits on every habit row and on none of the load-bearing "real thing" rows. It is the most generated-looking page in its own cohort, and the only one that says so.

## The generated baseline

What a model makes from "a home page for Okta, identity security for workforce, customers and AI agents": a navy-to-violet gradient hero, a glowing shield or padlock with sparkles, the headline "Secure every identity, human and AI", buttons "Start free trial" and "Contact sales", a logo wall, three equal cards (Workforce, Customer, AI agents) with icons in coins, a stats row, a testimonial, a closing CTA band, a four-column dark footer. The current okta.com home page matches this baseline on six of nine points. Nothing in the concept may match it by accident.

## References from outside the category (per the dealt families)

- Subject's own tools (A): the directory and the admin list are Okta's own artefact: a table of names, kinds, status and owner (seen in Okta's AI-agents render: Name, Status, Owner, "Register AI agent"). Borrow: the list is the proof. Avoid: drawing a fake console.
- Games and sport (B): a scorecard keeps every player on one sheet with one rule set. Borrow: one sheet where the visitor finds their own row. Avoid: game graphics.
- Correspondence and registers (C): a hotel register or a visitors' book records who came in, when, and who vouched for them. Borrow: an entry is a fact with a signature beside it; the register is a record, not a mood. Avoid: stamps, ink, handwriting, paper texture (painted-on material).

## Spent looks read (zeitgeist sources)
Hallmark `direction.md` Spent and `gates.md` (2a purple-blue, 29 glow, 54 eyebrow, 67 tracked caps, 65 cream-serif-clay); design-soul `zeitgeist.md` snapshot (Dec 2026: AI sparkle and gradient orb saturated; security and identity leaving padlocks and navy; calm specificity rising). Impeccable `craft-floor.md` not opened (builder not used). No web galleries consulted.
