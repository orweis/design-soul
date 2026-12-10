# Field: Open Policy Agent

Scout role done by the lead (no subagent tool in this session). Self-review, labelled as such.

## Captures
Subject (tier 2):
- Home: `../before/before-desktop-fold.png`, `before-desktop-full.png`, `before-mobile-fold.png`, `before-text.txt` (9 Dec 2026)
- Home HTML and same-origin CSS fetched 10 Dec 2026 (scratch; findings recorded in `intake.md`)
- Docs intro: `captures/subject/docs-*` (10 Dec)
- Philosophy: `captures/subject/philosophy-*` (10 Dec)
- Ecosystem: `captures/subject/ecosystem-*` (10 Dec)
- Playground, play.openpolicyagent.org: **unreachable** (network refused). Not seen.
- Pricing, about, careers: do not exist for this project. Changelog/blog index: not captured (budget); the blog link exists in the footer nav.

Cohort (tier 3), home pages captured 9 Dec 2026 for the sibling trials, read here from disk, not modified:
- Cerbos `../../cerbos/before/` · OpenFGA `../../openfga/before/` · Apache Casbin `../../casbin/before/` · Permit.io `../../permit/before/` · Keycloak `../../keycloak/before/` · Okta `../../okta/before/`
- Substitute: authorization written by hand inside each service (no site; described from OPA's own Philosophy page: "Today policy is often a hard-coded feature of the software service it actually governs").

## The subject as a self-portrait (tier 2 unless noted)

| Look at | Observed | Reading | Confidence |
| --- | --- | --- | --- |
| Largest type on home | None is large. The hero is a 20px grey centred sentence beside a code block; the largest object on the screen is the Rego snippet. | The makers think the code matters more than any claim. They do not trust a slogan. | inferred-high |
| Nav order | Docs, Resources, Projects, Ecosystem, Play, GitHub, Slack, theme, Search, Ask AI. No Pricing, no Contact, no Sign up. | A project, not a vendor. Built for people who already know they want docs. | observed |
| The main action | There is no button in the hero. The first actions are "See the schedule" (KubeCon) and, far below, "Evaluate", "Open in OPA Playground", "Play with Rego". | The real conversion is "try the policy". The site makes you scroll to do it. | inferred-high |
| Who is shown | A 16-logo wall: banks (Goldman Sachs, BNY, Capital One, Bloomberg, Allstate, Marsh McLennan, bankdata), plus Atlassian, Cisco, Intuit, Pinterest, T-Mobile, Vodafone, Zalando, Tripadvisor, SugarCRM. | Regulated enterprises. The wall is proof by company, not by quote. | observed |
| Docs vocabulary | "decouple policy decision-making from policy enforcement", "input", "structured data", "AdmissionReview", "bundles", "decision logs". | Expert platform and security engineers. | observed |
| Least polished writing | "Checkout the Maintainer Track Session", "The examples below are interactive!", "Run your first Rego policy!" | The real voice is a maintainer's: direct, a little excited, practical. | inferred-high |
| What is shown | Code, four times. Three 3D clip-art icons (gear, lightning, magnifier). An empty video frame (the embed did not load). | They trust the product to sell itself, then dilute it with clip art. | observed |
| On every page | The helmet mark, the orange survey banner (seasonal), Inter, Docusaurus chrome, light code blocks. | The helmet is the only owned asset. | observed |
| The only-ness, even badly | Every example on the page is a real policy with a real input and, in two cases, a real decision printed: `{"allow": false}` and `["Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"]`. | The decision is the product. No peer prints a decision on its home page. | inferred-high |
| Conspicuously absent | No headline. No number. No quote. No picture of anyone. | A refusal of marketing that could be made louder, or a neglect. | inferred-low |

**The gap.** The site says OPA "streamlines policy management across your stack" (a category sentence any peer could sign). The evidence says OPA is a thing you send a question to and it sends back a decision, computed from a policy you can read. The page has the decision (two of them are printed on it) but buries it under a tab, a banner and clip art. The commission is to put the decision first.

## Equity audit (proxy for equity, not measured)

| Asset | Persistence | Prominence | Cohort uniqueness | Verdict |
| --- | --- | --- | --- | --- |
| Helmet mark (two slate halves, light grey horns, white dot) | nav, favicon, Playground card, docs | small (32px) | unique; peers use a cat, a pixel grid, a dog, a hexagon | keep, stage larger |
| Rego code as the first object | home hero, every tab, docs | largest object above the fold | OpenFGA shows a docker command lower down; Casbin none above fold | keep, make it the hero's subject |
| `default allow := false` | in three of the five examples | mid | Rego syntax, unique to OPA | keep; candidate device |
| Slate grey of the mark | mark only | low | Keycloak uses grey but with cyan | keep as the anchor neutral |
| Inter body face | sitewide | everywhere | common (OpenFGA, many) | not equity; body may change |
| Docusaurus blue links (#3578e5) | sitewide | links | framework default | not equity |
| Orange banner | seasonal | top bar | Permit and Cerbos also run top banners | not equity; keep the function, not the colour |
| Adopter logo wall | home only | mid | OpenFGA, Casbin, Permit carry walls | keep as fact; it is real |
| "CNCF Graduated" line | home twice, footer | low | OpenFGA is CNCF (incubating, not stated as graduated on its page) | keep; it is a status fact |

## Cohort table (tier 3, observed from captures)

| Site | First-screen claim (verbatim) | Main action | Hero shows | Ground / accent / type | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Cerbos | "Authorize every identity. Govern every action." | Book a demo / Try Cerbos | tabbed feature panel, mascot | light warm, yellow, geometric sans | GitHub 4.7k | mascot on a gold tile |
| OpenFGA | "OpenFGA — Fine-Grained Authorization" | Quick start | generated dot-graph pattern | dark, green-cyan, grotesk | GitHub 6267, logos below | dot pattern as art |
| Apache Casbin | "Open-source authorization for clouds" (rotating word) | Get Started / Try Online Editor | logo wall, purple glow | purple dark, gradient text | logo wall in hero, OpenSSF badge | rotating language word |
| Permit.io | "Runtime Access Control for the AI Era." | Start building / Book a demo | generated photo of a dog before a castle | dark photo, purple-orange | SOC 2 line, GitHub 5.5k | mascot dog in a fantasy scene |
| Keycloak | "Open Source Identity and Access Management" | Get Started / Download | huge logo on low-poly gradient | coral gradient, blue | GitHub 38.3k, news strip | news strip with dates |
| Okta | "Bring agents out of the shadows" | Dive deeper / Contact sales | staged photo of two people, glowing sparkles | navy-violet, blue | none above fold | phone number in top bar |
| **OPA (current)** | "OPA is a policy engine that streamlines policy management across your stack…" | none in hero | Rego snippet, light | white, no accent, Inter | logo wall, CNCF line | a real policy as the hero |

## Sameness map (counts over the six cohort sites)

| Convention | Count | Reason it may exist | Load-bearing or habit |
| --- | --- | --- | --- |
| Two buttons in the hero, one "start/try", one "demo/contact/download" | 6 of 6 | gives evaluators and buyers each a door | load-bearing for vendors; habit for a project with nothing to sell |
| Large centred or left headline that is a category claim ("authorization", "access") | 6 of 6 | tells a scanning visitor the category | the category tell is load-bearing; the slogan is habit |
| Dark or saturated colour field in the hero (OpenFGA, Casbin, Permit, Keycloak, Okta) | 5 of 6 | reads as "serious infra" / "premium" | habit |
| A picture that is not the product (pattern, mascot, photo, logo art, glow) | 6 of 6 | fills the right half | habit |
| Product or code visible in the first screen | 0 of 6 | none of them shows it first | the missing convention |
| GitHub star count in nav | 4 of 6 | open-source credibility | load-bearing for OSS; OPA does not show one (absent: no number to carry) |
| Logo wall on the home page | at least 3 of 6 observed in text (OpenFGA "Adopted by teams at", Casbin in hero, Permit "Shipped by developers at"); Keycloak none; Cerbos and Okta not checked below the fold | proof by company | load-bearing |
| Top announcement banner | 4 of 6 | events, launches | load-bearing function, habit placement |
| Mascot or character | 2 of 6 (Cerbos, Permit) | memorability | owned by them |
| "AI agents" in first screen | 3 of 6 (Cerbos, Permit, Okta) | the season | habit of the season |

## Generated baseline (what a model makes from "a home page for Open Policy Agent")
A dark navy ground, a large white headline such as "Policy as code for the cloud-native stack" with one word in a teal or violet accent, a sub-line, two buttons ("Get started", "View on GitHub"), a dark editor frame on the right with traffic-light dots holding a Rego snippet, then a logo strip on grey, three feature cards with icons (Decoupled, Fast, Auditable), a tabbed use-case section, a CNCF badge band and a four-column dark footer. Mono labels in tracked caps. This is the cohort's average plus a fake editor window.

## Installed builders' spent looks (read 10 Dec)
- Hallmark `direction.md` Spent and `gates.md`: cream + serif + clay; near-black + one neon; pale ground + timid accent; a hue picked for the category (blue for software); Inter/Roboto/system as display; centred head over three cards; eyebrows, tracked caps, mono labels, one coloured word; middle-dot strings; editor and OS window frames.
- Impeccable: not read in depth (not the chosen builder). Saturation judged from Hallmark lists plus the Design Soul snapshot.
- On two lists (saturated): mono as brand voice; eyebrows and tracked caps; the dark product page with thin borders; one accented word in a headline.

## Task walk (alternatives, from the same question)
Question in the visitor's words: "What does OPA actually do with my request, and how do I try it?"
| Alternative | Entry | First decision asked | Proof visible before commitment | Ends |
| --- | --- | --- | --- | --- |
| OPA today | home | none in hero; scroll to tabs, press Evaluate | snippet, logos, two printed decisions under tabs | Playground (external) |
| OpenFGA | home | Quick start | docker command | docs |
| Casbin | home | Get Started or Online Editor | logo wall | docs or editor |
| Cerbos | home | Book a demo or Try | GitHub count, tab panel | sales or signup |
| Hand-written checks | none | none | none | code review |
