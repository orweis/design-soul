# Intake: Apache Casbin

- **Entry:** from a current site (live URL only, no source, no owner to interview). Headless run, default depth.
- **Medium / surface:** public web page, the home page of https://casbin.apache.org (Docusaurus site, captured 9 and 10 December 2026).
- **Authorised:** a bespoke concept (Hallmark `custom`). Deliver as an **unofficial concept**. Nothing is shipped to the live site.
- **Builder:** Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (custom route). Impeccable 4.13.1 also installed, not chosen: the surface is a public page. No `design.md` / `DESIGN.md` in the folder or the site.
- **Access:** can fetch and render pages on an allowlist (casbin.apache.org, cohort sites, Google Fonts). `editor.casbin.org` is blocked (the online editor could not be rendered live; the site's own preview image of it was downloaded instead). Can generate images (`genimage.py`). Playwright via `capture.js`. **No Agent/Task tool in this session**: every role (scout, three sketchers, judge, reader, walker) is done by the lead in sequence and labelled self-review.
- **Targets:** WCAG 2.2 AA. First-screen weight under 300 KB excluding fonts (the wordmark SVG and one product image). Widths 320, 390, 1280, 1440, 1920.
- **Life of the piece:** a home page for a long-lived open-source project, revised a few times a year; a returning developer sees it rarely (they live in the docs), a first-time evaluator sees it once.

## Material inventory

**Real (tier 2, captured from the site):**
- Name and lockup: "Apache Casbin", "Apache Casbin (Incubating)". Mark: the gopher-with-shield logo `/img/casbin.svg` (downloaded, `after/assets/casbin.svg`), favicon.
- Home copy (verbatim in `../before/before-text.txt`): "Open-source authorization for web apps" (rotating last word; "clouds" also seen), "A powerful and efficient open-source access control library that supports multiple authorization models", three features (Hybrid access control models / Flexible policy storage / Cross-languages & cross-platforms), the online editor section, Policy Persistence, Policy Enforcement at Scale, Role Manager, "Who's using Apache Casbin?" with 34 user logos (downloaded with their alt text, `after/assets/users/`), 18 language icons (`after/assets/langs/`), footer with repo star counts (Casbin 20.5k, jCasbin 2.7k, Node-Casbin 2.9k, PHP-Casbin 1.3k, PyCasbin 1.8k, Casbin.NET 1.3k, Casbin-CPP 258, Casbin-RS 1.2k), incubation disclaimer, ASF trademark text.
- News pill: "v3.11.0 Released" linking to the GitHub release.
- Badge: "OpenSSF Best Practices: Passing" linking to bestpractices.dev/projects/15229.
- A real product image: `/img/online_editor_homepage_preview.png` (the online editor running an RBAC model; requests `alice, data, read` → `true Reason: ["reader","data","read"]`, `alice, data, delete` → `false`).
- Docs (tier 2): the minimal ACL model and policy from How It Works; the list of supported models (ACL … Priority) from Supported Models; feature-by-language table from Overview; "What Casbin Does Not Do" (authentication, user/role list management).
- Brand colour from the site's CSS: `--ifm-color-primary: #443d80` (20 uses), accents `#7c3aed`, `#a855f7`, `#ec4899` on the hero gradient. Faces: Inter var (body), Fira Code VF (code).

**Absent:** any quote or testimonial; download counts; performance numbers on the home page (a Benchmarks docs page exists but was not captured); pricing (n/a, open source); team photos; any statement of why adopters chose it.

**Pictures:** the editor preview (real), the mark (real), user logos (real, as captured), language marks (real). No photography exists or is needed. Hallmark's photo library is unreachable and not used.
