# Summary: Apache Casbin home page, round 6

Status: **final** (one revision after the outside critique in `ultimate-6/critique/review.md`; draft captures in `ultimate-6/draft/`).

## The idea
Casbin's authorization changes by editing its model file -> the page edits one matcher line, and the same requests answer differently.

## Signature object: the model sheet
`model.conf` (with R, P, g, E, M in a margin column) | `policy.csv` | the request and its answer.
- Opening (first screen): ACL matcher, its first test faintly underlined; `alice, article, read` with an open result, a "?" set at the size of the ending's `true`.
- Decisive (peak, ~55% down): the matcher line struck and rewritten to `g(r.sub, p.sub)` on a full-bleed brand-gradient band; three requests before/after: false/false/false -> true/true/false. A CSS-only toggle (works with scripting off) dims one column.
- Answered (ending): the same sheet at the same size, the edited line carrying the brand's wavy underline, `true` (via editor -> viewer), and Get Started inside the request column with `go get github.com/casbin/casbin/v3`. Headline: "One line changed."

## One action
Get Started (/docs/get-started). The old first screen had about 33 exits (17 controls plus a 16-mark logo belt). The online editor stays as a text link.

## Objections and proof
| Objection | Proof on the page | Rung |
|---|---|---|
| Effort: why not keep hand-written checks? | one `e.Enforce(sub, obj, act)` beside an "Example" of scattered ifs | 5 |
| Fit: my language? | the real Enforcer line in 10 languages, logos, production-ready list | 5/3 |
| Fit: my data store, scale, IdP? | adapters named, filtered loading, role managers (LDAP, Okta, Auth0, Azure AD) | 3/6 |
| Fit: my model? | the defining line from 10 real example files, each linked; a link to load them in the online editor | 5 |
| Trust | 12 legible real user marks, each linked to its evidence, plus "See all users"; Incubator; OpenSSF Passing; v3.11.0; 20.5k stars | 1/3 |
| Scope: does it log users in? | no, said plainly as two commented-out lines | 7 |

Internal-problem line, the second section's heading: "Every new role means hunting through handlers for the checks you might break."

## Kept, cut, merged, moved
- Kept: logo (sticky nav on every screen), purple ground (amplified: hero, peak, ending), the purple-to-pink gradient and wavy underline (amplified into the mark of the edited line), Inter and Fira Code, every nav item and dropdown, language menu (17 locales), GitHub, Discord, search, theme toggle, news pill, Get Started, Try Online Editor, OpenSSF badge, 12 of the 34 user marks with their evidence links (the rest one click away on /users), language logos, footer link index, star counts, Incubator logo and full legal text.
- Retired with replacement: the five line-art feature illustrations, replaced by the file fragment each feature changes; the rotating headline word, replaced by the underline on the edited line.
- Moved: customer marks from a first-screen belt to one ruled row in the trust section (lower first-screen prominence: a trade, noted).
- Cut in revision, on the critic's advice: the online editor screenshot (now a link under the models table and in the hero and ending), 22 of 34 user marks that were too small or faint to read, the "unchanged" file cards beside the language table, and the gopher beside the install line in the ending's cramped request column.
- Merged: hybrid models + authorization models into the models section; policy persistence + enforcement at scale + role manager into the storage section; cross-languages + "Use Apache Casbin with ..." into the languages section.

## Pictures
All real files from casbin.apache.org: logo, favicon, 12 user marks, 15 language/tool marks, Incubator logo. (The online editor preview was used in the draft and cut in revision.) No generated pictures. Everything else drawn in HTML/CSS.

## Derived figures and run answers
- No derived figure on the page.
- Request answers were run with PyCasbin (pip `casbin`) on exactly the model and policy shown: ACL all false; RBAC alice read true (viewer, article, read), alice edit true (editor, article, edit), bob edit false.

## Hallmark lint
Draft, first run: 27 FAIL. Fixed: colour literals into tokens, focus ring on purple bands, skip link overflow, contrast of the gradient line (band deepened), "Passing" contrast, search field edge, a bare 1fr image track. Confirming run: 7 FAIL, all overridden as the brand's own or the owner's text: purple-to-pink gradient (brand's, x2), "Bell–LaPadula" (a proper name), 212 words on the legal screen (ASF text, whole), the arrow in the brand's news pill, "RBAC API" (the docs' name, x2). REFLEX spacing-scale and link-wrap findings left open. After revision: the same 7 overridden FAILs, 86 REFLEX, 11 WARN.

## Critic
Word: **composed** (with a stacked middle: languages/storage and editor/logo wall). Overall 7, "much better" than the old page. Protect: the frame-5 diff and truth table (untouched).
1. Cut the embedded editor screenshot -> done: replaced by one line, "Load any of these in the online editor", under the models table. Asset removed.
2. Make the hero's request an open result at the ending's size; drop the "?" circle and the self-explaining note; do not give the answer away in the ending headline -> done: "?" at 64px in brand purple, note and circle gone; ending headline is "One line changed."; the sheet's model rows no longer stretch to fill the tall request column (an empty last row takes the slack).
3. Shrink the logo wall to one legible row and drop the "unchanged" cards -> done: four facts unboxed in a row, 12 marks in one ruled row, "See all users" link; language table spans the column.
Also from the review: policy.csv now shows on the phone hero; the theme toggle has a real icon; the "M and E" label reads "models".
Comparing strips: the draft's frames 6-9 (editor, logo wall) are now two shorter frames; the page is 8,028 px tall, down from 9,659.

## Finish list
- True: every number, name and claim is on the True list; request answers run with PyCasbin; the handler code is labelled "Example"; no logo redrawn, no generated picture.
- Kept: every old first-screen control reachable (nav, Docs/ASF menus, 17 locales, GitHub, Discord, search, theme, news pill, Get Started, editor, OpenSSF badge); legal text whole. Brand art: purple ground and gradient underline at opening, peak and ending; the gopher logo is now only in the sticky header (not amplified at the ending, as first planned).
- Four measures: sheet three times in three states, action inside the last; first and last frames the same composition and size; internal-problem line is the second section's heading; each middle section answers one objection.
- Written for the visitor: text search for maker's notes finds only the footer's unofficial line.
- Phone 390: one-row header, menu with 12 links including languages and search; sheet with model, policy and request on the first screens; no sideways scroll (scrollWidth 390).
- Usable: focus rings visible (lint), headings in order (h1, h2 x7, footer h3), alt text on marks; with scripting off and reduced motion the page is complete, the peak toggle still works (CSS only); only the theme toggle needs script and is hidden without it.
- Whole: renders from its folder, no broken images or failed requests; fonts from Google Fonts with system fallbacks.

## Not checked
- External evidence links and ASF menu targets were taken from the old page's markup (ASF menu targets are my picks from apache.org), not each opened.
- DuckDuckGo site search stands in for the site's hosted search widget.
- Dark theme not captured.
- No screen-reader pass; keyboard focus checked by lint and by eye only.
- Star counts as on the old footer, 11 Dec 2026; not re-read.
