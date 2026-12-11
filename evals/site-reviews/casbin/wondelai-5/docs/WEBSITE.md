# Website

> Evidence note: everything here is **public and qualitative** — the live home page, its docs (overview, get-started, casbin-vs-opa), and the GitHub README. No analytics, surveys, recordings or visitor research were available.

## Sitemap
Home → Get started (docs/get-started) · Online editor (editor.casbin.org) · Models (docs/supported-models) · Adapters · Comparisons · GitHub · Discord.

## Page Briefs
### / (home)
- Purpose & primary conversion action: start the Get Started guide (install + first `Enforcer`).
- Message: "Permissions are rows, not code." (POSITIONING.md)
- CTA: Direct "Get started"; Transitional "Try it in the online editor".
- Copy blocks: hero + live ledger · 3-step plan · change permissions at runtime · what it does / does not do · vs OPA · storage · proof · closing CTA.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Fit: "Is this authentication? Does it store users?" | "What Casbin does not do" list, from docs/overview | After the plan | built |
| Fit: "Why not OPA / a policy engine?" | 5-row comparison from docs/casbin-vs-opa | Mid-page | built |
| Fit: "Does it support my language?" | Language tabs on the install line + list of 12 implementations | Hero, plan step 1 | built |
| Effort: "How much do I have to learn?" | The whole rule is one matcher line, shown live; 3-step plan with real code | Hero, plan | built |
| Trust: "Is it maintained / safe to depend on?" | ASF incubating, OpenSSF Best Practices passing, Apache-2.0, stars as published | Proof band | built |
| Trust: "Who uses it?" | Adopter marks from the site's own list, labelled as such | Proof band | built |
| Timing: "Why now?" | Not countered — no genuine urgency exists; invented urgency banned | — | deliberately skipped |
| Price | Open source, Apache-2.0 | Proof band | built |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Hero never shows the product (code) above the fold; value prop is "powerful and efficient ... supports multiple models" | 3 | Hero shows model line + policy rows + enforce call, live | fixed |
| Two equal-weight CTAs (Get Started / Try Online Editor) | 3 | One filled primary; editor becomes a text link | fixed |
| Rotating word in H1 ("for clouds / web apps") — headline changes under the reader | 2 | Static headline | fixed |
| Feature rows led by decorative illustrations (scales, servers, network) carrying no info | 2 | Cut; replaced by code and lists | fixed |
| Jargon first: "PERM metamodel", "CONF files" | 2 | Moved to plan step 2 in plain words | fixed |
| Big embedded editor screenshot reads as a picture, not a tool | 2 | Replaced by a working mini-ledger; link to the full editor | fixed |
| No "what it doesn't do" on the home page (auth vs authz confusion) | 2 | Added | fixed |
| Logo wall of ~40 marks, mixed sizes and colours | 1 | 12 marks, monochrome, labelled with source | fixed |
| (CWV) no field data available | — | Measure on live; page built static and light | logged |
| (Self-review, steve-jobs) Code in plan steps 2-3 clipped horizontally on desktop — the proof of "one call" was cut off | 3 | wrap code, split Enforce call over two lines | fixed |
| (Self-review, steve-jobs) On phones the live ledger (the signature and the proof) sat ~2 screens down, behind the install tabs | 3 | hide hero install on phones (it repeats in step 1 and the closing CTA), tighten hero; ledger now starts in the first screen | fixed |
| (Self-review) No search on home; docs have it | 1 | backlog | open |
