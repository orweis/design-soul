# Brief: Apache Casbin (casbin.apache.org home page)

Kind of page: story (a library's front door). The footer link index and legal text are a list, kept below the ending.

## Material (ten facts)
1. Access control is written as a CONF file on the PERM metamodel: Request, Policy, Effect, Matchers (How it works).
2. "Changing how authorization works in your project is a matter of editing a configuration file." (How it works) / "You can change or upgrade your authorization mechanism by modifying the configuration file." (old home page)
3. Two files: `model.conf` and `policy.csv`; one Enforcer loads both: `casbin.NewEnforcer("path/to/model.conf", "path/to/policy.csv")` (Get started).
4. Policy lines read `p, editor, article, edit` and roles `g, alice, editor` (RBAC doc).
5. ACL to RBAC is one matcher line: `r.sub == p.sub` becomes `g(r.sub, p.sub)`. Run with PyCasbin: `alice, article, read` false before, true after (reason `viewer, article, read`); `bob, article, edit` false both times.
6. The Enforcer line exists in Go, Java, Node.js, PHP, Python, .NET, C++, Delphi, Rust, Lua (Get started); feature table covers 12 languages (Overview).
7. Policies load through adapters: file built in; MySQL, Postgres, Oracle, MongoDB, Redis, Cassandra, AWS S3 named on the old page; filtered loading for multi-tenant scale; role manager can read LDAP, Okta, Auth0, Azure AD.
8. Supported models: ACL, RBAC, RBAC with domains, ReBAC, ABAC, RESTful (keyMatch), IP match, deny-override, priority, BLP, Biba, LBAC, OrBAC, UCON, each with an example file in the repo.
9. It does not do authentication and does not manage user or role lists (Overview, "What Casbin Does Not Do").
10. Apache Incubator project; v3.11.0 released; OpenSSF Best Practices "Passing"; 34 user marks on the home page, each linked to evidence.

Native object: the model file (`model.conf`) beside its `policy.csv`.
Its states: request pending (no answer) -> one matcher line edited, answer re-run -> answered (true, with reason).
The sentence only they say: "Changing how authorization works in your project is a matter of editing a configuration file."

## Keep (amplify or carry; first-screen controls ticked off when built)
- [x] Logo (gopher with green shield, casbin.svg) + "Apache Casbin" — carry, nav; amplify at ending beside action
- [x] Brand purple #443d80 hero ground — amplify (hero, peak, ending)
- [x] Purple-to-pink gradient word with wavy underline ("clouds", "web apps") — amplify: becomes the mark of the edited line
- [x] Inter + Fira Code (the site's faces) — carry
- [x] Nav: Docs, Download, Plugins, Authorization Models, GUI Policy Editor, Blog, ASF, Help — carry
- [x] English (language) selector, GitHub, Discord, Search, theme toggle — carry
- [x] News pill "v3.11.0 Released" — carry
- [x] Get Started, Try Online Editor — carry (Get Started primary)
- [x] OpenSSF Best Practices Passing badge — carry
- [x] Customer marks (34 real files, each linked to its evidence) — carry as one calm grid
- [x] Language logos ("Use Apache Casbin with ...") — carry beside the Enforcer lines
- [x] Online editor screenshot (real) — carry, larger
- [x] Incubator egg logo + disclaimer, trademarks, footer link index, repo star counts — carry below ending
- Retired: line-art feature illustrations (model/storage/language/scale/role pngs), replaced by the file itself drawn per section (same job: picture per feature, more specific)
- Retired: rotating headline word, replaced by the wavy-underlined edited line (same character, now carries meaning)

## True (fact — source)
- PERM, CONF, editing a config file — /docs/how-it-works, old home page
- ACL & RBAC model text, matcher lines for RBAC/domains/ReBAC/ABAC/keyMatch/ipMatch/deny/priority/BLP — github apache/casbin examples/*.conf
- Enforcer lines in 10 languages — /docs/get-started
- "Production-ready" for Casbin, jCasbin, node-Casbin, PHP-Casbin, PyCasbin, Casbin.NET, Casbin-CPP, Casbin-RS — /docs/overview
- Adapters named — old home page; /docs/adapters
- LDAP, Okta, Auth0, Azure AD — old home page (Role Manager)
- Does not authenticate / manage users — /docs/overview
- 34 user marks + evidence links — old home page
- v3.11.0, OpenSSF Passing — old home page
- Stars (read 11 Dec 2026, footer): Casbin 20.5k, jCasbin 2.7k, Node-Casbin 2.9k, PHP-Casbin 1.3k, PyCasbin 1.8k, Casbin.NET 1.3k, Casbin-CPP 258, Casbin-RS 1.2k
- Request results — run with PyCasbin (pip casbin) on the exact files shown

## Art (the brand's own pictures, and where each appears)
Opening: logo, purple ground, wavy underline (empty, waiting under the matcher)    Peak: wavy gradient underline on the changed line, full width    Ending: logo at size beside Get Started, underline settled

## Three lines
The one action (old first screen had ~17 controls plus a 16-mark logo belt = ~33 exits): **Get Started** (/docs/get-started). Online editor is the text-link secondary.
The alternative / villain: hand-written permission checks scattered through handlers (if role == "admin" ...); alternatives named by Casbin's own docs: OPA, OpenFGA, CASL, Cedar.
The problem — external: rules spread across code. internal (as copy): "Every new role means hunting through handlers for the checks you might break." philosophical: who may do what should be written down in one place you can read.

## Idea
Three candidates (truth -> what the page does):
- A (behaviour): Casbin changes by editing its file -> the page edits one model line, and the same requests answer differently.
- B (layout): PERM is four sections -> the page is four drawers, R, P, E, M, each section filed in one.
- C (material): one model, a dozen languages -> the page is one request answered by each language's enforcer.
Chosen: A. Its middle frame (languages) works: the file is pinned and only the Enforcer line changes per language. B's middle had to force languages into "R". B's margin letters are kept as A's shape.
Rules — shape: the model sheet, a paper with a margin column of section letters; sections hang from that margin line. behaviour: one line changes; the changed line carries the wavy underline and its answer is re-run beside it. limit: no icon cards, no sliding logo belt, no stats band; mono only for what Casbin reads. signal: brand gradient + wavy underline = the edited line; shield green = true (grey = false). voice: plain, second person: "Change one line. Not your handlers."

## Signature object
What it is: the model sheet: model.conf | policy.csv | request and its answer, with margin letters R P G E M.
Opening state (first screen): ACL matcher, policy with roles, request `alice, article, read` pending "?"; the underline waits, empty, under the matcher line.
Decisive state (peak): matcher line struck and rewritten to `g(r.sub, p.sub)`, full width; three requests shown before/after: false false false -> true true false. Toggle lets the visitor flip it.
Answered state (ending), and where the action sits: same sheet, same size: RBAC matcher underlined, `alice, article, read` = true (via viewer); the request column holds Get Started and `go get github.com/casbin/casbin/v3`.
Sameness check: text-left/dark-panel-right with a verdict: avoided; the sheet is light paper across the full width under the headline, and the event is the edited line, not the verdict. Page-as-file in mono: avoided; prose in Inter, mono only inside the sheet. Dark cut at turn: no; purple is the brand's own ground, used three times as the object's three states. Numbered steps, stats band, logo belt, closing CTA band: none.

## Plan
Six sentences:
1. Once, your app had one admin and one if-statement.
2. Every day another role arrives and the checks spread through handlers ("Every new role means hunting through handlers...").
3. Until you write who-may-do-what once, as a model and a policy.
4. Because of that the same file runs in your language, the policy lives in your database, and the model can be RBAC, ABAC, domains, RESTful...
5. Until finally you change one matcher line and the same request gets a different answer.
6. Ever since, the answer is in the file: alice can read; you get started.

Objections and published counters:
| Objection | Counter | Rung |
|---|---|---|
| Effort: why not keep my own checks? | one Enforce call replacing scattered checks; the real API | 5 |
| Fit: my language? | Enforcer line in 10 languages, production-ready list | 5/3 |
| Fit: my data store, my scale, my IdP? | adapters named, filtered loading, role manager sources | 3/6 |
| Fit: my model? | matcher lines from real example files; online editor screenshot | 5 |
| Trust: who uses it, is it alive? | 34 marks linked to evidence, Apache Incubator, OpenSSF Passing, v3.11.0, stars dated | 1/3 |
| Scope: does it do login? | no, stated plainly | 7 |

Beat table:
| # | Section | Sentence | Objection | Idea here | Figure | Ground/density | H | Hand-over |
|---|---|---|---|---|---|---|---|---|
| 1 | Hero | 1,3 | — | sheet, opening, request pending | the sheet | purple, medium | 1 | sheet crosses fold |
| 2 | The checks | 2 | effort | request pulled out of code into one line; margin "r" | the 3 ifs vs one call | light, open | 0.9 | margin line |
| 3 | Languages | 4 | fit: language | file pinned left; Enforcer line per language | 10 code rows | light, dense | 1.1 | margin line |
| 4 | Policy storage | 4 | fit: storage/scale | policy column becomes the store; margin "p" | policy rows + store list | lavender, open | 0.9 | shared margin |
| 5 | PEAK: one line | 5 | (convinces) | decisive: line rewritten, answers flip; rule break: full bleed gradient line | the edited line | purple, open | 1.2 | toggle |
| 6 | Models | 4 | fit: model | matcher line per model; editor screenshot | editor screenshot | light, dense | 1.4 | margin "m" |
| 7 | Users | 4 | trust | marks on the sheet's grid | marks grid | white, dense | 0.9 | |
| 8 | Not here | 4 | scope | commented-out lines | two # lines | lavender, compressed | 0.4 | |
| 9 | Ending | 6 | — | answered sheet + action | the sheet | purple, medium | 1 | |
| 10 | Index + legal | — | — | reference, moved below ending | link lists | dark footer (kept) | 0.8 | |
Turn: section 5 (medium: words to a thing you can work). Peak: section 5 (~55%).

First and last frames, as a pair:
- First: "Change who can do what by editing one file." / sheet: ACL matcher, `alice, article, read` -> ?
- Last: "One line changed. Alice can read." / same sheet: RBAC matcher underlined, -> true (via viewer), Get Started inside the request column.

Reference blocks — carried: languages (as Enforcer lines), customer marks (calm grid on the sheet), feature illustrations replaced by file fragments. compressed: adapters (one list). moved below ending: footer link index, star counts, incubator text.

## Pre-build check (eight lines)
1. Casbin's authorization changes by editing a file, so the page edits one line of a model and lets the same request answer differently.
2. The model sheet: request pending -> matcher rewritten, answers flip -> answered true, with Get Started.
3. Get Started; in the last screen it sits inside the request column of the sheet, under the answer.
4. "Every new role means hunting through handlers for the checks you might break."
5. Checks (effort: one Enforce call); languages (fit: file pinned, Enforcer line varies); storage (fit: policy column becomes stores); models (fit: matcher line varies + real editor); users (trust: marks on the sheet); not here (scope: commented lines).
6. Hero sheet with "?" and the last sheet with "true" and the button, same size and place.
7. Opening: logo + purple + empty underline; peak: gradient wavy underline at full width; ending: logo at size beside the action.
8. A rival (OPA, OpenFGA) would show a policy language and a verdict; this page's event is a one-line edit of a PERM model with the same policy file, which only Casbin's model/policy split allows.

## Status
## Revision (after the critic: "composed", stacked middle)
- Plan change: the online-editor screenshot is cut from the models section and becomes one link line ("Load any of these in the online editor"). The trust section is compressed: four facts unboxed in one row, twelve legible marks in one ruled row, "See all users" link. The languages section loses the "unchanged" file cards and the table spans the column.
- First and last frames: the hero request column now shows the open result as a "?" at the size of the ending's `true`; the explaining note and the dashed circle are gone. The ending headline is "One line changed." so the card's `true` says the answer.
- Phone: policy.csv now shows in the hero sheet between the model and the request.

Status: final
