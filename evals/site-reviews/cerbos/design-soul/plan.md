# Plan: Cerbos home, "The gate"

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | (chrome) | Announcement, mark, nav, actions | Ebook link; Cerbie wordmark; GitHub 4.7k | One line bar; edge-aligned nav, two actions; menu disclosure under 60rem | quiet | — |
| 1 | What is this, and is it for me? | Owner headline; one sentence; Book a demo / Try Cerbos | A real decision in the yellow gate: sally, view, expense1, EFFECT_ALLOW, `resource.expense.vdefault`; Cerbie on the seam | Split: paper side (words) and yellow gate (one large mass) | loud | Where does this sit in my stack? |
| 2 | Who uses it? | Real customer marks | 8 logos as served | One row, split 4 + 4 on phone | quiet | — |
| 3 | Where does this sit next to my IdP? | After login | Owner sentence: "Your IdP authenticates. Your IGA provisions roles. Cerbos controls what identities are allowed to do, at the moment decisions are enforced." | A three-stop sequence (a route, read left to right) with Cerbos as the last stop in yellow | medium | What does a rule look like? |
| 4 | Can my security team read the rules? | Policies anyone can read | The `document` policy from cerbos.dev, live: pick a role and an action, the answer flips and names the rule | Control beside the YAML (the authored motion moment) | loud | Where does the answer go? |
| 5 | Can we prove it later? | Every decision recorded | The sally log entry (trimmed to its real fields) beside four owner lines (capture, trace lineage, monitor, simplify audits) and the compliance list | Document: log on the left, glossary on the right | medium, slow to read | What runs where? |
| 6 | What do I actually deploy? | Four parts | Hub (PAP), Synapse, PDP (open source, < 1 ms decision time), PEP SDK, each with the owner's one-line job | A plan read as a route: four stops on one line, the PDP marked open source | medium | Who trusts it? |
| 7 | Do teams like mine trust it? | In their words | Two named quotes: Rob Crowe (Utility Warehouse), Karen Kim (Human Managed) | Two quotes, unequal widths, no avatars | quiet | — |
| 8 | Why "Cerbos"? / what now | The dog at the gate | About-page lines: "Cerberus decided whether you could pass. That is authorization, and it is the job we do."; Cerbie large; Book a demo, See pricing | A close that returns to the gate: yellow field again, Cerbie large | loud | — |
| 9 | (footer) | Link map as on site, What is Cerbos paragraph, legal | Real links | Mast with wordmark, four link columns, legal row | quiet | — |

Nine rows including footer: inside six to nine sections.

## Copy (every heading in order)
1. Authorize every identity. Govern every action. (owner, kept)
3. What happens after login (tightened from "Why Cerbos? To control what happens after login")
4. Policies anyone can read (owner, about page)
5. Every decision, every action recorded (owner, audit-logs page)
6. One platform, four parts (lead; tightened from "End-to-end authorization platform" + "Four components work together" on how-it-works). Listed as changed.
7. Authorization loved by engineers and leadership → **dropped**; quotes stand without a head? Hallmark wants section heads that say what you get: "In their words" is generic. Use owner's "Why teams choose Cerbos" (4 words).
8. The dog at the gate (owner, about page)

Read alone: Authorize every identity, govern every action → what happens after login → policies anyone can read → every decision recorded → one platform, four parts → why teams choose Cerbos → the dog at the gate. Tells the story.

States: playground answer (ALLOW / DENY), with `aria-live`; no-script: the policy and a static ALLOW line show. Nav menu closed/open. Focus ring yellow-on-ink and ink-on-yellow inside the gate. No form, no 404 in scope (static concept).

Welcome / wait / recovery: welcome = headline; wait = none (no network calls); recovery = the DENY state says "No rule in this policy allows role X to Y" (hypothesis 2).

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `assets/cerbos.svg` | cerbos.dev/assets/cerbos.svg (as served) | nav, footer |
| `assets/cerbos-logo.svg` | cerbos.dev (as served) | hero seam, close (large) |
| `assets/logos/*.svg` (8) | cerbos.dev/assets/customer-logos-new/ (as served) | logo row |
| `assets/favicon.ico`, `apple-touch-icon.png` | cerbos.dev | head |
| Policy YAML, log JSON | cerbos.dev feature pages (.md twins) | sections 1, 4, 5 |
No generated images. No library photographs.

## Motion
One moment: the answer block in section 4 changes when the visitor changes role or action (opacity and transform, 220ms; none under reduced motion).

## Dropped from the current home page (content inventory, for the owner)
Tabbed Security/Engineering/IAM cards; "Authorization was always the gap" problem list; use-case lists; capability chip cloud; "100x faster launch", "Skip the 12 months build time", "Audit-ready logs" stat cards; see-how-it-works-for-your-team cards; integration logo grid; awards row and AuthZEN paragraph; generic-engines comparison table; most testimonials; closing band. Each stays on the live site's deeper pages. Dropped to hold Hallmark's 450-word page budget; none is contradicted.
