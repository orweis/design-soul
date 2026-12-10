# Plan: Cerbos home page, round 2

Builder: Hallmark 2.0.0, custom route (bespoke page; intent card is the chosen direction; no theme dealt, no second sketch round). Built from scratch in `after2/` with the current home page as the content inventory (live URL, no source). Overrides of Hallmark budgets are recorded in the stamp and in `summary2.json`, per `builders.md` "When the subject and the builder disagree".

## Storyboard (owner's order kept; every section of the current home page returns)

| # | Question now | Answer | Evidence shown | Form | Volume | Leaves open |
|---|---|---|---|---|---|---|
| 0 | — | Announcement | "New: A CISO’s benchmark for authorization maturity" + Download the ebook | ink bar | quiet | |
| 1 | Whose is this? | Cerbos | Santa-hat mark as served, GitHub 4.7k, Solutions/Product/Resources/Pricing, Try Cerbos, Book a call | edge-aligned nav on paper | quiet | |
| 2 | What is it? | Authorize every identity / [gate] / Govern every action | Owner's headline + sentence; gate band with Cerbie in the generated gateway; identities User, AI agent, MCP client, API, Workload, Service account pass and get ticks/crosses (illustrative, from Cerbos's hero art) | headline as picture, cut by a full-bleed yellow band; authored motion | **loud** | who uses it |
| 3 | Who runs on it? | Customer logos | 8 logos as served | one row on paper | quiet | |
| 4 | Which team am I? | For security / engineering / IAM teams | The owner's 9 lines, 3 per audience | three open columns, rule-separated, each head the tab name | medium | why now |
| 5 | Why now? | Authorization was always the gap. AI is making it impossible to ignore. | 4 problems verbatim; the site's own illustration rebuilt as a passage: ai-agent → Database, Show salaries → ✕ View | **ink section**, the dark before the gate; one passage in Fira Code | loud-dark | what it covers |
| 6 | Does it cover my case? | Access control for every use case | Two use-case lists (AI systems / Enterprise software, 4 each); 15 terms (models, timing, deployment, identity types) | packed register on paper (from sketch C) + Get a demo | medium | who says so |
| 7 | Who says so? | Authorization loved by engineers and leadership | Rob Crowe quote (managers/engineers labels kept as two headings); 4 outcome figures: 100x faster launch, Enable AI adoption safely, Skip the 12 months build time, Audit-ready logs | hung quote at display size + four figures set large | medium | how it works |
| 8 | How does it work? | Why Cerbos? To control what happens after login | **Gate band 2**: Identities (Customer, Auditor, AI agent) → Cerbie → Actions (Account View ✓, Report Publish ✓, Transfer Approve ✕), inputs "Identity, compliance, risk context", "Access policies", out "Audit logs" — the owner's diagram | full-bleed yellow passage | **loud** | for my team |
| 9 | What does it do for my team? | See how Cerbos works for your team | Identity, Security, Product teams, Developers (4 owner lines) | four columns with arrows-as-links, on paper | quiet | proof for audit |
| 10 | Can I prove it to an auditor? | Runtime authorization for Zero Trust: Be compliance-ready with every access decision, human or AI | 9 compliance badges; 4 audit points; **the sally/expense1 log entry, verbatim, large** (from cerbos.dev audit-logs page) | log as a record, set at 17 px+ across 7 columns; points beside | medium-loud | does it fit my stack |
| 11 | Does it fit my stack? | Cerbos plugs into your existing stack | 4 groups, ~30 integration logos as served; Try Cerbos playground, Explore all integrations | logo wall in four ruled groups | quiet | what are the parts |
| 12 | What are the parts? | End-to-end authorization platform | Hub, Synapse, PDP (< 1 ms decision time, 4.7k), PEP SDK; owner text verbatim | 2×2 ruled grid, each with the owner's category tag | medium | is it recognised |
| 13 | Recognised? | Award-winning technology, built for security and scale | 4 awards as served; owner paragraph; 15 partner logos "Integrations with industry leading technologies" | awards in a row; logos row | quiet | customers |
| 14 | What do customers say? | Why teams choose Cerbos | 12 unique quotes (the marquee repeated them three times), portraits and roles as served; More success stories | masonry of quotes in three columns | medium | vs. a generic engine |
| 15 | Why not a generic engine? | Policy based access control at scale: Purpose built authorization, not a generic policy engine | Owner's 5-row comparison table; the Cerbos column is **the yellow** (the gate as a column) | table | medium | the end |
| 16 | Where do I start? | Authorization for enterprise software and AI | Owner lede and 4 points; Book a demo, See pricing; **Cerbie standing in the generated golden gateway at full size** | staged world on paper, the page ending at its gate | **loud** | |
| 17 | Where else? | Footer | owner's link map (5 columns), What is Cerbos? paragraphs, © 2026 Cerbos.dev, Terms of Service, Privacy Policy, Legal Documents, Trusted Test; a thin yellow band with Cerbie signing off | ink footer with one yellow sign-off band | quiet | |

Loud parts: 2, 5 (dark), 8, 16. Everything between is paper. The pace slows to read at 4, 6, 10, 14, 15.

## Copy (owner's words; changes listed)
All heads and lines as found on cerbos.dev home page on 9 Dec 2026 (`before/before-text.txt`), except:
- "🔐 New: … ➔ Download the ebook" → emoji and arrow dropped (Hallmark floor 11: emoji as icon; 10: arrow glued to link).
- "Authorization management platform" eyebrow above the headline → moved into the page `<title>` and the footer paragraph (Hallmark floor 9 forbids eyebrows; the words are not lost: the footer's "What is Cerbos?" says "authorization management platform").
- Security/Engineering/IAM tab labels → column heads "For security teams", "For engineering teams", "For IAM teams" (the owner's own panel heads).
- The problem illustration's labels (Database, Show salaries, ai-agent, View) are carried as text.
- Testimonials: each quote once (the marquee showed each three times).
- "Lead Software Developer at @BarrierSystems" kept as written.
- In the audit section: the sample entry from cerbos.dev/features-benefits-and-use-cases/audit-logs is shown verbatim with its own caption sentence: "This sample log entry indicates that user "sally" was allowed to view "expense1" based on the expense resource policy (default version)."
- No new copy written in Cerbos's voice. Alt text and the hero band's accessible description are lead-written and listed.

## Assets
| Asset | Source |
|---|---|
| cerbos-xmas.svg, cerbos.svg, cerbos-logo.svg, cerbie.svg (cerbos.svg with the viewBox cropped to the mascot; paths untouched), favicon, apple-touch-icon | cerbos.dev, as served |
| 18 customer logos, 15 partner logos, ~30 integration/SDK logos, 4 awards, 9 compliance badges, 9 portraits (resized to 192 px WebP) | cerbos.dev `/assets/…`, as served |
| gate-band.webp | **generated** (genimage.py): tone-on-tone gateway on brand yellow, colour-shifted so its ground equals #ffc11e. Illustrative. Fallback: none needed (band is yellow without it; Cerbie stands alone). |
| gate-stage.webp | **generated**: golden gateway and plinth in soft clay 3D, cream ground. Illustrative. Fallback: Cerbie on his yellow tile (`cerbos-logo.svg`) at the same size. |

## States and ordinary places
- Focus visible on every link and button (ink ring on paper, ink ring on yellow).
- Reduced motion: hero chips static and already sorted.
- Images blocked: the gate bands are yellow fields with Cerbie (SVG) and text chips; alt text on everything that carries meaning; logos have names as alt.
- Phone: nav collapses to a `<details>` menu with the four links and Try Cerbos.
- Ordinary places named in advance: the footer (yellow sign-off band with Cerbie) and the comparison table's Cerbos column (yellow).
- Not built: 404, share card (the site's own `homepage-open-graph.png` is referenced by URL in meta).

## Motion
One authored moment: hero band, chips travel left to right through the gateway in a loop (transform only, 28 s), the tick or cross is fixed per chip on the right half. `prefers-reduced-motion: reduce` → no animation, static sorted rows. No reveals.
