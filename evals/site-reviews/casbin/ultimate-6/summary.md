# Summary: Apache Casbin home page, round 6

Status: **draft, critique packet ready** (packet: `ultimate-6/critique/`; the critic writes `review.md` there).

## The idea
Casbin's authorization changes by editing its model file -> the page edits one matcher line, and the same requests answer differently.

## Signature object: the model sheet
`model.conf` (with R, P, g, E, M in a margin column) | `policy.csv` | the request and its answer.
- Opening (first screen): ACL matcher, its first test faintly underlined; `alice, article, read` waits behind a dashed "?".
- Decisive (peak, ~55% down): the matcher line struck and rewritten to `g(r.sub, p.sub)` on a full-bleed brand-gradient band; three requests before/after: false/false/false -> true/true/false. A CSS-only toggle (works with scripting off) dims one column.
- Answered (ending): the same sheet at the same size, the edited line carrying the brand's wavy underline, `true` (via editor -> viewer), and Get Started inside the request column with `go get github.com/casbin/casbin/v3` and the logo.

## One action
Get Started (/docs/get-started). The old first screen had about 33 exits (17 controls plus a 16-mark logo belt). The online editor stays as a text link.

## Objections and proof
| Objection | Proof on the page | Rung |
|---|---|---|
| Effort: why not keep hand-written checks? | one `e.Enforce(sub, obj, act)` beside an "Example" of scattered ifs | 5 |
| Fit: my language? | the real Enforcer line in 10 languages, logos, production-ready list | 5/3 |
| Fit: my data store, scale, IdP? | adapters named, filtered loading, role managers (LDAP, Okta, Auth0, Azure AD) | 3/6 |
| Fit: my model? | the defining line from 10 real example files, each linked; real editor screenshot | 5 |
| Trust | 34 real user marks each linked to its evidence; Incubator; OpenSSF Passing; v3.11.0; 20.5k stars | 1/3 |
| Scope: does it log users in? | no, said plainly as two commented-out lines | 7 |

Internal-problem line, the second section's heading: "Every new role means hunting through handlers for the checks you might break."

## Kept, cut, merged, moved
- Kept: logo (nav and ending), purple ground (amplified: hero, peak, ending), the purple-to-pink gradient and wavy underline (amplified into the mark of the edited line), Inter and Fira Code, every nav item and dropdown, language menu (17 locales), GitHub, Discord, search, theme toggle, news pill, Get Started, Try Online Editor, OpenSSF badge, 34 user marks with their evidence links, language logos, the real online editor screenshot (larger), footer link index, star counts, Incubator logo and full legal text.
- Retired with replacement: the five line-art feature illustrations, replaced by the file fragment each feature changes; the rotating headline word, replaced by the underline on the edited line.
- Moved: customer marks from a first-screen belt to their own section (lower first-screen prominence, more room overall: a trade, noted).
- Merged: hybrid models + authorization models into the models section; policy persistence + enforcement at scale + role manager into the storage section; cross-languages + "Use Apache Casbin with ..." into the languages section.

## Pictures
All real files from casbin.apache.org: logo, favicon, 34 user marks, 16 language/tool marks, Incubator logo, the online editor preview (resized to 2400 wide). No generated pictures. Everything else drawn in HTML/CSS.

## Derived figures and run answers
- No derived figure on the page.
- Request answers were run with PyCasbin (pip `casbin`) on exactly the model and policy shown: ACL all false; RBAC alice read true (viewer, article, read), alice edit true (editor, article, edit), bob edit false.

## Hallmark lint
First run: 27 FAIL. Fixed: colour literals into tokens, focus ring on purple bands, skip link overflow, contrast of the gradient line (band deepened), "Passing" contrast, search field edge, a bare 1fr image track. Confirming run: 7 FAIL, all overridden as the brand's own or the owner's text: purple-to-pink gradient (brand's, x2), "Bell–LaPadula" (a proper name), 212 words on the legal screen (ASF text, whole), the arrow in the brand's news pill, "RBAC API" (the docs' name, x2). REFLEX spacing-scale and link-wrap findings left open.

## Critic
Pending: word, three changes and what I did, to be filled after the review.

## Not checked
- External evidence links and ASF menu targets were taken from the old page's markup (ASF menu targets are my picks from apache.org), not each opened.
- DuckDuckGo site search stands in for the site's hosted search widget.
- Dark theme not captured.
- No screen-reader pass; keyboard focus checked by lint and by eye only.
- Star counts as on the old footer, 11 Dec 2026; not re-read.
