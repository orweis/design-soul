# Intake: OpenFGA (openfga.dev)

Date: 10 December 2026. Lead: design-soul trial, headless.

## Entry, medium, surface, authority
- **Entry:** from a current site (live URL only, no source, nobody to interview). `references/inference.md` governs every reading.
- **Medium:** public marketing web page. **Surface:** the home page of openfga.dev.
- **Authorised:** a bespoke concept, Hallmark route `custom` (owner agreed per the trial brief). Default depth. The result is an **unofficial concept**, not a change to the live site.
- **Records folder:** `design-soul/` (in place of `.design-soul/`, per the brief).

## Material inventory
Real (tier 2, observed on openfga.dev, captured 9 and 10 December 2026):
- Home page copy (`before/before-text.txt`, `index.md` mirror): the name "OpenFGA™", "Fine-Grained Authorization", the one-sentence description, Quick start and Join us on GitHub, the Docker snippet, the "localhost:8080" line, four feature blocks (Model any authorization system, Works with your code, Blazing fast, Built in the open), CNCF Incubation Project, Get Involved, three ReBAC resources (Zanzibar Academy, Auth0 FGA Playground, Podcast), footer legal line.
- 21 adopter logos served by the site under the heading "Adopted by teams at" (`/img/adopters/*.svg`, downloaded unchanged to `after/assets/adopters/`).
- The OpenFGA wordmark SVG (inline in the page) and the icon (`/img/openfga-icon.svg`), the CNCF white icon.
- The GitHub star figure shown in the nav: "6267" (dynamic; carried as found, flagged for the owner).
- Docs material (tier 2): the Configuration Language sample model, the concepts page's worked example (`user:anne`, `viewer`, `document:new-roadmap`, `define viewer: [user] or editor`, check returns `{ "allowed": true }`), the docs nav (modeling guides, Authorization for Agents, Adopters list), Project page history (developed by Auth0/Okta, open sourced June 2022, CNCF Sandbox 2022, Incubating on October 28, 2025), the repository table, blog index (series "Fine-Grained News", Dynamic Conditions post of 21 Sept 2026).
- Site styling (brand truth, fetched CSS): ground `#272b33` family, green `#79ed83`, cyan `#20f1f5`, display Space Grotesk 500/600, body Inter. A generated dot-and-link grid in the hero, redrawn randomly on each load (two captures show two patterns).

Capturable: every page of openfga.dev (done, see `field.md`). The Playground (play.fga.dev) is not on the network allowlist: not captured.

Absent: any metric beyond "milliseconds" (no benchmark figures on the home page), testimonials or quotes, pricing (none exists: open source), team photographs, case-study numbers on the home page, any screenshot of the Playground.

## Builders and locks
- Hallmark 2.0.0 at `.upstream/hallmark` (chosen: a public page rebuilt from scratch). Impeccable present at `.upstream/impeccable`, not used.
- No `design.md` / `DESIGN.md`: no locked system. A real brand is named, so Hallmark's brand-truth step applies (colours and faces taken from the fetched CSS above, not from memory).

## Access
- Fetch and render: yes (Playwright via `scripts/capture.js`), allowlisted hosts only. Blocked: analytics hosts, kapa.ai widget, play.fga.dev, authzed.com (not tried; not on the list), Wikimedia.
- Image generation: available (`genimage.py`). Planned use: none unless a real picture would lift the piece; this subject's material is text, code and logos.
- Subagents: **no Agent or Task tool in this session.** Every role (scout, three sketchers, judge, blind reader, task walker, Hallmark's two reviewers) is done in sequence by the lead and labelled self-review. The blind read-back is the step most damaged by this.

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 300 KB excluding web fonts; no script needed to render; two font families at most from Google Fonts.
- Widths: 320, 390, 1280x800, 1440x900, 1920.
- Life of the piece: a project home page that lives for years, seen repeatedly by returning contributors and adopters. Slow currents only.
