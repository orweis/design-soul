# Plan: OpenFGA home page (concept)

## Storyboard
| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Hero | What is this, and is it for my permission problem? | Open-source fine-grained authorization; here is its unit of truth and its one question | The Direct Access guide's tuple (`user:bob` editor `document:meeting_notes.doc`) and its two documented checks | Head left; one green slab right holding the tuple drawn as dot-link-dot and a two-way choice (editor / viewer) that shows `{"allowed":true}` or `{"allowed":false}` | Loud | How do I run it? |
| 2 Quick start | How fast can I try it? | One Docker command; then four docs steps ending at "Perform a Check" | The site's Docker snippet; localhost:8080 line; Getting Started page links | Large code block with copy control, beside an ordered list of the next steps | Medium, slows to read | Why did viewer return false? What is the model? |
| 3 The model | What does the modeling language look like? | Relationship-based access control from Zanzibar, written in lines a team can read | The Configuration Language sample model, three `define` lines of the `document` type, verbatim; a diagram of the chain they define (owner, writer, viewer) | Code excerpt over a full-width diagram of the real chain, named as a diagram | Medium | Does anyone use this? |
| 4 Adopters | Who runs it? | Teams at 21 organisations | The 21 adopter SVGs as served | Dark slate band (the exception), logos in an even grid, 7 by 3 at desktop | Quiet, dense | Will it fit my stack and scale? |
| 5 Works with your code | Will it fit my stack and scale? | SDKs exist; checks answer in milliseconds; small to global | Site's feature copy, tightened | A definition list in two columns, no icons, no cards | Medium | Who governs it? |
| 6 In the open | Can I trust its future, and can I take part? | CNCF incubating since October 28, 2025; RFCs, governance, roadmap; ways in | Project page dates; Get Involved and ReBAC resource links | Statement set large, then two plain link lists | Quiet, ends on the community's own line | (end) |
| 7 Footer | Where else? | Social links, legal | Site's footer | Icon, links, legal sentence verbatim | Quiet | |

The ending returns to the idea through the CNCF statement ("the next standard for authorization", the site's words) rather than a sign-up band.

## Copy (every line)
Nav: OpenFGA wordmark (home) · Docs · API · Project · Blog · GitHub | 6267 · Twitter · CNCF Slack · Ask AI

1. **Model any authorization system** / Open-source fine-grained authorization with an easy-to-read modeling language and friendly APIs. / [Quick start] [Join us on GitHub]
   Slab: "From the Direct Access guide" (link) / "You have a type called document that can have a viewer and/or an editor." / tuple `user:bob` ●—editor—● `document:meeting_notes.doc` / "Check: is bob a … of document:meeting_notes.doc?" choice: editor | viewer / editor → `{"allowed":true}` "That relationship tuple exists." / viewer → `{"allowed":false}` "Returns false because that relationship tuple does not exist in OpenFGA yet."
2. **Trying OpenFGA is as easy as…** / Run this in a terminal with Docker installed: / code / OpenFGA will be running at localhost:8080 on your machine. / Then: Create a Store; Configure Authorization Model; Update Relationship Tuples; Perform a Check. (The README line was cut at the sweep for the screen budget; README stays reachable as the GitHub nav link.)
3. **Ideas from Google's Zanzibar paper** / Relationship-Based Access Control from Google's Zanzibar paper, which also solves problems for role-based and attribute-based use cases. / The modeling language is powerful enough for engineers, but friendly enough for other stakeholders on your team as well. / code excerpt (labelled "From the Configuration Language sample model") / diagram caption: "In this model an owner is also a writer, and a writer is also a viewer." / link: Read the Configuration Language
4. **Adopted by teams at** / 21 logos.
5. **Works with your code** / SDKs for the most popular languages have already been written. / Install an SDK client (link) / dl: Blazing fast: Designed to answer authorization check calls in milliseconds. / Any size: From small startups and hobby programmers to enterprise companies building platforms on a global scale. / Your language: OpenFGA makes it trivial to contribute new SDKs for your project's language.
6. **Built in the open, incubating at the CNCF** / Open sourced in June 2022, a Cloud Native Computing Foundation Sandbox project in 2022, and Incubating since October 28, 2025. / Come create the next standard for authorization with us! / Get involved: Slack and GitHub community; RFC process; governance model; public roadmap; CONTRIBUTING.md / ReBAC resources: Zanzibar Academy; Auth0 FGA Playground; Podcast: Authorization in Software
7. Footer: icon · Twitter · CNCF Slack · GitHub · Mastodon / © 2026 The Linux Foundation®. All rights reserved. For a list of trademarks of The Linux Foundation, see our Trademark Usage page.

Welcome, wait and recovery lines in sequence: "Trying OpenFGA is as easy as…" / "OpenFGA will be running at localhost:8080 on your machine." / "Returns false because that relationship tuple does not exist in OpenFGA yet." All three are the site's or docs' own; the recovery line says what happened and implies the fix (write the tuple).

## Assets
| Item | Source | Use |
| --- | --- | --- |
| Wordmark | Inline SVG captured from openfga.dev home, fill set to currentColor | Nav, as captured |
| Icon | `/img/openfga-icon.svg` (captured) | Footer, favicon |
| 21 adopter logos | `/img/adopters/*.svg` (captured, unchanged) | Adopters band, on dark |
| CNCF icon | `/img/cncf-icon-white.svg` (captured) | Section 6, on dark? no: section 6 is light, so the icon sits on an ink chip |
| Model chain diagram | Inline SVG built from the sample model's three `define` lines | Section 3, labelled diagram |
| Generated images | None | |
| Photographs | None (none exist on the site; Hallmark library unreachable and unwanted) | |

## States and ordinary places
- Check control: both answers exist in HTML; CSS `:has()` shows the one matching the checked radio, so it works with scripting off. Focus ring on each choice.
- Copy button on the Docker block: needs script; without it the text is selectable; on success the button reads "Copied" (a real effect the user cannot otherwise see; no toast).
- 404, share card: not built (single-page concept); title, description and favicon set.
- Ordinary place for the idea: the next-steps list in Quick start ends at "Perform a Check". The footer goes quiet.

## Motion
None authored. Button hovers are colour steps only.


Final copy as built is listed before and after in `../summary.json` (changed_copy); where this plan and the page differ, the page and that list are current.
