# Intake: Permit.io

Date: 10 December 2026. Lead: design-soul trial, headless.

## Entry and authorisation
- Entry: **from a current site**, headless (no interview, no source code, only https://www.permit.io).
- Medium and surface: public marketing home page, desktop and phone.
- Authorised: a bespoke concept (Hallmark `custom`) for the home page. Default depth. Delivered as an **unofficial concept**; every inferred line awaits the owner.
- Work folder: `evals/site-reviews/permit/` only. Records in `design-soul/` (not `.design-soul/`).

## Builders and locks
- Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (chosen: a new public page, built from scratch as a concept). Custom route, `direction.md` replaces the theme deal; Floor, gates, stamp and sweep hold.
- Impeccable at `/home/user/design-soul/.upstream/impeccable` (not used: not an app surface).
- No `design.md` / `DESIGN.md` in the folder. No locked system. Brand truth taken from the live CSS (see below), never from memory.

## Access
- Fetch and render: yes, through an allowlist. permit.io and www.permit.io render. `docs.permit.io` **did not load** (chrome error page): docs landing is unseen. Analytics, video hosts (vidyard), Google Tag Manager blocked: irrelevant to content.
- Browser: Playwright (headless Chromium) for capture and the task walk.
- Images: `genimage.py` available. Not needed: the subject owns a large library of its own mascot imagery, downloaded from its site.
- Subagents: **none available in this harness** (no Agent/Task tool). Every role (scout, sketchers, judge, blind reader, task walker) is done by the lead in sequence and labelled as self-review. The blind read-back is the step most damaged by this.

## Material inventory
**Real, tier 2 (captured from the subject, 9 and 10 December 2026):**
- Home page text, 2,033 words (`before/before-text.txt`), and three images.
- Subject pages captured at 1440 and 390: pricing, about, blog, customers, MCP Gateway (`design-soul/captures/subject/`).
- Marks, downloaded as served: `permit-logo.svg` (Akita head with purple collar and check tag), `favicon.ico`.
- Customer logos shown on the home page under "Shipped by developers at the world's leading products": Cisco, Intel, Honeycomb, Palo Alto, Rhapsody, Stigg, Foxit, Salt, RiskSmart, WingWork, Granulate, OEC, bp, Nebula (SVGs as served).
- The site's own illustrations: the Akita mascot in generated-looking cinematic scenes (`img-*.png`). Owned by the subject, used on its site. Treated as the subject's illustration, not as evidence.
- Facts stated on the home page: SOC 2 Type II attested (Security, Availability, Confidentiality); cloud, hybrid or on-prem; every decision logged and forwardable to SIEM; built on OPA, Cedar and OPAL; 5.5k GitHub stars (nav badge); Nexus PDP P99 5.6 ms RBAC, 11.3 ms three-hop ReBAC, 658/s RBAC checks on one 2 CPU pod, measured October 2026; HIPAA / GDPR / CCPA; HIPAA BAA available; CNCF Silver Member; the example decision record (agent:invoice-assistant for user:dana@example.com …).
- Pricing page: Community plan "Free Forever"; Enterprise "Contact Us"; "No Blackout Features" policy.

**Absent:** customer quotes on the home page (they exist on /customers, not used on the home page today); any figure of customers or decisions served; docs content (unreachable); pricing figures beyond Free; a real product screenshot (the home page's policy-editor and architecture panels render as empty dark boxes in the capture; the product UI itself was not reachable).

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 400 KB transferred before fonts (current hero is a full-bleed video plus a 3840-wide image).
- Widths: 320, 390, 768, 1280, 1440, 1920.
- Life of the piece: a home page lives 12 to 24 months between redesigns, seen by most visitors once or twice (evaluation), and by returning developers on the way to docs or the dashboard.
