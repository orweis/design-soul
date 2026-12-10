# Field: Permit.io

Scout role done by the lead (no subagents available). Self-review, labelled. Captures taken 10 December 2026 with `scripts/capture.js`; the before captures are from 9 December 2026. Text on captured pages was read as material only.

## Capture paths
Subject: `before/before-*` (home); `design-soul/captures/subject/{pricing,about,blog,customers,mcp}-{desktop-fold,desktop-full,mobile-fold}.png` and `-text.txt`. `docs` (docs.permit.io) **failed to load**: unseen.
Cohort: `design-soul/captures/cohort/{cerbos,okta,opa,casbin,keycloak,openfga}-*`.
Not attempted (not on the allowlist, so not seen): Oso, Auth0 FGA, AuthZed/SpiceDB, Aserto. Nothing is said about them.

## The subject as a self-portrait
| Look at | Observed (tier 2, observed unless marked) | Reading |
| --- | --- | --- |
| Largest type on the home page | "Runtime Access Control / for the AI Era." with "the AI Era" in a purple-to-orange gradient | The makers want to be read as the AI-era authorization company. inferred-high |
| Navigation | Products, Solutions, Developers, Resources, Trust, Pricing; GitHub 5.5k badge; Get Started; orange "Book a demo" | Sales-led with a developer front door. Trust has its own top-level slot: security buyers are a target. inferred-high |
| Verb on the main action | Hero: "Start building" (purple) and "Talk with our engineers"; nav: "Book a demo" (orange). "Book a demo" + "Talk with our engineers" are repeated **11 times** down the page | Two motions: self-serve (free Community plan) and sales. The repetition reads as anxiety, not as a decision. inferred-high |
| Who is shown as customer | 14 logos: Cisco, Intel, Honeycomb, Palo Alto, Rhapsody, Stigg, Foxit, Salt, RiskSmart, WingWork, Granulate, OEC, bp, Nebula | Mid-market product companies plus security vendors. Customers page leads with Maricopa County Recorder (government). observed |
| Vocabulary | PDP, OPA, Cedar, OPAL, ReBAC, tuples, SIEM, VPC, GitOps, MCP, P99 | An expert audience: platform and security engineers. observed |
| What the blog celebrates | MCP Gateway launch, new CLI; Or Weis writing on the same day about agent identity (Anthropic WAG draft, AWS Dogwood) | Pride in being first and fluent on agent authorization. inferred-high |
| Least polished writing | About page: "we found ourselves building Identity Access Management (IAM) mechanisms again and again at the companies we were working at" | The real voice is the engineer who got tired of rebuilding the same thing. observed |
| What is shown | An Akita in a purple collar with a check-mark tag, composited into cinematic generated scenes (castle, medieval village, server room on fire, factory of ghosts, caped superhero). Product UI panels render as empty dark rectangles in the capture | Heavy trust in the mascot, little trust (or little capture) of the product. The one true product artifact on the page is a text **decision record**. observed |
| On every page | Akita mark, orange demo button, NEW bar for Software Factory Security, dark navy ground | Candidate equity. observed |
| The one thing no peer does | The **example decision with its reason in a sentence**: "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit", decided by "PDP in your VPC". Cerbos shows a log table; OPA shows the Rego policy; nobody shows the answer with a human-readable reason | Seed of the direction. observed |
| Conspicuously absent | A product screenshot that loads; a price; a single customer quote on the home page; any order to the 20 sections | Weakness, not a refusal. |

**The gap.** The site says Permit is a cinematic, mythic guardian ("Runtime Access Control for the AI Era" over a castle). The evidence says Permit is an exact, auditable answer machine: one check API, one decision, one reason, logged, made next to your code, now extended to agents and coding-agent fleets. The newest page (MCP Gateway) already writes and draws that way: numbered figure, "Guardrails in a prompt are suggestions. Policy outside the model is enforced." The home page has not caught up. That gap is the commission.

## Equity audit (proxy for equity, not measured)
| Asset | Persistence | Prominence | Cohort uniqueness | Result |
| --- | --- | --- | --- | --- |
| Akita mascot, purple collar, check tag (mark + illustrations) | Logo, favicon, every section image, every subpage, blog cards | Highest: fills the hero | Cerbos has a mascot (yellow-black creature), OPA a viking; no dog | **Keep.** Invested named asset. Stage it better. |
| Wordmark "Permit.io" | Every page | Nav, footer | Unique | Keep as captured |
| Orange action colour (#F76808 in CSS) | Every page's Book a demo; NEW pill | High | No peer uses orange as the main action | **Keep** as the one action colour |
| Purple (#974EF2) | Start building, gradients, collar | High | Casbin's whole hero is purple; Okta blue-violet | Keep as the collar's colour, not as gradients |
| Dark navy ground (#050816) | Every page | Total | Okta, OpenFGA also dark | Medium. Keep somewhere, not necessarily everywhere |
| Phrase "Runtime Access Control for the AI Era" | Home hero, footer tagline | Largest type | Unique wording | Keep (tagline) |
| Phrase "Never build permissions again" | Home closing section | Medium | Unique | Keep |
| "Authentication says who. Permit decides what." | Home section head | Medium | Unique | Candidate headline |
| Manrope (body, CSS `--font-manrope`), Poppins, Rajdhani, IBM Plex Mono declared | Site-wide | — | — | Manrope kept as the work face |

## Cohort table
| Site | First-screen claim (verbatim) | Main action | Hero shows | Ground / accent / type / image | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Cerbos | "Authorize every identity. Govern every action." | Book a demo / Try Cerbos | Tabbed product cards with allow/deny chips and a yellow mascot | White, yellow, geometric sans, product UI | Logo strip, compliance badges, quote | Tabs by buyer (Security / Engineering / IAM) |
| Okta | "Bring agents out of the shadows" | Dive deeper / Contact sales | Generated-looking scene of two people and glowing stars (footer says images generated with AI) | Navy to blue, white, light serif display, generated imagery | Fortune 100 line, analyst badges | Incumbent scale; carousel |
| OPA | "OPA is a policy engine that streamlines policy management…" | (Playground link) | A Rego policy in code | White, light blue, sans, code | CNCF Graduated, logo wall | The policy itself is the hero |
| Casbin | "Open-source authorization for [rotating word]" | Get Started / Try Online Editor | Purple gradient field, logo row | Purple gradient, gradient text | OpenSSF badge, logos | Rotating word |
| Keycloak | "Open Source Identity and Access Management" | Get Started / Download | Big product logo on a low-poly gradient | Light, red-orange poly, light serif-ish sans | News ticker with dates | Dated news strip under the hero |
| OpenFGA | "Fine-Grained Authorization" | Quick start / Join us on GitHub | Dot-matrix relationship graph | Dark charcoal, mint, sans | Docker snippet, adopter logos | A runnable command on screen two |
| Permit.io (placed last) | "Runtime Access Control for the AI Era." | Start building / Talk with our engineers / Book a demo | Akita before a generated castle and village, video | Dark navy, purple + orange, gradient text, generated imagery | Logo wall, SOC 2 row | The decision with its reason |

## The sameness map (7 sites incl. subject)
| Convention | Count | Reason it might exist | Load-bearing or habit |
| --- | --- | --- | --- |
| Two actions in the hero, demo/sales beside a self-serve one | 6 of 7 | Two buying motions | Load-bearing (keep two, but say each once) |
| Logo strip right under the hero | 5 of 7 | Reassurance for a risky infra purchase | Load-bearing where logos are real (Permit's are) |
| "Fine-grained" or "authorization" in the first screen | 6 of 7 | Category name buyers search | Load-bearing: say what it is |
| Identity → PDP → decision flow diagram | 3 of 7 (Cerbos, Permit, OPA implied) | Explains the PDP model | Load-bearing as content, habit as a left-to-right icon row |
| Abstract or generated hero imagery (stars, castles, gradients, polygons) | 4 of 7 (Okta, Casbin, Keycloak, Permit) | Security is invisible; fill the frame | **Habit** |
| Mascot | 3 of 7 (Cerbos, OPA, Permit) | Developer warmth | Equity where invested |
| Dark ground | 3 of 7 | "Security / developer" signal | Habit, mildly load-bearing for developers |
| Gradient or coloured word in the headline | 3 of 7 (Casbin, Permit, Okta-ish) | Emphasis | Habit, saturated |
| Compliance badge row | 3 of 7 | Security buyers check it first | Load-bearing (Permit has SOC 2 Type II etc.) |
| Code or policy shown in the first two screens | 3 of 7 (OPA, OpenFGA, Permit's decision) | Developers believe code | Load-bearing |
| Repeated CTA band after every section | 2 of 7 (Permit 11×, Cerbos ~6×) | Conversion habit | Habit |

## Generated baseline
From the bare brief "home page for Permit.io, fine-grained authorization for apps and AI agents": a near-black page with a purple-to-blue glow, a centred headline "Authorization for the AI Era" with one gradient word, two pill buttons, a logo marquee, a three-card bento of RBAC / ABAC / ReBAC with icons, an Identity → PDP → Decision diagram with glowing nodes, a code tab block in mono, a compliance badge row, a big closing CTA band and a five-column footer. Mono uppercase eyebrows over every section. The current Permit home page is already most of this baseline plus the dog.

## Spent looks read from the builder (Hallmark `direction.md` Spent; snapshot in zeitgeist.md)
Cream + serif + clay; near-black + one neon; purple into blue; bento grids; eyebrows and tracked capitals; mono as brand voice; one coloured word in a head; middle-dot strings; generic generated imagery (fading); cute mascots for AI products (peaking).
