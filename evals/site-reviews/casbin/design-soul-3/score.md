# Score: Apache Casbin (casbin.org, redirects to casbin.apache.org)

Kind of page: narrative
Copy: may be rewritten (unofficial concept); the project's own sentences are used where they exist, the ASF incubation disclaimer is carried verbatim.

## 1. Look

`look.js` on https://casbin.org, outputs in `design-soul-3/before-*`. The current page: a deep purple first screen, centred stack (headline "Apache Casbin", rotating "Open-source authorization for clouds / web apps / AI gateway", two buttons, OpenSSF badge, grey logo belt). Then "Use Apache Casbin with <rotating language>" over a row of language logos, three icon cards (hybrid models, storage, cross-language), a screenshot of the online editor, three alternating illustration + paragraph blocks (persistence, scale, role manager), a logo wall, a dark footer with GitHub star counts and the ASF incubator disclaimer. Readings: centred text 0.85, largest quiet rectangle 0.08 (centred-stack range), density range 0.09 (one texture throughout), every section near the same height. The category's uniform, almost to the letter.

### Material (ten facts, no adjectives)

1. An access control model is a CONF file with four sections: `[request_definition]`, `[policy_definition]`, `[policy_effect]`, `[matchers]` (the PERM metamodel: Policy, Effect, Request, Matchers).
2. Policies are lines of CSV: `p, alice, data1, read`. Role links are `g` lines: `g, alice, data2_admin`.
3. The code makes one call and gets a boolean: `e.Enforce("alice", "data1", "read")`.
4. ACL becomes RBAC by adding `[role_definition] g = _, _` and changing `r.sub == p.sub` to `g(r.sub, p.sub)` in the matcher. The call does not change.
5. Deny-override is one changed effect line: `e = some(where (p.eft == allow)) && !some(where (p.eft == deny))`.
6. The same model and policy run in Go, Java, Node.js, PHP, Python, .NET, C++, Rust and more, with the same API.
7. Policies are stored through adapters (memory, file, MySQL, Postgres, Oracle, MongoDB, Redis, Cassandra, AWS S3...); adapter code is kept out of the core "to keep the library lightweight".
8. Filtered policy loading loads a subset of policy for large, multi-tenant use.
9. A role manager can read roles from policy or from LDAP, Okta, Auth0, Azure AD.
10. It does not do authentication and does not manage the user list: "Users usually have their passwords, and Apache Casbin is not designed as a password container."

Native object: the `model.conf` file (with its `policy.csv`).
Its states: ACL, RBAC, RBAC with domains, ABAC, RESTful, deny-override, priority; and per request, `true` or `false`.
The sentence only they say: "switching or upgrading the authorization mechanism for a project is just as simple as modifying a configuration." (README, "How it works?")

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The owl logo (`/img/casbin.svg`), top left | carry: same place, the real file; also closes the page beside the install line |
| The deep purple hero ground | retire from the first screen, replaced by: the full-screen purple-ink ground of the peak (one whole screen, larger than the old band's share of the page), and purple as the one signal colour on every edited line |
| "Open-source authorization for web apps / clouds / AI gateway" (rotating line) | carry as a static line under the headline, the three words as the site shows them |
| "NEWS v3.11.0 Released" pill | carry as a quiet text link in the first screen |
| "Try Online Editor" button and the editor screenshot section | amplify: the editor becomes the primary action at the start and the end; the page itself behaves like an editor (lines added and struck) instead of showing a picture of one |
| "Get Started" | carry, second action |
| OpenSSF Best Practices: Passing | carry, first screen, small |
| Language list (rotating "Use Apache Casbin with ...") and the footer star counts per repo | amplify: one table row per language with the real enforce call, repo name and stars dated |
| Feature trio + persistence / scale / role manager blocks | merged into one "same file, everywhere" beat; each keeps its fact |
| "Who's using Apache Casbin?" logo wall | carry as names set in type (no logo belt); the site's own sentence "Hundreds of projects use Apache Casbin, from Fortune 500 companies to new startups." |
| Footer columns (Docs, Community, More), Privacy / Terms | carry |
| ASF incubation disclaimer and trademark notice | carry verbatim |
| Inter as the type face | carry |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Model CONFs (basic, rbac, rbac_with_domains, abac, keymatch, rbac_with_deny, basic_with_root, priority, resource roles, without users/resources) | github.com/apache/casbin/examples | 2026-12-10 |
| Policies `basic_policy.csv`, `rbac_policy.csv`, `rbac_with_deny_policy.csv` (alice/bob/data2_admin lines) | same | 2026-12-10 |
| alice, data2, write: ACL false; RBAC true; RBAC with deny false | worked by hand from the example files above (ACL: only bob writes data2; RBAC: alice is data2_admin; deny line for alice) | 2026-12-10 |
| PERM metamodel (Policy, Effect, Request, Matchers); "just as simple as modifying a configuration" | README "How it works?" | 2026-12-10 |
| Enforce calls: Go `e.Enforce(sub, obj, act)`, Java `enforcer.enforce`, Node `await enforcer.enforce`, PHP `$e->enforce`, Python `e.enforce`, .NET `e.Enforce`, C++ `e.Enforce({ sub, obj, act })`, Rust `e.enforce((sub, obj, act))?` | each repo's README | 2026-12-10 |
| Stars: Casbin 20.5k, jCasbin 2.7k, Node-Casbin 2.9k, PHP-Casbin 1.3k, PyCasbin 1.8k, Casbin.NET 1.3k, Casbin-CPP 258, Casbin-RS 1.2k | casbin.apache.org footer | 2026-12-10 |
| Adapters list (MySQL, Postgres, Oracle, MongoDB, Redis, Cassandra, AWS S3), "To keep the library lightweight, adapter code is separated" | home page text | 2026-12-10 |
| Filtered policy loading for multi-tenant apps; role manager from LDAP, Okta, Auth0, Azure AD | home page text | 2026-12-10 |
| "Hundreds of projects use Apache Casbin, from Fortune 500 companies to new startups." and adopter names (Alibaba, AWS, Bose, Bytebase, Cisco, Coinbase, Docker, Elastic, ETH Zürich, F5, Honeywell, HPE, IBM, Intel, Microsoft, NVIDIA, Orange, Apache Pulsar, Red Hat, Schneider Electric, Siemens, T-Mobile, Tencent, Verizon, VMware, Zilliz) | home page "Who's using" (image file names under /img/users/) | 2026-12-10 |
| v3.11.0 released; OpenSSF Best Practices: Passing | home page | 2026-12-10 |
| `go get github.com/casbin/casbin/v3` | README Installation | 2026-12-10 |
| Not authentication, not a user list; "not designed as a password container" | README Features | 2026-12-10 |
| ASF incubation and trademark text | home page footer | 2026-12-10 |

## 2. The idea

The one fact true here and of no rival: the access control model itself is data. OPA has a policy language, SpiceDB and OpenFGA a fixed relationship model, Cerbos policy files under one model; only Casbin lets you change *which model* you run (ACL to RBAC to ABAC to deny-override) by editing a four-section file while the call in your code stays the same.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The model is a CONF file → the page is laid out as one CONF, sections as `[headers]`, facts as `key = value` | layout | "The site reads like a config file." | Yes: any config-driven tool, and it is the terminal look | 6 (table, button, number, break, footer, phone; weak on quotation, picture, empty state, last screen) |
| B. You change the mechanism by editing the file → the page edits one model.conf down the scroll; the same request is answered differently after each edit | material + behaviour | "Scroll down and you watch one small file get edited, ACL into RBAC into deny, and the same question about Alice gets a different answer each time, while her code never changes." | No: no rival switches model by editing a file | 9 (table = ledger of edits; button = "open this file"; quotation = a line of the README set as a comment; number = stars as a dated row; empty state = the blank four-header file at the end; picture = the file itself, no illustration; break = the next edit; footer = `# end of file`; phone = the file wraps line by line; last screen = your file) |
| C. Every request gets a verdict → each section is a request `(sub, obj, act)` and closes with allow or deny | behaviour | "Every section ends in a yes or no." | Partly: any authz product shows allow/deny (and it is the split allow/deny panel everyone uses) | 7 |

Two-frame sketches made for: B (`sketches/b-edit.html/.png`) and A (`sketches/a-file.html/.png`).
Chosen, and what it did with the middle frame: **B**. Its middle frame took the dullest content on the page, the language list, and made it the same enforce call in each language: the list became evidence for the idea. A's middle frame turned the adapters list into `mysql = adapter` lines, which says nothing and is the borrowed terminal look on a dark ground. C was folded into B as the motif (the request and its answer).

**Idea: the model is a file you edit → the page edits one model.conf, and the same question about Alice gets a new answer after each edit while the code never changes.**

## 3. The rules

- Shape: the numbered file line. Everything sits on a line-number gutter (a hairline down the left of the page) and the file's own indentation; no boxes, no cards.
- Behaviour: edit. Lines are added (a `+` in the gutter, the signal colour) or struck through (the old matcher). Nothing else moves.
- Limit: Inter and JetBrains Mono only (mono only for what a machine reads: file lines, calls, commands, repo names). One light ground and one dark screen. No icons, no illustrations, no logo belt, no gradient, no cards, no glow, no rotating words, no centred stacks.
- Signal (colour and its one meaning): Casbin purple = "this line was just edited". The refuse red appears once, at the peak, for the only `false` set large.
- Voice: plain, second person, in edits and results, with the code as the subject. "Add one line. Alice is an admin now."
- The one place the rules break: the peak. The ground goes purple-ink edge to edge, the verdict `false` is set at poster scale (the only text larger than the headline) in the only red, and it crosses the gutter line.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The ACL model.conf and policy.csv, 15 numbered lines, with the request `alice, data2, write → false` at its foot, the arrow pointing into the empty right side |
| Section headings | Each is the edit made in that section, in the voice ("Add one line.", "Change the effect.") |
| Break between sections | The gutter hairline runs unbroken through every light section (and in a darker tone through the dark one): the next section is the same file, further edited |
| List or table row | A row is a model name and the line that differs (ledger), or a language and its enforce call |
| Buttons and links | Look like the file's actions: "Open this file in the editor", hover underlines, focus outline in signal |
| Numbers and data | Stars as a dated column in the language rows; line numbers in the gutter |
| Pictures | None. The file is the picture; the owl logo is the only image |
| Quotations and proof | The README's own sentence set as a `#` comment line; adopters as a run of names, like a CSV row |
| Footer | `# end of model.conf`, then links; the disclaimers in full |
| Phone layout | Gutter narrows to 2 characters; long lines wrap under their number with a hanging indent; the ledger stacks model over line |
| Last screen | The same four section headers, empty, waiting: "Write yours." with the editor and `go get` |

## 4. The score

### The story

1. Once you wrote who-can-do-what into your code, as if-statements next to the thing being protected.
2. Every day a new rule (a role, a tenant, a deny) means changing that code in every service, in every language.
3. Until Casbin moved the model out of the code into a four-section file, and left the code one call: `Enforce(sub, obj, act)`.
4. Because of that, ACL becomes RBAC by adding one line; domains, attributes, RESTful paths and priority are each another edit to the same file; and the same file is read by Go, Java, Node, Python and the rest, with the policy kept wherever you keep data.
5. Until finally a single changed effect line makes a deny win over a role, and Alice is refused without a line of her code changing.
6. Ever since, the file is yours to write: four empty headers and one call.

Source sections cut or merged, and why:
- Logo belt under the hero: cut (the category's uniform); the names reappear in the proof beat in type.
- "Use Apache Casbin with <language>" + language logos + "Cross-languages" card + footer star counts: merged into beat 7 (sentence 4).
- "Hybrid access control models" card: became beats 1 to 4 (the whole argument).
- "Flexible policy storage" card + Policy Persistence + Policy Enforcement at Scale + Role Manager: merged into the second half of beat 7, one line each (sentence 4).
- Online editor screenshot section: cut as a picture; amplified as the primary action in beats 1 and 9.
- Rotating word animation: cut; the words kept, static.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1, 3 | promise | The file introduced: ACL model + policy, request answered `false` | the 15-line file | right 5 columns, full height, entered only by the `→ false` arrow | light | open | medium | 1 | gutter line continues |
| 2 | 3 | orient | The file taken apart: four headers named P, E, R, M with one line each | the four `[headers]` at large mono | left, under the heading | light | dense | close | 0.6 | gutter line continues; the next section reprints the same headers, edited |
| 3 | 4 | show | First edit: + `[role_definition] g = _, _`, matcher struck and rewritten, + `g, alice, data2_admin`; answer `true` | the diff of the file | right third, beside the diff | light | open | medium | 1.25 | the answer `true` sits on the boundary, the ledger follows on the same gutter |
| 4 | 4 | compare | Under strain: eleven models, each one line different from the last | the ledger (model name + changed line) | a wide left margin above the ledger | light (tint not used) | dense | close | 1.5 | ledger ends; a long gap |
| 5 | 4 | turn-prep (silent) | The call alone: `e.Enforce("alice", "data2", "write")`, one sentence "Your code has not changed." | one sentence | everything else: the screen | light | silent | wide | 1 | hard cut |
| 6 | 5 | turn + peak | Transformed: effect line edited, + deny policy line, `false` at poster scale in the only red | `false` | the upper left of the dark ground | dark purple-ink | open | close | 1.5 | the word `false` crosses the gutter and bottom edge; cut back to light |
| 7 | 4 | prove | The same file read everywhere: one row per language with its real call and repo stars (dated); storage and roles as one line each | the language table | right of the table's call column, below the storage lines | light | dense | medium | 1.5 | gutter line continues |
| 8 | 4 | prove | Names that run the file: adopters as one comma-separated run, set large | the wall of names | margin above and left | light | open | wide | 1 | the names end in an open line |
| 9 | 6 | return | Resolved: the four headers again, empty, a caret on line 1; "Write yours." with editor, get started, `go get`, the owl | the empty file | right half | light | open | medium | 1 | `# end of model.conf` into the footer |

Turn is beat: 6 (hard cut to the dark ground; the first refusal at full size; the page shows the side the first screen held back: that edits can also take access away).
Peak is beat: 6.
Silent beat: 5, just before the peak.
First frame and last frame, as a pair: First: a full ACL file someone wrote, and a question it answers `false`. Last: the same four section headers, empty, with the caret on the first line, and "Write yours." The same composition, the file handed to the reader.

### Space

Grid: 12 columns in a 1312 px measure (1440 minus 64 gutters). Vertical lines: (a) the gutter hairline at x = 64 + 48, line numbers right-aligned against it; (b) content left edge at x = 136; (c) the annotation column at x = 872 (column 8).
Distance tiers (inside a unit / between units / between sections): 8 / 32 / 200 px (desktop); 6 / 24 / 120 (phone).
Type stance: calm headline. Display 64 px Inter 600 (headline only), section heads 36 px, body 18 px Inter, file lines 19 px JetBrains Mono. Peak break: `false` at 20 vw.
First screen: figure = the file; emptiness = right 5 columns; order of seeing: (1) the headline, (2) the file, (3) `→ false` pointing into the empty side, then the actions.

### Pictures

Medium and line: none generated. The real owl logo file only. The file is set in type.
Palette: n/a.
Crop and frame: n/a.
Never in them: n/a.

## Hallmark (builder) record

Route: `custom`, given this score as the direction. Scaffold `theme.mjs scaffold --custom` (tokens.css, base.css in `after3/`).
Overrides on the record: Inter (Keep list: the site's face), purple accent (Keep list: Casbin's colour; single hue, no gradient), mono for file lines (mono is the material), word count in the ledger and language table (real code shown as evidence).
Pre-emit critique: P5 H4 E4 S5 R4 V4, weakest H: the first screen has the headline and the file of near-equal weight; set the file one step smaller and lighter than the headline and let the arrow carry the eye.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | One figure (headline + button), emptiness the right half, one shape. The file faint, which is what the score asked. But `→ false` fell below the fold | Frames 1 to 4 light and code-led, 5 silent, 6 dark with `false` huge (turn and peak visible without reading), 9 echoes 1. Consolidation 0.55, centred share 0, ground changes 2 | Tightened the first screen (lead to two lines, file at 16 px, line height 1.5) so the request and its `false` sit in the first 900 px |
| 2 | Same figure; `→ false` now visible on the first screen, bottom left, pointing into the empty right | JetBrains Mono ligatures were turning `==` into one glyph in every frame: disabled. Heading "Add one line" was not true (two model lines changed): now "Add a role." | Ligatures off; heading fixed |
| 3 (after lint) | Seven type sizes on the first screen (15,16,17,18,19,28,57) | Phone: language rows broke into a centred star count | Brand and lead moved onto existing sizes; phone rows set as name and stars, then repo, then call. Nav expanded to the old first screen's links, with a Menu button below 72rem; release link moved into the hero on the phone |
| final | Consolidation 0.46, largest quiet rectangle 0.36, centre of mass x 0.26, display:body 4.4 (calm headline) | Value line flat except one dip at frame 6 (the turn). Density range 0.20. Section height variation 0.27: the peak is not clearly the tallest section; the ledger and language table are as tall | Left as is; noted for fresh eyes |

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | not run, packet ready (`critique/`) | | | |

Self-check (not evidence; read cold from the strip and squint): reach: frames 1 to 6 and 9 carry the file and its edits; frames 7 and 8 carry it more weakly (7 is a table of calls, 8 a wall of names that could sit on another site). Figure: first screen the headline; frames 2 to 4 have one dominant block each; frame 8 the wall. Tempo: one turn at frame 6; frames 2, 3 and 4 are similar in texture (light, mono, left-hung) and are the likeliest to be called interchangeable. Ending: frame 9 is plainly the pair of frame 1 (same file, emptied).
