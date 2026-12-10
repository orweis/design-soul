# Intake: Cerbos

Date: 10 December 2026 (captures of the current home page: 9 December 2026)

## Entry and authorisation
- Entry: **from a current site**, headless. Only the live URL https://www.cerbos.dev. No owner to interview, no source code.
- Medium and surface: a public marketing home page, desktop and phone.
- Authorised: the owner has agreed to a bespoke page (Hallmark `custom`). Default depth. Deliver as an **unofficial concept**.
- Life of the piece: a home page for a B2B security product, likely to live 12 to 24 months with copy changes in between. Seen by one person a few times during an evaluation, then rarely. Slow currents only.

## Material inventory
Real (tier 2, captured from the subject's own site):
- Home page text and screenshots (`../before/`), plus product PDP, Hub, how-it-works, pricing, about, blog index, one blog post (`captures/subject/`).
- Machine-readable twins of pages (`/index.md`, feature pages `.md`): a sample YAML resource policy, an ABAC policy, and a real sample decision log entry ("sally" viewing "expense1", `EFFECT_ALLOW`, `resource.expense.vdefault`). Saved in `captures/subject/*.md`.
- Brand facts fetched from the site's own CSS (`captures/brand/all.css`): Poppins (text), Fira Code (code); ink `#1b1c1e`; yellow `#ffc11e` / `#ffc42a`; warm greys `#dddcd9`, `#787776`; deep amber-brown `#77520a`.
- Marks downloaded as served: `cerbos.svg` (Cerbie + wordmark), `cerbos-logo.svg` (Cerbie on yellow tile), `cerbos-shield.svg`, `cerbos-xmas.svg` (seasonal hat), favicon, apple-touch icon. Copied to `after/assets/`.
- Facts on the home page: GitHub 4.7k; "< 1 ms decision time"; "100x faster launch"; "Skip the 12 months build time"; compliance list (SOC 2, SOC 3, HIPAA, ISO 27001, GDPR, FedRAMP, PCI DSS, NIS2, DORA); 4 awards; named testimonials (Rob Crowe, Chuck Hardy, Karen Kim, Joe Lines, Steve High, and others); customer logos; component names (Hub, Synapse, PDP, PEP SDK). All carried as found and listed for the owner to confirm.

Absent: no product screenshots of Cerbos Hub reachable (Hub is behind sign-in; play.cerbos.dev and docs.cerbos.dev were refused by the network). No photographs of people using the product. No measured brand-recognition data.

## Builders and locks
- Hallmark 2.0.0 at `.upstream/hallmark` (chosen: a public page rebuilt from a live URL, custom route).
- Impeccable at `.upstream/impeccable` (not used).
- No `design.md` / `DESIGN.md` in the folder. Brand truth taken from the fetched CSS (not memory).

## Access
- Fetch and render: yes (Playwright via `capture.js`). Allowed hosts only; docs.cerbos.dev, play.cerbos.dev, osohq.com, authzed.com refused.
- Image generation: available (`genimage.py`). Not needed: the subject's own material (policy, decision log, mascot) carries the page.
- Subagents: **no Agent or Task tool in this session.** All roles (scout, three sketchers, judge, blind reader, task walker, Hallmark reviewers) done in sequence by the lead, labelled as self-review. The blind read-back is the step most damaged.
- Browser for the task walk: headless Chromium via Playwright (real browser, scripted, no human).

## Targets
- Accessibility: WCAG 2.2 AA.
- First screen weight: under 300 KB excluding Google Fonts (marks are small SVGs).
- Widths: 320, 390, 1280x800, 1440x900, 1920.
