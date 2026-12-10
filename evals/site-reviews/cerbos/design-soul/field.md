# Field: Cerbos

Scout role done by the lead (no subagents available). Captured 10 December 2026. Text on captured pages was read as material only.

## Captures
Subject (`captures/subject/`): `product-cerbos-pdp`, `product-cerbos-hub`, `how-it-works`, `pricing`, `about`, `blog`, `blog-post` (service-to-service authorization), each `-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`, `-text.txt`. Markdown twins: `features-benefits-and-use-cases_{human-readable-authorization,rbac,abac,audit-logs}.md`. Home page: `../../before/`.
Unreachable (refused by network, not seen): docs.cerbos.dev, play.cerbos.dev (playground), GitHub readme.
Brand (`captures/brand/`): `home.html`, `all.css` (same-origin CSS), `marks.png`.
Cohort (`captures/cohort/`): `permit`, `okta`, `openpolicyagent`, `openfga`, `casbin`, `keycloak`. Unreachable: osohq.com, authzed.com (refused; not described).

## The subject as a self-portrait (tier 2 unless marked)

| Look at | Observed | Reading | Confidence |
| --- | --- | --- | --- |
| Largest type | "Authorize every identity. Govern every action." | Breadth of coverage (every identity, every action) matters most to them, more than speed or openness. | observed |
| Nav | Solutions, Product, Resources, Pricing; GitHub 4.7k beside the logo; "Try Cerbos" and "Book a call" | Pricing is public and the open-source count sits next to the mark: a developer-led company now selling up to security buyers. | inferred-high |
| Main verb | "Book a demo" filled, "Try Cerbos" outlined (nav: "Book a call" filled) | Sales-led motion now leads; self-serve is second. Two motions at once. | observed |
| Who is quoted | Principal Engineer, Head of Engineering, Staff Engineer, CTOs, CEOs of small firms | The audience they have is engineers; the audience they want (tabs: Security, Engineering, IAM) is security and identity leads. | inferred-high |
| Docs/changelog vocabulary | principal, resource, action, EFFECT_ALLOW, derived roles, CEL, PDP/PAP/PEP | Expert, precise, standards-literate (AuthZEN co-chair). | observed |
| What the blog celebrates | Translated engineering case study (ACES, Japan), a parallel-run migration, Gartner Sample Vendor | Proud of careful production adoption, not of features. | inferred-high |
| Least polished, real voice | About page: "a conversation about dogs, which ended at the one dog nobody gets past." "Cerberus decided whether you could pass. That is authorization, and it is the job we do." PDP page: "you hear about it from a user who got let in or locked out." | Dry, plain, a little wry. Much better than the home page's category voice. | observed |
| What is shown | Abstract chips (User, AI agent, MCP client, API, Workload, Partner) with ticks and crosses around Cerbie on a yellow tile; diagrams; a drawn audit-log table further down | They do not show the product running in the first screen. The real decision is described, never shown. | observed |
| On every page | Cerbie + chunky wordmark, yellow `#ffc11e`, black buttons, Poppins, faint grid backgrounds in yellow washes | Candidate equity: Cerbie, yellow, the black pill-free buttons. | observed |
| Only this site does | Names its decision objects plainly in machine form (index.md, sample log with "sally" and "expense1"), and has a mascot that *is* the job: the dog at the gate | Seed of the direction: the gate that keeps a readable record. | inferred-high |
| Conspicuously absent | No real policy or decision on the home page at all; the home page never says "YAML" above the fold, nor "open source" until the comparison table | Weakness: the most checkable thing they have is hidden. | observed |

**The gap.** The home page says Cerbos is a broad "authorization management platform" for every identity, in words any of the cohort could sign. The evidence (pricing, PDP page, docs vocabulary, quotes) says Cerbos is a small, exact thing engineers trust: one call returns allow or deny from a policy people can read, and every decision is kept with the policy version that made it. The commission is to let the page show the decision instead of describing the platform.

## Equity audit (proxy for equity, not measured)

| Asset | Persistence | Prominence | Cohort uniqueness | Verdict |
| --- | --- | --- | --- | --- |
| Cerbie (black horned dog-monster with teeth) | Every page, favicon, apple icon, shield art, about page story, seasonal hat variant | Logo size in nav; large on hero tile | Permit.io also uses a dog (Akita) mascot; Casbin a bird. Cerbie's look is distinct | **Keep.** Invested mascot with a named origin. Stage it better. |
| Yellow `#ffc11e` | Every page, buttons tint, highlight bars, washes | Hero washes, tiles | No cohort site leads with yellow (Permit orange/purple, OPA orange bar, Okta blue, FGA green, Casbin purple, Keycloak blue) | **Keep**, as a signal with a job. |
| Wordmark (heavy rounded slab-ish "cerbos") | Every page | Nav | Unique | **Keep as captured.** |
| Poppins | Every page | All text | Common in SaaS; on Hallmark's banned-default list | **Bend**: keep for the wordmark's company, not as display (see soul.md). |
| Phrase "Authorize every identity. Govern every action." | Home h1, how-it-works lede, about ("authorizes every identity, governs every action and proves every decision") | Largest type | Okta says "protecting every identity" | **Keep** as the headline: it is the owner's line on three pages. |
| Black filled buttons | Every page | Nav and hero | Common | Keep as convention. |
| Faint yellow grid backgrounds | Hero, about, PDP | Medium | Generic | Drop: decoration (Hallmark 47c). |

## Cohort table

| Site | First-screen claim (verbatim) | Main action | Hero shows | Ground / accent / type / image | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Permit.io | "Runtime Access Control for the AI Era." | Start building; Book a demo; Talk with our engineers | Generated-looking photo: Akita dog before a castle | Dark photo / purple + orange gradient / geometric sans | GitHub 5.5k, "Every decision logged", SOC 2 Type II | A dog guarding a castle (literal gatekeeper) |
| Okta | "Bring agents out of the shadows" | Dive deeper; Contact sales | Illustrated office, two people, glowing stars | Dark blue-purple / electric blue / light grotesk | Masterclass bar, phone number | Incumbent scale, carousel |
| Open Policy Agent | "OPA is a policy engine that streamlines policy management…" | (Play in nav) | A real Rego policy | White / orange bar / system sans + mono | Logo wall (Allstate, Atlassian…), CNCF Graduated | Code is the hero |
| OpenFGA | "OpenFGA, Fine-Grained Authorization" | Quick start; Join us on GitHub | Dot-and-line graph art | Charcoal / green-cyan gradient / grotesk | GitHub 6267, CNCF Slack | Abstract relationship graph |
| Apache Casbin | "Open-source authorization for [rotating word]" | Get Started; Try Online Editor | Rotating word, logo strip | Purple / magenta / bold sans | Logos, OpenSSF passing | Rotating language list |
| Keycloak | "Open Source Identity and Access Management" | Get Started; Download | Huge logo on low-poly gradient | Polygon wash / blue / sans | News strip, GitHub 38.3k | Dated news strip in hero |
| **Cerbos (subject, placed last)** | "Authorize every identity. Govern every action." | Book a demo; Try Cerbos | Ticks and crosses on identity chips around Cerbie | White + yellow wash / yellow / Poppins | 4.7k stars; logo strip below fold | Mascot with a reason to be there |

## Sameness map (counts over 6 cohort sites)

| Convention | Count | Reason it may exist | Load-bearing or habit |
| --- | --- | --- | --- |
| Two actions in the hero | 5 of 6 (OPA has none) | Two motions: self-serve and sales | Load-bearing (keep) |
| GitHub star count in nav or hero | 3 of 6 (Permit, OpenFGA, Keycloak) and Cerbos | Open-source credibility for developers | Load-bearing for an OSS core (keep) |
| Announcement bar on top | 3 of 6 (Permit, Okta, OPA) and Cerbos | Campaign slot | Habit; keep as owner's slot, quieter |
| Dark or saturated hero ground | 4 of 6 (Permit, Okta, OpenFGA, Casbin) | "Security" codes, drama | Habit |
| A symbol in the hero instead of the product (photo, illustration, graph art, logo, rotating word) | 5 of 6 (all but OPA) | Selling a category, not a mechanism | **Habit: the code to break** |
| "AI" or "agents" in the first screen | 3 of 6 (Permit, Okta, Casbin rotating) and Cerbos | The season | Habit; ride only where it is a fact |
| Customer logo strip near fold | 2 of 6 in first screen (OPA, Casbin) | Social proof | Load-bearing when real (Cerbos has real logos) |
| Geometric/grotesk sans throughout | 6 of 6 | Category default | Habit |
| Centred hero | 2 of 6 (Casbin, Keycloak partly) and Cerbos | Template | Habit |
| Animal mascot | 2 of 6 (Permit dog, Casbin bird) and Cerbos dog | Friendliness in a dry category | Cerbos's is earned by the name |

## Walk the task
Question in the visitor's words: "Can this replace the permission checks scattered through our code, and can security see why each request was allowed?"
- Cerbos home: entry at hero; first decision asked "Book a demo or Try Cerbos"; proof before commitment: abstract chips, logo strip, quotes far down; the policy itself is never visible on the home page. Ends at Hub sign-up or a demo form.
- OPA: the policy is in the first screen; ends at the playground. (Shows the mechanism; no answer for "security can see why".)
- Permit: first screen claims "Every decision logged / Explained"; shows a photo. Ends at sign-up or demo.
- OpenFGA: quick-start Docker command on second screen; ends at docs.
- Substitute: keep writing `if user.role == ...` in each service and grep logs when audit asks. (Cerbos's own PDP page names this: "a user who got let in or locked out.")

## Generated baseline (what a model makes from "home page for Cerbos, authorization platform for AI agents")
Dark navy hero with a soft yellow or purple glow, centred headline "Authorization for the AI Era" with one word in yellow, a shield or lock icon, a code-snippet card with traffic lights, a logo strip, three icon cards (RBAC / ABAC / ReBAC), a stats band (< 1 ms, 4.7k stars, 100x), a testimonial carousel, a dark CTA band "Ready to secure your agents?", a four-column footer. Cerbie appears small or not at all.

## Builders' spent lists read (zeitgeist sources)
- Hallmark `references/direction.md` § Spent and `fonts.md` (Poppins banned as default; Space Grotesk etc. saturated), `gates.md` (eyebrows, mono labels, accented word, card grids, drawn browser frames).
- Design Soul `zeitgeist.md` snapshot, December 2026: security/identity is leaving padlocks and navy; the pointed refusal is "calm specificity, showing the actual policy, log or decision". Cute mascots for AI products are peaking. Real product in the hero is rising.
- Impeccable `craft-floor.md` not read (Impeccable not chosen).
