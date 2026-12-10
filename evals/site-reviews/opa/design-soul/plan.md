# Plan

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Anything happening? | The 2026 survey is open | survey link | one-line banner, dismissible | quiet | |
| 1 | What is this? | OPA decides; your software enforces | the pets example: input.json, policy.rego, `{"allow": false}` as printed on the site | headline left on a slate field; a three-part strip, light / paper / dark, decision largest | loud | is it only allow or deny? |
| 2 | Is it only yes or no? | No: decisions can be any structured data | Agent Tool Calling example with its printed output (two deny messages) | dark-slate band, the decision list large, the policy beside it | loud | where else does it run? |
| 3 | Does it work where my traffic and clusters are? | The same Rego at the proxy (Envoy) and the cluster (Kubernetes) | the two real policies, site descriptions, Playground links | two columns of code on paper, no output (none printed by the site) | medium | what kinds of rule? |
| 4 | What kinds of rule can I write? | Almost any kind | the docs intro's five example questions | one large ruled list (from sketch A) | medium, slows to read | why bother decoupling? |
| 5 | Why take policy out of the code? | Productivity, performance, audit | the three value paragraphs, tightened; the KubeCon maintainer talk link | three columns of text under the site's own head, lead-ins inline | quiet, reading pace | who runs it? |
| 6 | Who runs it, who stands behind it? | 16 organisations shown on the site; CNCF Graduated | logo marks as served; CNCF line | a quiet even band, 8 + 8 | quiet | how do I start? |
| 7 | How do I start? | Write your first Rego policy | Playground, Slack, contributing, KubeCon schedule | the ending: a large head and three doors in a row, the split returns as the primary door | medium | |
| 8 | Footer | legal, links, CNCF mark | verbatim legal text | plain, paper | quiet | |

Adjacent forms differ: strip / band with list / two columns / ruled list / three text columns / logo band / doors.

## Copy (every heading and first-screen line)
- Banner: "The 2026 OPA Community Survey is open." + link "We need your input"
- H1: "OPA decides; your software enforces." (5 words; from the docs: "OPA decouples policy decision-making from policy enforcement.")
- Hero sentence: "Your software queries OPA with JSON and gets a decision back." (11 words; from the docs: "When your software needs to make policy decisions it queries OPA and supplies structured data (e.g., JSON) as input.")
- Actions: "Try it in the Playground" (primary, the site's own Playground link for this example) · "Read the docs"
- Strip captions: "input.json" · "policy.rego" · "decision" (real filenames from the site; "decision" replaces the site's unlabelled output box)
- Strip footnote: "Only the owner can update the pet's information." (the policy's own comment, shortened)
- H2: "Decisions are not only yes or no." (docs: "Policy decisions are not limited to simple yes/no or allow/deny answers.")
  - body verbatim: "OPA lets you enforce fine-grained policies over which tools an AI agent can call, what parameters are permitted, and how those tools can be used."
  - link: "Learn more about agent tool calling policy", "Open in OPA Playground"
- H2: "The same Rego at the proxy and the cluster." (6 words)
  - Envoy, Kubernetes: the site's descriptions, verbatim
- H2: "Almost any kind of rule." (docs: "you can describe almost any kind of rule in your policies")
  - the five questions verbatim (one case fix: "The System Calls" to "The system calls")
- H2: "Context-aware, Expressive, Fast, Portable" (verbatim)
  - three paragraphs tightened (listed in review.md, changed copy)
- Logo band caption: "Open Policy Agent is a Cloud Native Computing Foundation Graduated project." (verbatim)
- H2 ending: "Write your first Rego policy." (site card: "Write your first Rego Policy")
  - doors: "Play with Rego", "Join us on Slack", "Get involved" (the site's "Get started" is a stock action under Hallmark 19; its own line "Get involved with our project" supplies the verb)
  - "OPA at KubeCon + CloudNativeCon North America 2026." link "See the schedule"
- Footer legal: verbatim.

Welcome, wait and recovery lines:
- Welcome: the hero sentence.
- Wait: none (nothing loads; all examples are static, the site's "Loading..." placeholders are removed).
- Recovery: an image that fails shows its alt text; the logo band names each organisation in alt.

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| OPA mark `assets/opa-logo.png` | downloaded from the site | nav, footer, favicon |
| CNCF marks `assets/cncf-light.svg` | downloaded from the site footer | footer |
| 16 adopter marks `assets/adopters/*.svg` | the site's own embedded light variants | logo band |
| Code and JSON | decoded from the site's Playground links | hero, sections 2 and 3 |
| Generated images | none | |

## States and ordinary places
- Focus on every link and button, instantly; hover a colour change only.
- Banner dismiss: hides the banner with a script; with scripting off the banner stays (harmless).
- Nav under 60rem: a disclosure (`<details>`) holding the links, works without script.
- Missing image: alt text; the decision is text, never an image.
- Favicon: the OPA mark. Share card: title and description only (no image made).
- 404: not in scope (single page).
- The ordinary place named in advance for the deep check: **the captions on every code panel** (input.json on light slate, decision on dark slate) and **the footer**.

## Motion
None authored. Hover and focus colour changes, `prefers-reduced-motion` respected.
