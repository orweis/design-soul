# Plan: Apache Casbin home (concept A, "The model file")

## Storyboard
| # | Question now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Hero | What is this? | An authorization library whose access-control model is a CONF file | The complete ACL model from How It Works, four sections, set large | Head + sentence + two actions left; the file as one large mass right (stacks below at 390) | Loud | Does the file actually decide anything? |
| 2 Editor | Does it work, and how do roles fit? | Add `[role_definition]` and it is RBAC; here it answers four requests | Real editor preview image (site asset), cropped to model, policy, request, result | One wide captured picture with a short head and one action | Loud, slower | What other models are there? |
| 3 Models | Is my model covered? | The same metamodel (PERM) writes 20 named models | Supported Models list (docs), the "Hybrid access control models" copy (home) | An index: names in columns, each linked to the docs list | Medium, quiet type | Will it run in my language? |
| 4 Languages | Will it run in my stack? | Same API and behavior across implementations | The 8 repos with star counts (home footer), 18 language marks (home) | An aligned table (name, language, stars) + a row of marks | Medium | Where do the policies live? |
| 5 Storage | Where do policies live, at scale? | Memory, files, databases via adapters; filtered loading; external role sources | Home copy: MySQL, Postgres, Oracle, MongoDB, Redis, Cassandra, AWS S3; LDAP, Okta, Auth0, Azure AD | Names set large as type, two short notes beside | Loud type, few words | Who else runs it? |
| 6 Adopters | Who runs it? | Hundreds of projects, Fortune 500 to startups | 34 logos as captured, link to /users | Logo grid on its own light surface | Quiet | End |
| 7 Footer | Where next? | Docs, Community, More, star counts, ASF text | Footer as captured | Three link groups, then the legal text verbatim | Quiet | — |

Ending: the logos then the footer, as on the current site; the footer's last line before the ASF text repeats nothing. The return to the idea is the 404 line, not the footer.

## Copy (headings read alone tell the story)
1. **Access control models in a CONF file** (7 words). Sentence: "Change or upgrade your authorization mechanism by modifying the configuration file." (11). Actions: "Get Started" → /docs/get-started/ ; "Try Online Editor" → https://editor.casbin.org/. Under actions: "v3.11.0 Released" → GitHub release; "OpenSSF Best Practices: Passing" → bestpractices.dev/projects/15229.
2. **For RBAC, add a role section** — "Write and test your Apache Casbin model and policy in real-time with the interactive online editor." Action "Open Full Editor".
3. **Hybrid access control models** — "Apache Casbin uses CONF files to define access control models based on the PERM metamodel (Policy, Effect, Request, Matchers)." Index of 20 models. Link "Supported models".
4. **All implementations share the same API and behavior** — table.
5. **Policies in memory, files, or databases** — "We support dozens of storage backends." List. Note 1: "Some adapters support filtered policy loading, for large-scale, multi-tenant applications." Note 2: "Role data can come from Apache Casbin policy rules or from LDAP, Okta, Auth0, Azure AD, etc."
6. **Who's using Apache Casbin?** — "Hundreds of projects use Apache Casbin, from Fortune 500 companies to new startups." Link "check out these apps".
Welcome = hero sentence. Wait = n/a (static). Recovery (404): "No page at this path. The docs index lists every page."

## Images
| Image | Source | Use |
| --- | --- | --- |
| casbin.svg | site `/img/casbin.svg` | nav, footer mark |
| favicon.png | site | favicon |
| editor-model-policy-result.png | crop of site `/img/online_editor_homepage_preview.png` | section 2 |
| users/*.png/svg | site `/img/users/` | section 6, alt as on site |
| langs/*.svg | site `/img/langs/` | section 4, alt as on site |
| incubator_feather_egg_logo_sm.png | site | footer |
No generated images: nothing on this page wants an illustrative picture; every picture is evidence and is real.

## States and ordinary places
Focus (instant ring) and hover on every link/button; dark preference via tokens; 404 page `after/404.html` carries the device; favicon = the mark; title and description kept from the site. Motion: none authored.
Ordinary place named in advance for the read-back: **the 404 page**.
