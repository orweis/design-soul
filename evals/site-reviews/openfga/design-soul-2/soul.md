# Soul statement and position: OpenFGA (round 2)

Entry: from a current site, headless, inferred. Unofficial concept. Round 1's statement (`../design-soul/soul.md`) was read again; the lines below that are unchanged are marked so. What changed is the refusal, the equity line and the position: round 1 refused the dot field as decoration; this round reads the field as the product drawn and makes it the hero.

| Line | Statement | Tier | Confidence |
| --- | --- | --- | --- |
| Who, when | (unchanged) A backend or platform engineer just asked for per-object sharing, who today has a roles table and if-statements, deciding whether to run the Docker command | 2 + 5 | inferred-low |
| The job | (unchanged) Answer "may this user do this to this object?" in one call, from a model the team can read | 2 | inferred-high |
| The belief | Access is a relationship between a user and an object; the model "is powerful enough for engineers, but friendly enough for other stakeholders" (quoted) | 2 | observed / inferred-high |
| The enemy | (unchanged) Authorization logic scattered through application code (docs: "Move authorization logic outside of application code") | 2 | observed |
| The tension | Google's Zanzibar ideas, started with one Docker command | 2 | inferred-high |
| The one detail | The docs' own graph: `user:anne` is a viewer of `folder:planning`, `folder:planning` is the `parent_folder` of `document:new-roadmap`, so a check for anne as viewer of the document returns `{"allowed": true}`. A permission is a path. | 2 | observed (Configuration Language page) |
| Only-ness | "The only open-source authorization project whose home page is a picture of its own data model: objects joined by relations." Substituted: OPA (policy text), Cerbos (policy files, mascot), Casbin (PERM model file), Permit (UI, dog), Keycloak (identity), Okta (vendor), SpiceDB/AuthZed (Zanzibar-style too, not seen: tier 5 risk; its home page was not captured) | 2 + 3 | inferred-high, one unseen rival |
| The refusal | No code panel beside a headline, no light page, no decision card as the hero, no generated picture pretending to be data, no invented numbers. Missed by: readers who want the model text in the first screen (it is one scroll down), and anyone who preferred round 1's light page | lead | decision |
| The feeling, in order | 5 s: "a graph of things joined by relations: this is authorization as relationships." 30 s: "those dots are real tuples from the docs, and I can run it with Docker." Carried away: the field, and anne's path to the roadmap | lead | hypothesis |
| Voice | (unchanged) Plain, never cute. Exact, using the docs' nouns (type, relation, tuple, check). Open, never salesy. Welcome: "Trying OpenFGA is as easy as..." (the site's own). Error line pattern: "No path: no relationship tuple relates user:anne to document:new-roadmap." | 2 + lead | inferred-high |
| Equity to keep (proxy) | The dot-and-link field (now the signature, see `character.md`); the slate ground; the green-to-cyan ramp; Space Grotesk; the wordmark and icon as captured; nav order; Quick start and the Docker snippet; 21 adopter logos; CNCF line; legal sentence | 2 | proxy, not measured |
| Absent proof | Latency figures; quotes; case figures; a Playground capture (play.fga.dev not on the network) | 2 | observed absent |
| Life of the piece | Years; returning contributors and adopters | 5 | inferred-low |

## Position

- **Codes kept:** dark ground (the subject's own, not adopted from the cohort), nav, Quick start to the Docker snippet, logos as the proof, CNCF, footer legal line.
- **The code broken:** the category's hero art that stands for nothing (5 of 6 peers) and the round-1 batch default (a decision in a panel). Replaced by the subject's own picture of itself made literal: the generative field, with the docs' tuples living in it.
- **The demonstration:** a check drawn as a path through the field, with the docs' sentence beside it.
- **The device:** the dot joined to a dot by a link that carries a word (`viewer`, `member`, `parent_folder`). Large: the whole first screen. Small: the icon, the section seams, the favicon.

Claim, demonstration and device are one idea: permissions are paths through a graph of real relationships.

## Verdicts on the moment (changed from round 1)

| Current | Verdict | Shows in |
| --- | --- | --- |
| Near-black with one neon accent (spent on both builder lists) | Refuse the cliché, keep the subject's own: slate (not black), a two-stop ramp used as dot colour, never as glow | first screen ground; no glow, no bloom |
| Glowing node graph as hero art (generated baseline) | Ride, as data: the graph is the subject's equity and here every labelled node and edge is a real docs tuple | first screen |
| Real decision in a panel (round 1 batch default) | Refuse as hero; keep as a path and one JSON line inside the field | first screen |
| Mono as brand voice | Refuse; mono only for tuples, code and JSON, which are code | labels in Inter |
| Eyebrows and pills | Refuse | "Quick Start" and "Features" labels of the current page become headings |
| Logo wall | Keep, real SVGs, one band | adopters section |

## The three inferences this depends on

1. The field is recognised by returning visitors as OpenFGA (proxy: on every page as the icon, half the home fold). Overturned by the owners saying the hero art is placeholder.
2. Labelling some dots with the docs' example objects reads as "the product", not as clutter. Overturned if the blind reader cannot say what the labels are.
3. The docs' anne / planning / new-roadmap example is acceptable home-page material. Overturned if maintainers prefer a different sample model.

## Paper pre-check (self-review)
Only-ness substituted: false for every seen rival; SpiceDB unseen. Refusal and who misses it: named above. Ordinary places named in advance: the footer (the icon's dot-and-link carries the legal line's seam) and the 404 (a check that finds no path).
