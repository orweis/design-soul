# Intake: Open Policy Agent

Date: 10 December 2026 · Lead: Design Soul (headless trial)

## Entry and authority
- Entry: **from a current site**, headless. Only the live URL https://www.openpolicyagent.org. No interview, no source code.
- Medium: a public web page. Surface: the home page only.
- Authorised: a bespoke Hallmark **custom** concept for a public page (owner's agreement stated in the trial brief). Depth: default.
- Status of the output: an **unofficial concept**. Nothing here is the project's.

## Material inventory

### Real (tier 2, captured from the subject's own site, 9 and 10 December 2026)
- Home page text and renders: `../before/before-*.png`, `../before/before-text.txt`.
- Home page HTML (fetched 10 Dec): the four interactive examples decoded from their Playground links, each with policy and input:
  - API: `package application.authz`, pets ownership rule, input alice/bob, **output shown on the site `{"allow": false}`**.
  - Envoy: `package envoy.http.public`, GET `/` rule plus `Basic charlie`.
  - Kubernetes: `package kubernetes.validating.existence`, costcenter label rules, AdmissionReview input.
  - Agent Tool Calling: `package coding.tools`, four deny rules, **output shown on the site `["Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"]`**.
  - Hero snippet: `package payments` with `default allow := false` and three conditions (no input or output shown).
- Words on the site: the hero sentence; three value paragraphs (Developer Productivity, Performance, Audit & Compliance); "Context-aware, Expressive, Fast, Portable"; the general-purpose paragraph; the tab descriptions; the three community cards; footer legal text; the survey and KubeCon banners.
- Adopter logo wall, 16 marks as served by the site (light variants saved as SVG): Allstate, Atlassian, bankdata, Bloomberg, BNY, Capital One, Cisco, Goldman Sachs, Intuit, Marsh McLennan, Pinterest, SugarCRM, T-Mobile, Tripadvisor, Vodafone, Zalando. Carried as found; the site does not say what each uses OPA for.
- The OPA mark (helmet with horns, two slate greys and a light grey), 1024 px PNG, downloaded. CNCF footer mark SVG, downloaded.
- Status fact: "a Cloud Native Computing Foundation Graduated project".
- Docs pages captured: `/docs` (intro), `/docs/philosophy`, `/ecosystem` (`captures/subject/`).
- Links: Docs, Ecosystem, Play (play.openpolicyagent.org), GitHub org, Slack (slack.openpolicyagent.org), contributing docs, blog, community, security, support, Regal, Gatekeeper, Conftest, survey, KubeCon NA 2026 schedule, Maintainer Track Session video, Apache 2.0 licence, lfprojects.org policies.
- Brand facts from same-origin CSS: Inter declared as the body face; Docusaurus link blue `#3578e5`; the mark's greys (sampled from the PNG) about `#7d9199`, `#566366`, `#bfbfbf`.

### Can be captured
- The real site and its docs pages (done). The Playground (play.openpolicyagent.org) **was refused by the network** (ERR_TUNNEL_CONNECTION_FAILED): not seen.

### Absent
- Any metric (adoption counts, latency figures, GitHub stars, downloads). The page says Rego "is built for speed" but gives no number.
- Any quote or testimonial. Any case study. What each logo-wall organisation does with OPA.
- Any photograph. The Maintainer Track video (YouTube is blocked here).
- Version number, release date, pricing (none exists; open source).

## Builders and locks
- Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (chosen: a public page, custom route). Impeccable at `.upstream/impeccable` (not used).
- No `design.md` / `DESIGN.md` at any project root here. No locked system.

## Access
- Render and fetch: yes, via `capture.js` (Playwright) for the allowlisted hosts. The subject host works; play.openpolicyagent.org does not.
- Images: `genimage.py` available. Not expected to be needed: the subject's material is code and decisions.
- Subagents: **no Agent or Task tool is available in this session.** Every role (scout, three sketchers, blind judge, blind reader, task walker, Hallmark's hero and finish reviewers) is done by the lead in sequence and labelled self-review. The blind read-back is the step most damaged by this.
- Browser for the task walk: Playwright headless (scripted keyboard and viewport checks are possible; no human touch).

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 300 KB before fonts (one PNG mark, inline code, no hero image).
- Widths: 320, 390, 1280x800, 1440.
- Life of the piece: a project home page; lives years, revised a few times a year (banners change per event). Visitors are mostly returning developers heading to Docs or Play, plus evaluators arriving from a mention.
