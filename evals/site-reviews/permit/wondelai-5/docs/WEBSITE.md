# Website

Evidence note: everything here comes from public, qualitative sources (the page, pricing, customers and about pages, docs quickstart, Node SDK docs, Hacker News comments 2023-2025, permitio/opal GitHub issues). There is no analytics and no visitor research. Treat every finding as a hypothesis.

## Sitemap
Home only in scope. Nav reduced to: Product, Docs, Pricing, Customers, Trust Center + "Book a demo" (text) + "Start building free" (button).

## Page Briefs
### / (home)
- Purpose & primary conversion action: Start building free (Community workspace at app.permit.io).
- Message (from POSITIONING.md): One check. Every caller. Permit runs the policy engine in your network and answers permit.check() for every user, service and AI agent.
- CTA (direct + transitional): Start building free / Read the quickstart. Book a demo once in nav and once in the closing band for enterprise buyers.
- Copy blocks: Hero (signature check line) -> proof strip (logos + SOC 2) -> problem (roles table to agents) -> plan (3 steps) -> agents (four enforcement points) -> proof (Nexus numbers + two customer quotes) -> objections answered (O/CO grid) -> close (stakes + CTA + artwork) -> footer.

## Conversion Elements
| Objection (Big 5) | Voice of customer (public) | Counter | Placement | Status |
|---|---|---|---|---|
| Fit | "Yet another authz provider. I can't keep up" (HN 2023) | Category + one-line difference in the hero; the check line shows the product | Hero | done |
| Fit | "OPA, Cedar ... assume you have a whole team of devops engineers dedicated to replicating slices of your database state" (HN 2023) | "OPAL keeps policy and data in sync" in plan step 2 | Plan | done |
| Trust | Latency / availability of a remote authz call | PDP runs next to your service; Nexus P99 5.6 ms RBAC, 11.3 ms 3-hop ReBAC (Permit's own published benchmark, Oct 2026) | Proof section, right after the plan | done |
| Trust | Lock-in | Built on OPA, Cedar and OPAL (open source) | O/CO grid + hero sub | done |
| Trust | Security review | SOC 2 Type II attested; HIPAA BAA available; Trust Center link | Proof strip under hero + O/CO grid | done |
| Price | "Is it worth it?" | Community plan free forever (1,000 MAU, 20 tenants); "No Blackout Features" policy: all features on all tiers | Under the hero CTA + O/CO grid | done |
| Effort | "How hard is this?" | Three-step plan with the real install line and the real check call; Buzzer quote "up and running end-to-end in just a few days" | Plan + proof | done |
| Timing | Why now | Agents now call the same APIs; the same check covers them | Agents section | done |
| Effort (CO only) | Non-devs can't edit policy | Policy editor writes policy to Git | O/CO grid | done |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Hero headline is a trend slogan; what the product is sits in small grey text on a busy photo | 4 | Headline names the job; the category is the eyebrow; the code line shows it | done |
| Three CTAs in 11 places; nav and hero primaries disagree (orange demo vs purple build) | 4 | One Direct CTA style everywhere; demo demoted to text link | done |
| 15 sections, three products each pitched as the main event | 3 | 8 sections; Software Factory and Nexus become supporting proof under one story | done |
| Hero text over full-bleed photo fails contrast in places (right column) | 3 | Type on a flat surface; artwork moved to closing band | done |
| Problem stated, internal problem never named | 2 | Named in problem section | done |
| Proof (testimonials) lives on /customers only | 3 | Two real quotes placed after the benchmarks | done |
| Empty video/image placeholders render as dark boxes in capture (policy editor, video) | 2 | Removed; replaced with real code and a drawn decision trace | done |
| Hero media heavy (photo/video) | 2 | Text LCP | done |
| Self-review (top-design + Jobs): signature check was below the phone fold behind a long lede; cycling slot read all three subjects to screen readers | 3 | Tighter mobile type so the check line shows in the first 844px; inactive subjects aria-hidden, reason line is the live region | done |
| Self-review: mobile horizontal overflow (484px) from no-wrap code snippets | 3 | minmax(0,1fr) columns + ellipsis | done |
