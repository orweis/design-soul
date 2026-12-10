# Plan: Permit.io home page concept

Builder: Hallmark 2.0.0, custom route. Budgets: hero head of 7 words or fewer, one sentence of 12 or fewer, two actions; about 80 words a screen; about 450 visible words; six to nine sections.

## Storyboard
| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Anything new? | Software Factory Security is live | Announcement bar, links to /software-factory-security | One linked line | quiet | — |
| 1 | What is this? | "Authentication says who. Permit decides what." Fine-grained authorization as a service, for applications, APIs, and AI agents. | The site's example decision, verbatim, verdict set huge | Headline left, record right (stacked on phone) | **loud** | Who else trusts it? How was it decided? |
| 2 | Is it real, is it safe? | Logos + four trust facts + Trust Center link | 14 customer logos as served; SOC 2 Type II, cloud/hybrid/on-prem, every decision logged, OPA/Cedar/OPAL | Logo grid, then a four-column fact row | quiet | Why would I need this? |
| 3 | Why not keep doing it in code? | "Stop rebuilding permissions in application code" | The site's own escalation: roles table, then tenants, attributes, relationship graphs, agents | A descending staircase of five lines, each larger indent; one closing sentence | medium | So how does it decide? |
| 4 | How was that decision made? | Five steps: Identity, Request, Policy decision point, Decision, Audit | Each step names the record line it fills, using the step texts from the site | Ordered list, horizontal at desktop, joined to the record's field names | medium, slow to read | Does this hold for agents? |
| 5 | What about my coding agents? | "Your coding agents became a factory. Secure the factory." | The site's own factory illustration (Akita, ghost agents); four rules from the site | Dark band: picture beside four short rules; one action | **loud** | And tool calls? |
| 6 | Where else is it checked? | "One agent action, four enforcement points." | The four questions from the site: MCP gateway, API gateway, Application, Database | A route: four stops, each a question, on the dark band's continuation | medium | Is it fast enough? |
| 7 | Is it fast? | Nexus PDP: 5.6 ms, 11.3 ms, 658/s | Benchmarks from the site, with the caption "One 2 CPU pod, measured October 2026." | Three figures set large, aligned | medium | — |
| 8 | What do I do now? | "Never build permissions again." | The Akita portrait (site's own picture) | Close: picture + head + two actions + docs link | loud | — |
| 9 | Footer | Tagline "Runtime Access Control for the AI Era", link map, attestations | Site's own footer | Link columns, wordmark, attestation line | quiet | — |

Seven sections plus bar and footer. The form changes at every boundary; the ground goes light, light, light-tinted, light, dark, dark, light, light, navy.

## Copy (every line from the site unless marked)
- Bar: "Software Factory Security for fleets of AI coding agents is live" + link "Learn more".
- Hero h1: "Authentication says who. Permit decides what." (site section head, promoted)
- Hero sentence: "Fine-grained authorization as a service, for applications, APIs, and AI agents." (dash replaced by a comma)
- Actions: "Start building" (app.permit.io), "Talk with our engineers" (Slack).
- Record: Allow / subject agent:invoice-assistant for user:dana@example.com / action approve / resource invoice:8841 (tenant: example-co) / reason dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit / decided by PDP in your VPC. Caption: "Example decision" (figcaption, site's label in sentence case).
- Logos h2: "Shipped by developers at the world's leading products".
- Trust row: as on site; link "Review our security program in the Trust Center".
- Section 3 h2: "Stop rebuilding permissions in application code". Staircase: "Most products start with a roles table and a pile of if statements." / "Then tenants show up." / "Then attributes." / "Then relationship graphs." / "Then agents acting on behalf of users." Close: "Fine-grained authorization is infrastructure, not a feature you rewrite every quarter." (shortened from the site's sentence: "— RBAC, ABAC, and ReBAC with an audit trail —" removed; listed)
- Section 4 h2: "How a permission decision is made". Steps verbatim from site.
- Section 5 h2: "Your coding agents became a factory. Secure the factory." Lead: "Most of them still run as the developer, with the developer's tokens." (site sentence, shortened: "and nothing in between asks whether an action should happen" kept? kept). Four rules: titles verbatim + first sentence of each. Action: "Explore Software Factory Security".
- Section 6 h2: "One agent action, four enforcement points." Questions verbatim. Close line: "A prompt injection that slips past one check still meets the next."
- Section 7 h2: "A distributed PDP for trillions of decisions." Figures verbatim; caption verbatim; link "See the Nexus PDP benchmarks".
- Section 8 h2: "Never build permissions again". Sentence: "Fine-grained authorization for your application, your APIs, and your agents." Actions: "Start building", "Book a demo"; link "Or explore the docs".
- 404 line (lead-written, not built: concept is one page): "That page is not in our policy. Try the docs or the home page."

## Left out of the home page (moved to the linked pages, nothing deleted from the site)
RBAC/ABAC/ReBAC explainer and "Banker can Approve Loan" policy panel; "Authorization as infrastructure" four bullets; "The same policies follow agents to every tool they call" gateway/application/data cards; "Delegate access. Bind it to intent." four cards and video; "Keep your IdP. Add authorization." list; "Developers first" four audiences; "Watch the decisions" Monitor/Detect/Recommend; "Control, data, and enforcement in one stack" and its tag list; "Elements, GitOps, and audit in one flow"; "Trusted where access control is mission-critical" tag list; "Securing AI coding agents? See how" (covered by the bar and section 5); 9 of 11 repeats of Book a demo / Talk with our engineers. All of these are reachable from the nav and footer link map, which is kept whole.

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `assets/permit-logo.svg`, `favicon.ico` | Downloaded from permit.io as served | Nav, footer, favicon |
| `assets/logos/*.svg` (14) | Downloaded from permit.io `/logos/customers/` | Logo grid, greyscale |
| `assets/software-factory.webp` | permit.io `/images/sections/software-factory.webp`, re-encoded | Section 5, illustrative (the brand's own illustration) |
| `assets/nature.webp` | permit.io `/images/hero/nature.jpg`, re-encoded | Section 8 portrait |
| Generated images | none | — |

## States and ordinary places
Links and buttons: hover, focus-visible (instant, purple ring), active. Images: alt text; if an image fails, the section still reads (text beside, not on top). The ordinary place chosen in advance for the read-back: **the footer**, where the tagline and attestation line sit, and the five-step list (each step names its record field). No forms, so no empty, loading or error states on this page.

Motion: none authored.

## Hallmark Picks block (custom run)
**Hallmark · v2.0.0**
- **Idea**: the product's answer is the picture; one decision with its reason opens the page.
- **Look**: ground oklch(97.6% 0.006 290), a violet-tinted light neutral (from the collar); ink the brand navy (#050816 in its CSS); accent the brand orange (#F76808 in its CSS) for actions only, navy ink on it; allow-green from the site's own ALLOW chip; faces Manrope (brand CSS) and IBM Plex Mono (brand CSS). Genre modern-minimal. Job: sign up (Start building), with Book a demo as the second motion.
- **Chrome**: nav as the brand's (wordmark, six items, GitHub stars, Get Started, Book a demo); a `<details>` menu under 64rem. Footer: navy, tagline beside link columns from the current footer.
- **Hero**: headline and sentence left, the example decision right at display size; stacked on the phone.
- **Signature**: "Allow", huge, over "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit".
- **Sections**: hero · proof (logos, trust facts) · why (staircase) · how (five steps) · agents (factory illustration, four rules) · route (four enforcement points) · figures (Nexus PDP) · close (Akita portrait) · footer.
- **Material**: real: the example decision, 14 logos, trust facts, Nexus figures, product names. Pictures: two of the brand's own Akita illustrations. Absent: product screenshots, quotes on the home page, counts, prices.
- **Sweep**: 0 FAIL · 0 REFLEX · 1 waived (49b) · 1 answered (F20) · 3 dismissed (42, 58 ×2) · hero-review in-thread 2 resolved · finish-review in-thread ship.
