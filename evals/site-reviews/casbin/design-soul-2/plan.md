# Plan: Apache Casbin home page, round 2

Builder: Hallmark 2.0.0, custom route (`direction.md`), entered with the commission's agreement to a bespoke concept. Design Soul's stage 4 is Hallmark's "go wide, then choose"; no theme is dealt. Live URL, no source: built from scratch in `after2/` with the captured page as the inventory. Unofficial concept.

## Storyboard

| # | Question now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I, can I search, read it in my language, switch to dark? | The site's own chrome | Nav items and targets, search (→ `/search/?q=`), 17 locales + Help Us Translate, theme toggle, GitHub, Discord | Bar over the night, transparent | quiet | — |
| 1 | What is this? | Apache Casbin, open-source authorization for *applications / clouds / web apps / AI gateway / MCP*; its model is this file | The ACL model from How It Works and the RBAC model from Model Syntax, verbatim; pill, actions, badge | The model built as storeys across the full frame in the violet night; ACL / RBAC switch | loud | "Who reads this file?" |
| 2 | Will it work in my language? | Use Apache Casbin with ___: every implementation opens the same file in one line | 9 `NewEnforcer` lines from Get Started; 17 marks with their repo links; "All implementations share the same API and behavior." (home) | A row of 17 marks as a switch; one large line of code that changes, `model.conf` underlined | medium | "What else does it do?" |
| 3 | What are the parts? | Hybrid access control models · Flexible policy storage · Cross-languages & cross-platforms | Owner's three texts verbatim | Three text columns on paper, each headed by a small storey | quiet | "Can I try it?" |
| 4 | Can I try it? | Try the Apache Casbin Online Editor | The real editor capture (`/img/online_editor_homepage_preview.png`) set wide; "Open Full Editor" | One large picture in the night, edge to edge of the container | loud | "How does it run in production?" |
| 5 | How does it run at scale? | Policy Persistence · Policy Enforcement at Scale · Role Manager | Owner's three paragraphs verbatim, links to adapters and role-managers | A document column, three numbered rows with hairlines | quiet, slows to read | "Who uses it?" |
| 6 | Who uses it? | Who's using Apache Casbin? | 34 logos as captured, each with its link; `/users/` | Logo wall on white tiles, dense | medium | the end |
| 7 | Ending | Back to the idea: the mark at native size beside the footer | Mark, star counts, link groups, incubator logo, ASF text verbatim | Footer in the night, the gopher at 120 px | quiet | — |

Adjacent forms differ: storeys / switch with one line / three columns / one picture / document rows / wall / footer.

## Copy (every line traced)

| Place | Text | Source |
| --- | --- | --- |
| Title | Open-Source Access Control and Authorization Library for ACL, RBAC and ABAC \| Apache Casbin (Incubating) | live title |
| Pill | News: v3.11.0 Released | live pill ("NEWS v3.11.0 Released →"): caps and glued arrow removed (Hallmark floor 9, 10) |
| H1 | Apache Casbin | live |
| Line | Open-source authorization for {applications, clouds, web apps, AI gateway, MCP} | live, words from the site's JS |
| Sentence | A powerful and efficient open-source access control library that supports multiple authorization models | live, verbatim (14 words: over Hallmark's 12; owner's words, rule 9) |
| Actions | Get Started · Try Online Editor | live |
| Badge | OpenSSF Best Practices: Passing | live |
| Switch label | Model: ACL / RBAC | lead; model names from Supported Models |
| Storey caption | The minimal ACL model, from How It Works / The RBAC model, from Model Syntax | lead, a source note |
| S2 head | Use Apache Casbin with {language} | live |
| S2 line | All implementations share the same API and behavior. | live (feature 3), moved |
| S2 code | the language's `NewEnforcer(...)` line | Get Started, verbatim |
| S2 note for the 8 marks without a published line | "Open the {name} repository" | lead, link label |
| S3 | three heads and texts | live, verbatim |
| S4 | Try the Apache Casbin Online Editor / Write and test your Apache Casbin model and policy in real-time with the interactive online editor. Try different access control models and see results instantly. / Open Full Editor | live, verbatim |
| S5 | three heads and paragraphs | live, verbatim |
| S6 | Who's using Apache Casbin? / Hundreds of projects use Apache Casbin, from Fortune 500 companies to new startups. If you want to see what can be built with Apache Casbin, check out these apps! | live, verbatim |
| Footer | all | live, verbatim |
| 404 | "This page does not exist." / "Alice is sad" (Delphi example on Get Started) / link to Docs | lead + docs |

## Assets
| Asset | Source |
| --- | --- |
| `assets/casbin.svg`, `favicon.png`, `incubator_feather_egg_logo_sm.png` | captured from casbin.apache.org |
| `assets/users/*` (34), `assets/langs/*` (17) | captured, with live alt text and links |
| `assets/online_editor_homepage_preview.png` | captured product image |
| `assets/gen/plexus-wide.jpg`, `plexus-tall.jpg` | **generated** (genimage.py), extending `/img/background.png`; illustrative; owner approval needed |
| `assets/orig/background.png` | captured original hero picture; the fallback in the same slot (`?orig` in the URL swaps it in) |
| `assets/orig/*.png` (clip art) | captured, not used (retired) |

## States and ordinary places
Switch: ACL (default), RBAC; focus and hover; works by keyboard (radio inputs). Language switch: 17 buttons/links, selected state, focus; no-JS shows Go. Rotating word: still under reduced motion and with scripting off ("applications"). Theme: light / dark / system via toggle, stored. Language menu: `<details>`, keyboard. Search: a GET form to the live search page. 404 page. Favicon. Selection colour violet. Missing plexus image: the night colour carries.

## Motion
One authored moment: the role storey rises in on RBAC (transform + opacity, 320 ms). The typing word kept from the live site. Nothing else moves.
