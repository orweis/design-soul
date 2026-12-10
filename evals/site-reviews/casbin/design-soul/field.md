# Field: Apache Casbin

Field scout role done by the lead (no subagents available). Self-review. Captured 10 December 2026 with `capture.js` at 1440 and 390.

## Capture paths
Subject (`captures/subject/`): home is in `../before/`; `docs-overview-*`, `how-it-works-*`, `models-*` (Supported Models), `syntax-*` (Model Syntax), `blog-*`. `editor-*` is blank: editor.casbin.org is blocked by the network allowlist; recorded as unreachable. No pricing (open source), no about or careers page exists in the nav.
Cohort (`captures/cohort/`): `permit-*` (permit.io), `cerbos-*` (cerbos.dev), `opa-*` (openpolicyagent.org), `openfga-*` (openfga.dev), `keycloak-*` (keycloak.org), `okta-*` (okta.com, the incumbent). Substitute (hand-written `if user.role == "admin"` checks in the app) has no site; described, not captured. CASL and Cedar are named on the subject's comparisons page but were not reachable on the allowlist: not seen.

## The subject as a self-portrait (tier 2 unless noted)
| Look at | Observed | Reading | Conf. |
| --- | --- | --- | --- |
| Largest type | "Apache Casbin" ~72px, then "Open-source authorization for [clouds/web apps]" | The name and the category, not the mechanism, are what the makers put first | observed |
| Nav | Docs, Download, Plugins, Authorization Models, GUI Policy Editor, Blog, ASF, Help; no Pricing, no Contact sales | Not for procurement; for developers who read docs. Two of eight items go to the editor | inferred-high |
| Main verb | "Get Started" (docs) and "Try Online Editor" | Adoption starts by reading or by trying a model in the editor; no sale | observed |
| Who is shown | 34 adopter logos (AWS, Intel, VMware, NVIDIA, Docker, Cisco, Microsoft, Red Hat, IBM, T-Mobile …) | Wants to be read as safe for large companies | inferred-high |
| Docs vocabulary | PERM metamodel, `[request_definition]`, `sub, obj, act`, matchers, effect, adapters, watchers, BLP, Biba, LBAC, OrBAC, UCON | Expert audience; the docs are far more specific than the home page | observed |
| Blog celebrates | "How AWS Uses Apache Casbin in Its Visual Asset Management System", v2→v3 migration, matching explained | Adoption by big names, and the mechanism | observed |
| Least polished voice | Docs: "Casbin focuses only on authorization and does not store or verify passwords." | Plain, exact, a little dry: the real voice | inferred-high |
| What is shown | Clip-art icons (server stack, scales, monitor graph), a purple gradient field, a typing word; the real editor screenshot is fifth on the page | Does not trust the product to sell itself on the first screen | inferred-high |
| On every page | Gopher-with-shield logo, purple `#443d80`, Docusaurus chrome, star counts in footer | Candidate equity | observed |
| Only this site | The model itself is a four-part CONF file (PERM); the editor shows model + policy + request + result side by side; 15+ named access-control models | Seed of the direction | observed |
| Absent | No code on the home page first screen, no model file anywhere on the home page | A weakness: the one thing that differs is hidden | inferred-high |

**The gap.** The home page says "a powerful and efficient open-source access control library that supports multiple authorization models" (a sentence any cohort member could sign). The docs show what it actually is: an access-control model written as a four-section config file (`[request_definition]`, `[policy_definition]`, `[policy_effect]`, `[matchers]`) plus a CSV of policy lines, enforced the same way in a dozen languages. "You can change or upgrade your authorization mechanism by modifying the configuration file" is on the home page, in body text, third paragraph down. The commission is to move that file to the front.

## Equity audit (proxy for equity, not measured)
| Asset | Persistence | Prominence | Cohort uniqueness | Call |
| --- | --- | --- | --- | --- |
| Gopher-with-shield mark | every page, favicon, footer | small (nav 32px) | unique; OPA has a different mascot, Permit a dog photo | keep, stage larger |
| Purple `#443d80` | links, active nav, hero, buttons, every page | high | Permit uses violet on buttons; others not | keep as the one anchor hue, solid, never as a gradient |
| Hero purple-to-pink gradient + glow | home only | very high | gradient fields common in category | drop (Hallmark Floor 2a; fading current) |
| Name lockup "Apache Casbin (Incubating)" | title, footer | high | n/a | keep exactly |
| Online editor | nav twice, hero action, section | high | OPA has Rego Playground (same relationship) | keep as the second action, show it |
| Adopter logo wall | home + /users | high, bottom | OPA, Permit, Okta, Keycloak-none also show logos | keep, as captured, with link to /users |
| Language icon row | home, docs | medium | unique to Casbin's multi-language claim | keep, smaller |
| Star counts per repo in footer | every page | low | unique | keep |
| Clip-art illustrations | home only | high | generic | drop: decorative, carry no fact |

## Cohort table
| Site | First-screen claim (verbatim) | Main action | Hero shows | Ground / accent / type | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Permit.io | "Runtime Access Control for the AI Era." | Start building / Book a demo | generated painting of a dog in a castle town | dark photo / violet / grotesk | GitHub 5.5k, SOC 2 | the mascot photo-illustration |
| Cerbos | "Authorize every identity. Govern every action." | Book a demo / Try Cerbos | tabbed feature cards, cat mascot | white / black buttons / geometric sans | GitHub 4.7k, ebook | tabs by persona (Security, Engineering, IAM) |
| OPA | "OPA is a policy engine that streamlines policy management…" | none above fold | a real Rego policy (`package payments … allow if`) | white / orange banner / system sans | logo row, CNCF Graduated | code is the hero |
| OpenFGA | "OpenFGA — Fine-Grained Authorization" | Quick start / GitHub | dot-grid diagram in green | near-black / neon green / sans | GitHub 6267, CNCF | docker run snippet second |
| Keycloak | "Open Source Identity and Access Management" | Get Started / Download | 3D logo on low-poly gradient | coral gradient / blue / sans | news list dated | dated news strip under hero |
| Okta (incumbent) | "Bring agents out of the shadows" | Dive deeper / Contact sales | staged photo, neon stars | dark blue / blue / sans | phone number | phone number in header |
| Casbin (subject, last) | "Apache Casbin / Open-source authorization for clouds" | Get Started / Try Online Editor | purple gradient, typing word, logo strip | purple field / pink-violet gradient text / Inter | OpenSSF Passing, logos | the CONF model (not on home) |

## Sameness map (counts over the 6 cohort sites, subject excluded)
| Convention | Count | Reason | Load-bearing or habit |
| --- | --- | --- | --- |
| Two actions in the hero, one filled one outline | 6 of 6 | one for doers, one for evaluators | load-bearing (keep two, make them specific) |
| Headline is a category claim ("authorization", "identity") | 5 of 6 | SEO and recognition | habit (only OPA states mechanism) |
| GitHub star count in the header | 3 of 6 (Permit, Cerbos, OpenFGA) | open-source credibility | load-bearing for OSS |
| Adopter logo row near the top | 3 of 6 (OPA, Permit, Okta) | safety for buyers | load-bearing, if real |
| Dark or saturated hero ground | 4 of 6 (Permit, OpenFGA, Keycloak, Okta) | drama, "security" mood | habit |
| Mascot or illustration standing in for the product | 4 of 6 (Permit dog, Cerbos cat, Keycloak 3D logo, Okta staged photo) | warmth | habit |
| Real code or config in the first screen | 1 of 6 (OPA), 2 of 6 counting OpenFGA's snippet below the fold | shows developers the mechanism | load-bearing |
| AI agents in the headline or banner | 4 of 6 (Permit, Cerbos, Okta, OpenFGA "Ask AI") | season | habit (Casbin's blog covers it; home does not) |
| Three-feature tile row below hero | 4 of 6 + subject | template | habit |

## Generated baseline
From a bare brief ("home page for Apache Casbin, open-source authorization library"): a dark navy-to-violet gradient hero with a glowing orb, headline "Authorization made simple" with "simple" in gradient text, a sub-line "Powerful, flexible access control for any application", buttons "Get Started" and "View on GitHub", a floating code card on the right with a Go snippet and a soft glow, a logo marquee "Trusted by", a bento of three to six feature tiles (RBAC, ABAC, Multi-language, Adapters) with icons in rounded squares, a language icon grid, a CTA band "Start securing your app today", and a four-column dark footer. The current site already sits close to it (gradient field, gradient word, clip-art tiles).

## References from outside the category (for the sketchers)
- The subject's own documents: a `.conf` file with four bracketed sections is already a document format with a fixed order. Relationship to borrow: the file's section order is the page's order. Literal to avoid: an editor window frame.
- Printed matter: a railway timetable keeps every row to one exact format so you can read across. Relationship: the feature-by-language table read like a timetable. Avoid: fake ink texture.
- Workshop: a test jig holds the part still so one measurement can be taken. Relationship: the request held against the model and policy, the verdict read off. Avoid: drawings of tools.
