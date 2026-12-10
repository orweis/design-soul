# Soul statement: Apache Casbin (inferred, headless; unofficial concept)

Tiers: 2 = subject's own site, 3 = cohort, 5 = category prior. Confidence: observed / inferred-high / inferred-low.

| Line | Statement | Tier · conf. |
| --- | --- | --- |
| **Who, when** | A backend developer adding permissions to an app in Go, Java, Node.js, Python, PHP, .NET or Rust, who is about to write role checks by hand (or has, and they have grown), and reaches the home page from a search or a GitHub link before opening the docs. | 2 (docs guides: "RBAC in Go with Gin", "RBAC in Node.js with Express"…) · inferred-high |
| **The job** | Decide who may do what in the app, and be able to change that rule later without rewriting the code that asks. | 2 ("You can change or upgrade your authorization mechanism by modifying the configuration file") · inferred-high |
| **The belief** | The access-control *model* belongs in a configuration file, not in code: ACL, RBAC, ABAC and the rest are four short sections (request, policy, effect, matchers) you can edit. | 2 · observed as a statement of fact on home and How It Works; as a *belief rivals do not act on*: inferred-low (hypothesis) |
| **The enemy** | Not stated by the maker. Left out. | unknown |
| **The tension** | Very small (a four-line file, "to keep the library lightweight") and very wide (15+ named models, a dozen languages, dozens of storage adapters). | 2 · inferred-high |
| **The one detail** | A complete ACL model is four bracketed sections and four lines: `r = sub, obj, act` / `p = sub, obj, act` / `e = some(where (p.eft == allow))` / `m = r.sub == p.sub && r.obj == p.obj && r.act == p.act`. Asked `alice, data1, read`, it answers true. | 2 · observed (How It Works) |
| **Only-ness** | "The only authorization library whose access-control model is itself a four-part config file, enforced the same way across a dozen languages." Substitution: OPA (policy is Rego code, model not a file: false), OpenFGA (one relationship model in a DSL: false), Cerbos (YAML policies, model fixed: false), Permit (a service: false), Keycloak (an identity server: false), Okta (false). Holds. | 2+3 · inferred-high |
| **The refusal** | No clip-art illustrations, no gradient field, no typing word in the headline, no "AI" in the hero. Missed by: whoever liked the current lively purple hero; visitors who skim for AI-agent support (it stays one click away in the docs). | self |
| **The feeling, in order** | 5 s: "it's a small file that decides access." 30 s: "the same file works in my language and my database, and big companies run it." Carry away: the four section names. | 5 · hypothesis |
| **Voice** | Plain (never cute), exact (never pedantic), brief (never curt). Welcome: "Apache Casbin decides who can do what, from a model file and a policy." Error/404: "No page at this path. The docs index lists every page." | 2 (docs voice) · inferred-high |
| **Equity** | Gopher-with-shield mark; purple `#443d80`; the "Apache Casbin (Incubating)" lockup; the online editor as second action; adopter logos as captured; language marks; per-repo star counts in the footer. All proxy, not measured. | 2 · observed |
| **Absent proof** | Quotes from adopters, download counts, performance figures on the home page, why any adopter chose it. | — |
| **Life** | Years, revised a few times a year. Seen once by an evaluator; rarely by a returning user, who goes straight to the docs. | 5 · inferred-low |

## Three inferences the direction depends on
1. **Visitors are developers who will read a config file.** Overturned if analytics show most home traffic is non-technical (managers comparing vendors).
2. **The CONF model is the difference worth leading with,** more than the logo wall. Overturned if the owner says adoption is driven by "who uses it" more than by how it works (then logos move up, the file stays second).
3. **The purple gradient hero has little equity** compared with the mark and the colour. Overturned if returning users or the ASF community identify the site by that hero.

## Position
1. **Codes kept.** Top nav with Docs, Download, Plugins, Authorization Models, GUI Policy Editor, Blog, ASF, Help, search, language and GitHub; two actions in the first screen ("Get Started" to docs, the online editor); real code in the first screen (load-bearing for developers, cf. OPA); adopter logos (real, as captured) with a link to /users; footer link groups, star counts, the ASF incubation and trademark text verbatim.
2. **The code broken.** The category's (and the current site's) atmospheric hero, a coloured field with a mascot, illustration or gradient standing in for the product, is replaced by **the model file itself as the page's spine**: the four PERM sections, set as the page's real structure. It shows in the first screen (the file, set large) and in the section heads below.
3. **The claim.** The access-control model is a file you edit (site's own words: "You can change or upgrade your authorization mechanism by modifying the configuration file").
4. **The demonstration.** The ACL model from How It Works, with its policy lines and the request `alice, data1, read` answered; then the real editor capture with RBAC requests answered `true` / `false`.
5. **The device.** The bracketed section head, `[request_definition]`, `[policy_definition]`, `[policy_effect]`, `[matchers]`: the CONF file's own syntax. Large in the hero (the file); small as the label on each section below; at favicon size the existing mark stays (the device does not replace the logo). Monochrome-safe, since it is type.

Claim, demonstration and device are one idea: the model is a short file.

## Zeitgeist verdicts (life: years, so only slow currents)
| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Purple-to-pink gradient hero, gradient word | fading / Floor-banned in Hallmark | current site; snapshot; Hallmark 2a | refuse | hero ground is a flat tinted paper; the purple is solid ink only | the colour is equity, the gradient is not |
| Real product in the hero | rising | OPA 1 of 6; snapshot | ride | the model file + verdict in the first screen; the editor capture | the mechanism is the difference |
| Mascot / illustration as hero | peaking | 4 of 6 cohort | refuse (but keep the mark at its size) | no clip art anywhere; the gopher stays in the nav and footer | the mark is equity, illustrations are not |
| Mono as brand voice | saturated | both builders' lists | refuse | mono only on real CONF and CSV lines; labels and heads in the sans | code is the material, not a costume |
| AI-agent headline | peaking in cohort | 4 of 6 | ignore on the home page | not in the hero; the blog stays linked | the home page did not claim it |
| Dark mode | expectation | current site has a toggle | ride (keep `prefers-color-scheme`) | tokens swap | wiring kept |
| Logo wall "Trusted by" | saturated as an eyebrow form | Hallmark 54 | keep the logos, refuse the eyebrow | the section opens with the site's own question as a head | logos are real |

The broken code (atmospheric hero) and the pointed refusal (gradient + clip art) are the same move.

**Strongest reason this might be wrong:** a config file is not a picture, and the first screen may read as "documentation", losing the evaluator who wanted reassurance (logos) first. Reopen if the blind reader cannot say what the product is in one sentence, or calls it a docs page.
