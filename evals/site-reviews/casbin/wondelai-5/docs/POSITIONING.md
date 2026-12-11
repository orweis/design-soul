# Positioning

## Positioning Canvas (obviously-awesome)
| Component | Answer |
|---|---|
| Competitive alternatives | Hand-written `if user.role == ...` checks in handlers; a general policy engine (OPA/Rego, Cedar); relationship services (OpenFGA); a framework-specific lib (CASL for JS). Source: Casbin's own comparison pages. |
| Unique attributes | Access logic is a short model file (one matcher line); grants are rows of data in your own DB via adapters; runs in-process; same model and API in Go, Java, Node.js, PHP, Python, .NET, C++, Rust, Delphi, Lua, Dart, Elixir; many models (ACL, RBAC, ABAC, ReBAC...) by changing the model file; an online editor; ASF incubating. |
| Value themes | 1. Change who-can-do-what at runtime without a deploy (rows, Management API). 2. One mental model across your stack's languages. 3. Swap ACL → RBAC → ABAC by editing a file, not code. |
| Best-fit customers | Application developers adding roles/permissions inside their own app (admin panels, multi-tenant SaaS, internal tools), often polyglot teams. Not a fit: people looking for login/authentication or for infrastructure-wide policy (Kubernetes admission), where OPA fits better. |
| Market category | Subcategory: in-app authorization library (vs. general-purpose policy engines). |
| Relevant trends | Authorization for AI agents/MCP tools appears in their docs; used only as a supporting link, not the core. |
| Positioning statement | For application developers who need roles and permissions inside their own app, Apache Casbin is the open-source authorization library that keeps the rule in one line of a model file and the permissions as rows in your database, with the same API in a dozen languages. |
| Key proof points | README example; docs/casbin-vs-opa table; OpenSSF Best Practices passing; ASF incubation; adopters list on the site; GitHub stars shown on site footer. |
| Messaging | "Permissions are rows, not code." |

Score before: 4/10 (category "access control library that supports multiple models" = feature list; no alternative named). After: 7/10 (all components defined from public material; unvalidated with customers).

## Brand Script (StoryBrand)
- Character: an application developer who wants to add roles and permissions to their app without rewriting it every time the org chart changes.
- Problem — external: permission checks scattered through handlers. Internal: dread of touching them; unsure who can actually do what. Philosophical: changing who can edit an article should not need a deploy.
- Guide: empathy — "every app grows an admin screen"; authority — ASF incubating, OpenSSF passing, a dozen language implementations, adopters list.
- Plan: 1 Install for your language. 2 Write the rule once in model.conf. 3 Call `e.Enforce(sub, obj, act)`.
- Direct CTA: Get started. Transitional CTA: Try it in the online editor.
- Failure: every permission change becomes a code change, a review and a release.
- Success: an admin adds a row; the app enforces it on the next request.

## One-Liner
"Casbin helps application developers stop hard-coding permissions: write the access rule once, keep the grants as rows, and check them with one call."

## Key Messages
| Surface | Message | SUCCESs (S/U/C/C/E/S, 1-10) | Status |
|---|---|---|---|
| Hero H1 | Permissions are rows, not code. | 9/7/8/7/4/3 = 38 (strong) | built |
| Hero sub | Write the access rule once. Keep the grants as rows. Check them with one call. | 8/4/8/7/3/2 | built |
| Live ledger | Switch off `g, alice, data2_admin` → alice loses read on data2 | 8/8/10/9/5/6 — the demo is the story | built |
| Runtime section | Change who can do what without a deploy: `e.AddRoleForUser("bob", "editor")` | 8/6/9/8/5/4 | built |
| Old hero | "A powerful and efficient open-source access control library that supports multiple authorization models" | 3/1/2/4/1/1 = 12 (won't stick) | replaced |

Commander's Intent: if a visitor remembers one thing — **in Casbin, permissions are data you edit, not code you redeploy.**
Human-scale stat: none invented. The concrete specific is "one matcher line" (from their docs: "In Casbin the logic is one line in a model file and the grants are rows").
